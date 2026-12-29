/*
 * Audit a rendered page for generic-looking structure and craft failures.
 *
 * Part of the anti-generic-ui skill. scan_tells.py reads source code; this
 * reads what the browser actually drew, so it works with any framework.
 *
 * Run the whole file as an expression in the page: a browser tool's
 * JavaScript command, the DevTools console, or page.evaluate() in Playwright
 * or Puppeteer. It changes nothing on the page and returns
 *   { viewport, findings: [{ rule, level, message, where }], facts }
 * Run it once at desktop width and once at phone width.
 *
 * Limits: contrast is measured against background colors only; text over
 * images and gradients is counted in facts.unmeasuredText. Hover states,
 * iframes and shadow DOM are not checked.
 */
(() => {
  const findings = [];
  const add = (rule, level, message, where = []) =>
    findings.push({ rule, level, message, where: where.slice(0, 4).map(describe) });

  const describe = (el) => {
    if (typeof el === "string") return el;
    const cls = typeof el.className === "string" && el.className.trim().split(/\s+/)[0];
    const text = (el.textContent || "").trim().replace(/\s+/g, " ").slice(0, 40);
    return el.tagName.toLowerCase() + (el.id ? "#" + el.id : cls ? "." + cls : "") + (text ? ` "${text}"` : "");
  };

  // ---- color -------------------------------------------------------------
  // The canvas converts every CSS color syntax (oklch, color-mix, names) to RGBA.
  const canvas = document.createElement("canvas");
  canvas.width = canvas.height = 1;
  const ctx = canvas.getContext("2d", { willReadFrequently: true });
  const cache = new Map();
  const rgba = (color) => {
    if (!cache.has(color)) {
      ctx.clearRect(0, 0, 1, 1);
      ctx.fillStyle = color;
      ctx.fillRect(0, 0, 1, 1);
      const [r, g, b, a] = ctx.getImageData(0, 0, 1, 1).data;
      cache.set(color, [r, g, b, a / 255]);
    }
    return cache.get(color);
  };
  const over = (top, under, alpha = top[3]) => [0, 1, 2].map((i) => top[i] * alpha + under[i] * (1 - alpha)).concat(1);
  const luminance = (c) => {
    const [r, g, b] = c.slice(0, 3).map((v) => ((v /= 255) <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4));
    return 0.2126 * r + 0.7152 * g + 0.0722 * b;
  };
  const contrast = (a, b) => {
    const [hi, lo] = [luminance(a), luminance(b)].sort((x, y) => y - x);
    return (hi + 0.05) / (lo + 0.05);
  };
  const hsl = ([r, g, b]) => {
    [r, g, b] = [r / 255, g / 255, b / 255];
    const max = Math.max(r, g, b), min = Math.min(r, g, b), d = max - min, l = (max + min) / 2;
    if (!d) return [0, 0, l];
    const h = max === r ? ((g - b) / d + 6) % 6 : max === g ? (b - r) / d + 2 : (r - g) / d + 4;
    return [h * 60, d / (1 - Math.abs(2 * l - 1)), l];
  };

  // ---- collect -----------------------------------------------------------
  const styles = new Map();
  const css = (el) => styles.get(el) || (styles.set(el, getComputedStyle(el)), styles.get(el));
  const box = (el) => el.getBoundingClientRect();
  const visible = (el) => {
    const r = box(el);
    return r.width > 1 && r.height > 1 && el.checkVisibility({ opacityProperty: true, visibilityProperty: true });
  };
  const all = [...document.body.querySelectorAll("*")].filter((el) => !el.closest("svg svg, svg *, script, style, noscript") && visible(el));
  const ownText = (el) => [...el.childNodes].filter((n) => n.nodeType === 3).map((n) => n.data).join(" ").replace(/\s+/g, " ").trim();
  const texts = all.map((el) => ({ el, text: ownText(el) })).filter((t) => t.text && !/^(OPTION|TEXTAREA)$/.test(t.el.tagName));

  const parents = (el) => { const list = []; for (; el; el = el.parentElement) list.push(el); return list; };
  const pageColor = [document.body, document.documentElement].map((el) => rgba(css(el).backgroundColor)).find((c) => c[3] > 0) || [255, 255, 255, 1];
  // Color behind an element, or null when an image or gradient is in the way.
  const behind = (el) => {
    const layers = [];
    for (const node of parents(el)) {
      if (css(node).backgroundImage !== "none") return null;
      const color = rgba(css(node).backgroundColor);
      if (color[3] > 0) layers.push(color);
      if (color[3] === 1) break;
    }
    return layers.reverse().reduce((under, top) => over(top, under), [255, 255, 255, 1]);
  };

  // ---- craft: failures anyone can hit ------------------------------------
  let unmeasuredText = 0;
  const faint = [];
  for (const { el, text } of texts) {
    if (el.closest(":disabled, [aria-disabled=true], [aria-hidden=true]") || !/[\p{L}\p{N}]/u.test(text)) continue;
    const bg = behind(el);
    if (!bg) { unmeasuredText++; continue; }
    const style = css(el), color = rgba(style.color);
    const alpha = parents(el).reduce((a, node) => a * css(node).opacity, color[3]);
    const size = parseFloat(style.fontSize), large = size >= 24 || (size >= 18.66 && style.fontWeight >= 700);
    const ratio = contrast(over(color, bg, alpha), bg);
    if (ratio < (large ? 3 : 4.5)) faint.push([ratio, el]);
  }
  if (faint.length) {
    faint.sort((a, b) => a[0] - b[0]);
    add("low-contrast", "error", `${faint.length} text element(s) below WCAG AA; the worst is ${faint[0][0].toFixed(2)}:1.`, faint.map((f) => f[1]));
  }

  const root = document.documentElement;
  if (root.scrollWidth > innerWidth + 1) {
    const wide = all.filter((el) => (box(el).right > innerWidth + 1 || box(el).left < -1) &&
      !parents(el).slice(1).some((p) => p !== document.body && p !== root && css(p).overflowX !== "visible"));
    add("page-overflow", "error", `The page scrolls sideways: ${root.scrollWidth}px of content in ${innerWidth}px.`, wide);
  }

  const cut = texts.map((t) => t.el).filter((el) => /hidden|clip/.test(css(el).overflowX) && el.scrollWidth > el.clientWidth + 1 &&
    css(el).textOverflow !== "ellipsis" && box(el).width > 4);
  if (cut.length) add("cut-text", "error", "Text is cut off without an ellipsis.", cut);

  // A family is missing when it renders exactly like the fallback behind it.
  const generic = /^(serif|sans-serif|monospace|cursive|fantasy|system-ui|ui-[\w-]+|-apple-system|blinkmacsystemfont|math|emoji|inherit)$/i;
  const sample = "mmmwwwlliIO0123 Handgloves سلام";
  const measure = (family) => { ctx.font = `72px ${family}`; return ctx.measureText(sample).width; };
  const fontUse = new Map();
  for (const { el, text } of texts) {
    const first = css(el).fontFamily.split(",")[0].trim().replace(/^["']|["']$/g, "");
    fontUse.set(first, (fontUse.get(first) || 0) + text.length);
  }
  const missing = [...fontUse.keys()].filter((name) => !generic.test(name) &&
    ["monospace", "serif"].every((base) => measure(`"${name}", ${base}`) === measure(base)));
  if (missing.length) add("font-not-loaded", "error", `Named but not available, so a fallback is showing: ${missing.join(", ")}. Load the font or choose another.`);

  const phone = innerWidth < 768, least = phone ? 44 : 24;
  const controls = all.filter((el) => el.matches("a[href], button, input:not([type=hidden]), select, textarea, [role=button], [role=tab], [role=link]"));
  const small = controls.filter((el) => {
    if (el.matches("a") && css(el).display === "inline") return false; // links inside a sentence
    // A control inside its label can be pressed anywhere on the label.
    return [el, el.closest("label")].every((target) => !target || box(target).height < least || box(target).width < least);
  });
  if (small.length) add("small-target", phone ? "warn" : "info", `${small.length} control(s) smaller than ${least}×${least}px.`, small);

  const nameless = controls.filter((el) => !(el.innerText || "").trim() && !el.getAttribute("aria-label") && !el.getAttribute("aria-labelledby") &&
    !el.title && !el.placeholder && !(el.labels && el.labels.length) && !el.querySelector("img[alt]:not([alt='']), svg title") && !el.matches("input[type=submit], input[type=reset], input[type=button][value]"));
  if (nameless.length) add("no-name", "error", `${nameless.length} control(s) without an accessible name.`, nameless);
  const noAlt = all.filter((el) => el.matches("img:not([alt])"));
  if (noAlt.length) add("no-alt", "error", `${noAlt.length} image(s) without an alt attribute.`, noAlt);

  // ---- structure: the generated skeleton ---------------------------------
  const boxed = (el) => {
    const s = css(el), r = box(el);
    if (r.width < 100 || r.height < 64 || el.matches("button, a, input, select, textarea, img, svg, table, td, th, tr")) return false;
    const borders = ["Top", "Right", "Bottom", "Left"].filter((side) => parseFloat(s[`border${side}Width`]) > 0 && rgba(s[`border${side}Color`])[3] > 0).length;
    const rounded = parseFloat(s.borderTopLeftRadius) > 0;
    return borders === 4 || s.boxShadow !== "none" || (rounded && rgba(s.backgroundColor)[3] > 0);
  };
  const boxes = new Set(all.filter(boxed));

  const grids = all.filter((el) => {
    const kids = [...el.children].filter((kid) => boxes.has(kid) || (kid.children.length === 1 && boxes.has(kid.firstElementChild)));
    const rows = kids.filter((kid) => Math.abs(box(kid).top - box(kids[0]).top) < 2);
    return rows.length >= 3 && rows.every((kid) => Math.abs(box(kid).width - box(rows[0]).width) < 3 && Math.abs(box(kid).height - box(rows[0]).height) < 3);
  });
  if (grids.length) add("equal-cards", "warn", `${grids.length} row(s) of identical boxes. Keep only where the items really are equal (products, files); see composition.md.`, grids);

  const nested = [...boxes].filter((el) => parents(el).slice(1).some((p) => boxes.has(p)));
  if (nested.length > 1) add("nested-boxes", "warn", `${nested.length} boxes sit inside other boxes. The inner ones rarely need a container.`, nested);

  const tracked = texts.filter(({ el, text }) => {
    const s = css(el), size = parseFloat(s.fontSize);
    const upper = s.textTransform === "uppercase" || (/[A-Z]{3}/.test(text) && text === text.toUpperCase());
    return upper && size <= 14 && parseFloat(s.letterSpacing) >= size * 0.03 && text.length < 48 && !el.closest("th, button, nav, dt, kbd, abbr");
  }).map((t) => t.el);
  if (tracked.length > 2) add("eyebrow-labels", "warn", `${tracked.length} small tracked uppercase labels. Keep the ones that name something the reader looks up; delete the rest.`, tracked);

  const numbered = texts.filter(({ text }) => /^(0\d)(\s*[./—–-])?$/.test(text)).map((t) => t.el);
  if (numbered.length > 2) add("numbered-sections", "warn", "01 / 02 / 03 markers. Use numbers only for steps people follow in order.", numbered);

  const headings = texts.filter(({ el }) => el.matches("h1, h2")).map((t) => t.el);
  const centered = headings.filter((el) => css(el).textAlign === "center");
  if (headings.length > 2 && centered.length > headings.length / 2) add("all-centered", "warn", `${centered.length} of ${headings.length} main headings are centered.`, centered);

  const accented = all.filter((el) => el.matches("h1 em, h1 i, h1 span, h2 em, h2 i, h2 span") && ownText(el) &&
    (css(el).fontStyle !== css(el.closest("h1, h2")).fontStyle || css(el).color !== css(el.closest("h1, h2")).color));
  if (accented.length) add("accent-word", "warn", "A headline word is set in italics or another color. Let the sentence carry the emphasis.", accented);

  const endless = document.getAnimations().filter((a) => a.playState === "running" && a.effect && a.effect.target && a.effect.getComputedTiming().iterations === Infinity).map((a) => a.effect.target);
  if (endless.length) add("endless-motion", "warn", "Animation that never stops. Only for something that is really running now.", endless);

  const sizes = [...new Set(texts.map((t) => Math.round(parseFloat(css(t.el).fontSize) * 2) / 2))].sort((a, b) => a - b);
  if (sizes.length > 8) add("many-sizes", "warn", `${sizes.length} font sizes on one page: ${sizes.join(", ")}.`);

  // ---- house looks: two generations of defaults --------------------------
  const page = hsl(pageColor), title = headings[0];
  const titleFonts = title ? css(title).fontFamily : "";
  const serif = /(^|,)\s*serif\s*$|Fraunces|Instrument Serif|Playfair|Newsreader|Cormorant|DM Serif/i.test(titleFonts);
  // Strong colors that are used for text or fills, skipping large photos and the page itself.
  const strong = all.flatMap((el) => [css(el).color, css(el).backgroundColor]).map(rgba).filter((c) => c[3] > 0.5).map(hsl).filter(([, s, l]) => s > 0.4 && l > 0.2 && l < 0.8);
  const uses = (from, to) => strong.some(([h]) => h >= from && h <= to);
  const cream = page[0] >= 25 && page[0] <= 65 && page[1] > 0.12 && page[2] > 0.86;
  const looks = {
    "cream editorial": [cream && "cream page", serif && "serif headline", uses(8, 32) && "terracotta or orange accent", tracked.length > 2 && "tracked labels"],
    "acid terminal": [luminance(pageColor) < 0.02 && "near-black page", strong.some(([h, s, l]) => h >= 62 && h <= 165 && s > 0.6 && l > 0.45) && "acid green accent", /mono/i.test([...fontUse.keys()].join()) && "mono type", endless.length && "pulsing element"],
    "indigo SaaS": [uses(236, 285) && "indigo or violet", all.some((el) => /gradient/.test(css(el).backgroundImage)) && "gradients", grids.length && "equal cards", /^["']?(Inter|Poppins|Plus Jakarta)/i.test(css(document.body).fontFamily) && "default sans"],
  };
  for (const [look, signs] of Object.entries(looks)) {
    const seen = signs.filter(Boolean);
    // The first sign is what makes it that look; the others only confirm it.
    if (signs[0] && seen.length >= 3) add("house-look", "warn", `Reads as "${look}": ${seen.join(", ")}. Derive a direction (directions.md) unless the product or the user asked for this.`);
  }

  // ---- facts for the critique --------------------------------------------
  const loudest = texts.filter(({ el }) => box(el).top < innerHeight && box(el).bottom > 0)
    .map(({ el, text }) => ({ text: text.slice(0, 60), size: parseFloat(css(el).fontSize), weight: +css(el).fontWeight }))
    .sort((a, b) => b.size * b.weight ** 0.5 - a.size * a.weight ** 0.5).slice(0, 5);
  const order = { error: 0, warn: 1, info: 2 };
  return {
    viewport: `${innerWidth}x${innerHeight}`,
    findings: findings.sort((a, b) => order[a.level] - order[b.level]),
    facts: { loudest, fonts: Object.fromEntries(fontUse), sizes, boxes: boxes.size, unmeasuredText },
  };
})()
