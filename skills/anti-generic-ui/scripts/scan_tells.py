#!/usr/bin/env python3
"""Scan UI source files for mechanical signs of generic, AI-generated UI.

Part of the anti-generic-ui skill. Finds tells that a pattern can catch:
gradients, default purples, the cream-and-serif look, default fonts, emoji in
UI text, filler copy, removed focus rings, heavy shadows, off-scale spacing
and token sprawl. It cannot judge hierarchy or taste; run audit_page.js on
the rendered page and use references/tells.md for the rest.
Reads web files and React Native styles, not Swift, Kotlin or Dart.

Usage:
    python scan_tells.py PATH [PATH ...] [--json] [--min-severity LEVEL]
                         [--fail-on LEVEL] [--ignore RULE[,RULE]] [--list-rules]

Suppress a finding with a comment on the same line:
    anti-generic-ui: ignore            (all rules on this line)
    anti-generic-ui: ignore gradient   (one rule, comma-separate for more)
or for a whole file, anywhere in it:
    anti-generic-ui: ignore-file

Exit code: 1 if any finding is at or above --fail-on (default: error), else 0.
Requires Python 3.8+, standard library only.
"""

from __future__ import annotations

import argparse
import colorsys
import json
import os
import re
import sys
from dataclasses import asdict, dataclass, field
from typing import Callable, Dict, Iterable, List, Optional, Pattern, Set

SEVERITIES = ("info", "warn", "error")
SEVERITY_RANK = {name: rank for rank, name in enumerate(SEVERITIES)}

EXTENSIONS = {
    ".html", ".htm", ".css", ".scss", ".sass", ".less", ".js", ".jsx", ".mjs",
    ".ts", ".tsx", ".vue", ".svelte", ".astro", ".mdx",
}
SKIP_DIRS = {
    "node_modules", ".git", "dist", "build", "out", "coverage", "vendor",
    ".next", ".nuxt", ".svelte-kit", ".turbo", ".cache", ".output", "__pycache__",
}
MAX_FILE_BYTES = 1_000_000

IGNORE_LINE = re.compile(
    r"anti-generic-ui:\s*ignore(?!-file)(?:\s+([a-z][\w-]*(?:\s*,\s*[a-z][\w-]*)*))?", re.I
)
IGNORE_FILE = re.compile(r"anti-generic-ui:\s*ignore-file", re.I)
CUSTOM_PROPERTY = re.compile(r"^\s*--[\w-]+\s*:")
# React Native has no custom properties, so its token definitions are recognized by file name.
TOKEN_FILE = re.compile(r"^(?:tokens(?:\.native)?|theme|colors)\.(?:js|ts)x?$", re.I)

CHROMATIC = (
    "red|orange|amber|yellow|lime|green|emerald|teal|cyan|sky|blue|indigo|"
    "violet|purple|fuchsia|pink|rose"
)
TW_COLOR_PREFIX = (
    "bg|text|border|from|via|to|ring|outline|fill|stroke|shadow|decoration|"
    "accent|caret|divide|placeholder"
)
TW_SHADE = r"(?:50|[1-9]00|950)"

EMOJI = re.compile(
    "["
    "\U0001F000-\U0001FAFF"  # pictographs, emoticons, transport, symbols
    "\u2728\u2705\u274C\u274E\u26A1\u2B50\u2B55\u2615\u2764\u261D"
    "\u23F0-\u23F3\u270A-\u270D\u2753-\u2755\u2757"
    "]"
)

DEFAULT_PURPLE_HEX = (
    "6366f1|4f46e5|4338ca|818cf8|8b5cf6|7c3aed|6d28d9|a78bfa|"
    "a855f7|9333ea|7e22ce|c084fc|d946ef|c026d3"
)

# The same hues in hsl() and oklch(), and in shadcn's bare "262 83% 58%" form.
DEFAULT_PURPLE_FUNCTION = (
    r"hsla?\(\s*(?:23[5-9]|2[4-8]\d)(?:\.\d+)?(?:deg)?[\s,]+(?:[5-9]\d|100)(?:\.\d+)?%|"
    r"oklch\(\s*[\d.]+%?\s+0?\.[1-3]\d*\s+(?:2[7-9]\d|30\d)|"
    r"--[\w-]+\s*:\s*(?:23[5-9]|2[4-8]\d)(?:\.\d+)?\s+(?:[5-9]\d|100)(?:\.\d+)?%\s+\d"
)

DEFAULT_SERIFS = r"Fraunces|Instrument[ _]Serif|Playfair[ _]Display|Newsreader|Cormorant(?:[ _]Garamond)?|DM[ _]Serif[ _]Display"
DEFAULT_SANS = r"Inter|Geist|Space[ _]Grotesk|Poppins|Plus[ _]Jakarta[ _]Sans"

CLASS_ATTR = re.compile(r"\bclass(?:Name)?\s*=\s*\{?\s*[`\"']([^`\"']*)")
SPACING_PROPERTY = re.compile(
    r"\b(?:margin|padding|gap|row-gap|column-gap)(?:-[a-z]+)*\s*:\s*([^;}{]+)", re.I
)
TW_ARBITRARY_SPACING = re.compile(
    r"(?<![\w-])-?(?:p|px|py|pt|pr|pb|pl|ps|pe|m|mx|my|mt|mr|mb|ml|ms|me|gap|gap-x|"
    r"gap-y|space-x|space-y|inset|top|right|bottom|left)-\[(\d+(?:\.\d+)?)px\]"
)
RN_SPACING = re.compile(
    r"\b(?:(?:margin|padding)(?:Top|Bottom|Left|Right|Start|End|Horizontal|Vertical)?|gap|rowGap|columnGap)"
    r"\s*:\s*-?(\d+(?:\.\d+)?)\s*(?=[,}]|$)"
)
PX_VALUE = re.compile(r"(?<![\w.#-])(\d+(?:\.\d+)?)px")


@dataclass
class Rule:
    id: str
    severity: str
    message: str
    ref: str
    pattern: Optional[Pattern[str]] = None
    check: Optional[Callable[[str], bool]] = None

    def matches(self, line: str) -> Optional[str]:
        if self.pattern is not None:
            found = self.pattern.search(line)
            return found.group(0) if found else None
        if self.check is not None and self.check(line):
            return line.strip()[:60]
        return None


@dataclass
class Finding:
    rule: str
    severity: str
    message: str
    ref: str
    path: str
    line: int = 0
    column: int = 0
    snippet: str = ""


@dataclass
class ProjectStats:
    hex_colors: Set[str] = field(default_factory=set)
    tw_hues: Set[str] = field(default_factory=set)
    font_sizes: Set[str] = field(default_factory=set)
    radii: Set[str] = field(default_factory=set)
    animated_files: List[str] = field(default_factory=list)
    has_reduced_motion: bool = False
    cream_page: bool = False
    default_serif: bool = False
    clay_accent: bool = False


def _off_scale(values: Iterable[str]) -> bool:
    for raw in values:
        value = float(raw)
        if value > 2 and value % 4 != 0:
            return True
    return False


def _off_scale_spacing(line: str) -> bool:
    if _off_scale(TW_ARBITRARY_SPACING.findall(line) + RN_SPACING.findall(line)):
        return True
    for declaration in SPACING_PROPERTY.findall(line):
        if _off_scale(PX_VALUE.findall(declaration)):
            return True
    return False


NEUTRAL_BG = re.compile(r"^bg-(?:white|black|transparent|(?:gray|slate|zinc|neutral|stone)-\d+)")


def _icon_circle(line: str) -> bool:
    for classes in CLASS_ATTR.findall(line):
        tokens = set(classes.split())
        if "rounded-full" not in tokens:
            continue
        if not {"items-center", "justify-center"} <= tokens and "place-items-center" not in tokens:
            continue
        for token in tokens:
            if re.match(rf"^bg-(?:{CHROMATIC})-{TW_SHADE}(?:/\d+)?$", token):
                return True
    return False


RULES: List[Rule] = [
    Rule(
        "gradient", "warn",
        "Gradient fill. Use a flat surface; one accent. Fine for image scrims and skeleton shimmer (suppress those).",
        "references/foundations.md#color",
        re.compile(
            r"(?:linear|radial|conic)-gradient\(|(?<![\w-])bg-gradient-to-[a-z]+\b|"
            r"(?<![\w-])bg-(?:linear|radial|conic)-(?:to-)?[a-z0-9]+\b|<(?:Linear|Radial)Gradient\b"
        ),
    ),
    Rule(
        "gradient-text", "error",
        "Gradient text. Use solid text; let weight and size carry emphasis.",
        "references/foundations.md#typography",
        re.compile(r"(?<![\w-])bg-clip-text\b|background-clip\s*:\s*text", re.I),
    ),
    Rule(
        "default-purple", "warn",
        "Default indigo/violet/purple. Pick the accent from the direction (references/directions.md).",
        "references/directions.md",
        re.compile(
            rf"(?<![\w-])(?:{TW_COLOR_PREFIX})-(?:indigo|violet|purple|fuchsia)-{TW_SHADE}\b|"
            rf"#(?:{DEFAULT_PURPLE_HEX})\b|{DEFAULT_PURPLE_FUNCTION}",
            re.I,
        ),
    ),
    Rule(
        "glass-glow", "warn",
        "Glassmorphism or glow. Separate with a background step or hairline instead.",
        "references/foundations.md#surfaces-radius-and-elevation",
        re.compile(
            rf"(?<![\w-])backdrop-blur(?:-\w+)?\b|backdrop-filter\s*:\s*blur|"
            rf"(?<![\w-])shadow-(?:{CHROMATIC})-{TW_SHADE}(?:/\d+)?\b|"
            r"box-shadow\s*:\s*0\s+0\s+(?:[89]|\d{2,})px",
            re.I,
        ),
    ),
    Rule(
        "heavy-shadow", "warn",
        "Large shadow. Shadows only on floating layers (menus, popovers, modals); static cards get a hairline.",
        "references/foundations.md#surfaces-radius-and-elevation",
        re.compile(
            r"(?<![\w-])(?:drop-)?shadow-(?:lg|xl|2xl)\b|"
            # a blur of 24px or more written directly on an element, not in a token
            r"(?<![\w-])box-shadow\s*:[^;{}]*?-?\d+(?:px)?\s+-?\d+(?:px)?\s+(?:2[4-9]|[3-9]\d|\d{3})px|"
            r"\belevation\s*:\s*(?:[6-9]|1\d|2[0-4])\s*(?=[,}]|$)"  # Android's scale ends at 24
        ),
    ),
    Rule(
        "big-radius", "info",
        "Oversized radius. Use the direction's radius scale; nested radius = outer - padding.",
        "references/foundations.md#surfaces-radius-and-elevation",
        re.compile(r"(?<![\w-])rounded-(?:2xl|3xl)\b|(?<![\w-])border-radius\s*:\s*(?:2[4-9]|[3-9]\d)px"),
    ),
    Rule(
        "emoji-in-ui", "warn",
        "Emoji in UI text. Use keyline icons for meaning; IDs and names for facts.",
        "references/content.md#words",
        EMOJI,
    ),
    Rule(
        "greeting", "warn",
        "Greeting header. Replace with context: period, what changed, what needs attention.",
        "references/content.md#greetings-and-headers",
        re.compile(r"\bWelcome back\b|\bHey there\b|\bHello there\b", re.I),
    ),
    Rule(
        "filler-copy", "warn",
        "Filler or cheerleading copy. Say the specific fact or outcome.",
        "references/content.md#words",
        re.compile(
            r"\b(?:unlock (?:your|the)|seamless(?:ly)?|supercharge[sd]?|elevate your|"
            r"all-in-one|next-gen(?:eration)?|revolutioni[sz]e|empower(?:s|ing)?|"
            r"effortless(?:ly)?|game[- ]?changer|crush(?:ing)? it|cutting-edge|"
            r"world-class|best-in-class|at your fingertips|let'?s go|reimagined|"
            r"built for the way you|say goodbye to|not just an? [^.<]{2,40}[.,;—–-]+ ?it'?s)\b",
            re.I,
        ),
    ),
    Rule(
        "generic-cta", "info",
        "Generic button label. Use verb + object (\"Export CSV\", \"Invite member\").",
        "references/content.md#words",
        re.compile(
            r">\s*(?:Submit|Click here|Learn more|Read more)\s*<|"
            r"\b(?:label|text|title|children)\s*[:=]\s*[\"'](?:Submit|Click here|Learn more|Read more)[\"']"
        ),
    ),
    Rule(
        "hype-badge", "info",
        "Hype badge. Remove NEW/PRO/BETA/HOT pills unless the status really matters.",
        "references/fix-pass.md#1-declutter-cut-what-nobody-reads",
        re.compile(r">\s*(?:NEW|PRO|BETA|HOT)\s*<"),
    ),
    Rule(
        "icon-circle", "info",
        "Icon or initials in a colored circle. Delete it, or use a real face or logo.",
        "references/foundations.md#icons-and-imagery",
        check=_icon_circle,
    ),
    Rule(
        "default-font", "info",
        "Font that generated pages reach for first. Keep it only if you can say why it fits this product.",
        "references/foundations.md#typography",
        re.compile(
            rf"(?:font-family|--[\w-]*(?:font|display|serif|sans|heading|body)[\w-]*)\s*:\s*[\"']?(?:{DEFAULT_SERIFS}|{DEFAULT_SANS})\b(?![ _][A-Z])|"
            rf"import\s*\{{[^}}]*\b(?:{DEFAULT_SERIFS}|{DEFAULT_SANS})\b(?!_)[^}}]*\}}\s*from\s*[\"']next/font/google"
        ),
    ),
    Rule(
        "starter-tokens", "warn",
        "The placeholder palette from assets/ is still in use. Replace it with the direction's values.",
        "references/directions.md#derive-it-from-the-product",
        re.compile(r"(?:--accent|\baccent)\s*:\s*[\"']?#2b2d2e\b", re.I),
    ),
    Rule(
        "side-stripe", "info",
        "Colored stripe down one side. Use a background step, or the status as text with a dot.",
        "references/foundations.md#surfaces-radius-and-elevation",
        re.compile(
            r"(?<![\w-])border-(?:left|right|inline-start|inline-end)\s*:\s*(?:[3-9]|1\d)px\s+solid\b|"
            r"(?<![\w-])border-[lrse]-(?:4|8)(?![\w-])"
        ),
    ),
    Rule(
        "hover-lift", "info",
        "Rises or grows on hover. Change the background or border; keep movement for things that move.",
        "references/foundations.md#motion",
        re.compile(
            r"(?<![\w-])(?:group-)?hover:(?:-translate-y-|scale-1)[\w.\[\]]+|"
            r":hover[^{]*\{[^}]*transform\s*:\s*(?:translateY\(\s*-|scale\(\s*1\.)"
        ),
    ),
    Rule(
        "fake-window", "info",
        "Drawn window buttons. Show the real product, or its output, without the frame.",
        "references/patterns/landing-page.md#the-hero",
        re.compile(r"#(?:ff5f5[67]|febc2e|ffbd2e|28c840|27c93f)\b", re.I),
    ),
    Rule(
        "attention-animation", "warn",
        "Bouncing or pinging element. Motion should explain a change, not ask for attention.",
        "references/foundations.md#motion",
        re.compile(r"(?<![\w-])animate-(?:bounce|ping)\b"),
    ),
    Rule(
        "off-scale-spacing", "info",
        "Spacing off the 4/8 scale. Use the spacing tokens.",
        "references/foundations.md#layout-and-spacing",
        check=_off_scale_spacing,
    ),
    Rule(
        "pure-black", "info",
        "Pure black background. Use a deep tinted neutral.",
        "references/foundations.md#color",
        re.compile(
            r"backgroundColor\s*:\s*[\"'](?:#000(?:000)?|black)[\"']|"
            r"background(?:-color)?\s*:\s*(?:#000(?:000)?\b|black\b|rgb\(\s*0\s*,?\s*0\s*,?\s*0\s*\))|"
            r"(?<![\w-])bg-black\b(?!/)",
            re.I,
        ),
    ),
    Rule(
        "font-scaling-off", "error",
        "Text ignores the system font size. Fix the layout, or cap one label with maxFontSizeMultiplier.",
        "references/patterns/mobile.md#react-native-and-expo",
        re.compile(r"\ballowFontScaling\s*[=:]\s*\{?\s*false\b"),
    ),
]

FOCUS_REMOVED = Rule(
    "focus-removed", "error",
    "Focus outline removed with no :focus-visible replacement in this file.",
    "references/accessibility-and-rtl.md#states",
    re.compile(r"outline\s*:\s*(?:none|0)\b|(?<![\w-])(?:focus:)?outline-none\b", re.I),
)

PROJECT_RULES = {
    "color-sprawl": ("warn", "references/foundations.md#color"),
    "hue-sprawl": ("info", "references/foundations.md#color"),
    "font-size-sprawl": ("warn", "references/foundations.md#typography"),
    "radius-sprawl": ("info", "references/foundations.md#surfaces-radius-and-elevation"),
    "default-editorial": ("warn", "references/directions.md#house-looks-the-defaults-to-avoid"),
    "no-reduced-motion": ("info", "references/accessibility-and-rtl.md#accessibility"),
}
LIMITS = {"hex": 12, "hues": 4, "font_sizes": 8, "radii": 4}

HEX = re.compile(r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")
TW_HUE = re.compile(rf"(?<![\w-])(?:{TW_COLOR_PREFIX})-({CHROMATIC})-{TW_SHADE}\b")
COLOR_FUNCTION = re.compile(r"\b(?:hsla?|oklch|oklab|lch|lab)\(\s*[^)v]+\)", re.I)  # "v": skip var()
PAGE_COLOR = re.compile(r"(?:--(?:color-)?(?:bg|background|paper|page|canvas|cream)|\bbg)\s*:\s*[\"']?(#[0-9a-f]{6})\b", re.I)
BODY_COLOR = re.compile(r"\b(?:body|html)\b[^{}]*\{[^}]*?background(?:-color)?\s*:\s*(#[0-9a-f]{6})\b", re.I)
ACCENT_COLOR = re.compile(r"(?:--(?:color-)?(?:accent|primary|brand)|\baccent)\s*:\s*[\"']?(#[0-9a-f]{6})\b", re.I)
DEFAULT_SERIF = re.compile(rf"\b(?:{DEFAULT_SERIFS})\b")
RN_FONT_SIZE = re.compile(r"\bfontSize\s*:\s*(\d+(?:\.\d+)?)\s*(?=[,}]|$)")
RN_RADIUS = re.compile(r"\bborderRadius\s*:\s*(\d{1,2}(?:\.\d+)?)\s*(?=[,}]|$)")  # 100+ is a pill
CSS_FONT_SIZE = re.compile(r"font-size\s*:\s*([\d.]+(?:px|rem|em))", re.I)
TW_FONT_SIZE = re.compile(r"(?<![\w-])text-(xs|sm|base|lg|[2-9]?xl|\[[\d.]+(?:px|rem)\])(?![\w-])")
CSS_RADIUS = re.compile(r"border-radius\s*:\s*([^;}{]+)", re.I)
TW_RADIUS = re.compile(r"(?<![\w-])rounded(?:-(none|sm|md|lg|[2-3]?xl|full|\[[^\]]+\]))?(?![\w-])")
ANIMATION = re.compile(
    r"@keyframes|(?<![\w-])animation\s*:|(?<![\w-])animate-(?!none)[a-z]|"
    # Reanimated follows the system's reduced-motion setting by default; core Animated does not
    r"\bAnimated\.(?:timing|spring|loop)\(",
    re.I,
)
REDUCED_MOTION = re.compile(
    r"prefers-reduced-motion|motion-reduce|motion-safe|isReduceMotionEnabled|useReducedMotion"
)


def _normalize_hex(value: str) -> str:
    value = value.lower().lstrip("#")
    if len(value) == 3:
        value = "".join(ch * 2 for ch in value)
    return value


def _hls(value: str):
    red, green, blue = (int(value.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4))
    hue, light, saturation = colorsys.rgb_to_hls(red, green, blue)
    return hue * 360, light, saturation


def _collect_look(text: str, stats: ProjectStats) -> None:
    for value in PAGE_COLOR.findall(text) + BODY_COLOR.findall(text):
        hue, light, saturation = _hls(value)
        if 25 <= hue <= 65 and light > 0.86 and saturation > 0.12:
            stats.cream_page = True
    for value in ACCENT_COLOR.findall(text):
        hue, light, saturation = _hls(value)
        if 8 <= hue <= 32 and saturation > 0.4 and 0.2 < light < 0.8:
            stats.clay_accent = True
    if DEFAULT_SERIF.search(text):
        stats.default_serif = True


def _line_ignores(line: str) -> Optional[Set[str]]:
    """Return None if nothing is ignored, an empty set for all rules, or the rule ids."""
    found = IGNORE_LINE.search(line)
    if not found:
        return None
    if not found.group(1):
        return set()
    return {part.strip() for part in re.split(r"[,\s]+", found.group(1)) if part.strip()}


def _collect_stats(line: str, stats: ProjectStats) -> None:
    if CUSTOM_PROPERTY.match(line):
        return  # token definitions are the system, not sprawl
    stats.hex_colors.update(_normalize_hex(h) for h in HEX.findall(line))
    stats.hex_colors.update(re.sub(r"\s+", "", color.lower()) for color in COLOR_FUNCTION.findall(line))
    stats.tw_hues.update(TW_HUE.findall(line))
    stats.font_sizes.update(CSS_FONT_SIZE.findall(line))
    stats.font_sizes.update("rn:" + size for size in RN_FONT_SIZE.findall(line))
    stats.radii.update("rn:" + size for size in RN_RADIUS.findall(line) if float(size) > 0)
    stats.font_sizes.update("tw:" + size for size in TW_FONT_SIZE.findall(line))
    for value in CSS_RADIUS.findall(line):
        if "var(" not in value:
            stats.radii.add(value.strip())
    for value in TW_RADIUS.findall(line):
        if value not in ("none", "full"):
            stats.radii.add("tw:" + (value or "base"))


def scan_text(text: str, path: str, stats: Optional[ProjectStats] = None) -> List[Finding]:
    """Scan one file's text. Updates stats (if given) for project-level rules."""
    if IGNORE_FILE.search(text):
        return []
    findings: List[Finding] = []
    has_focus_visible = "focus-visible" in text
    if stats is not None:
        if REDUCED_MOTION.search(text):
            stats.has_reduced_motion = True
        if ANIMATION.search(text):
            stats.animated_files.append(path)
        _collect_look(text, stats)

    is_token_file = bool(TOKEN_FILE.match(os.path.basename(path)))
    rules = RULES if has_focus_visible else RULES + [FOCUS_REMOVED]
    for number, line in enumerate(text.splitlines(), start=1):
        ignored = _line_ignores(line)
        if ignored is not None and not ignored:
            continue
        for rule in rules:
            if ignored and rule.id in ignored:
                continue
            snippet = rule.matches(line)
            if snippet is None:
                continue
            column = line.find(snippet) + 1 if snippet in line else 1
            findings.append(Finding(
                rule.id, rule.severity, rule.message, rule.ref, path,
                number, column, snippet.strip()[:80],
            ))
        if stats is not None and not is_token_file:
            _collect_stats(line, stats)
    return findings


def project_findings(stats: ProjectStats) -> List[Finding]:
    found: List[Finding] = []

    def add(rule_id: str, message: str) -> None:
        severity, ref = PROJECT_RULES[rule_id]
        found.append(Finding(rule_id, severity, message, ref, "(project)"))

    if len(stats.hex_colors) > LIMITS["hex"]:
        add("color-sprawl",
            f"{len(stats.hex_colors)} distinct colors outside token definitions "
            f"(aim for <= {LIMITS['hex']}). Move colors into tokens.")
    if len(stats.tw_hues) > LIMITS["hues"]:
        add("hue-sprawl",
            f"{len(stats.tw_hues)} Tailwind hues in use ({', '.join(sorted(stats.tw_hues))}). "
            "One accent; other hues only for status or categories.")
    if len(stats.font_sizes) > LIMITS["font_sizes"]:
        add("font-size-sprawl",
            f"{len(stats.font_sizes)} distinct font sizes (aim for <= {LIMITS['font_sizes']}). "
            "Collapse to the type scale.")
    if len(stats.radii) > LIMITS["radii"]:
        add("radius-sprawl",
            f"{len(stats.radii)} distinct radius values (aim for <= {LIMITS['radii']}). "
            "Use one radius family.")
    if stats.cream_page and (stats.default_serif or stats.clay_accent):
        parts = ["cream page"]
        parts += ["one of the usual display serifs"] if stats.default_serif else []
        parts += ["terracotta or orange accent"] if stats.clay_accent else []
        add("default-editorial",
            f"The second default look: {' + '.join(parts)}. Keep it only if the product or the user asked for it.")
    if stats.animated_files and not stats.has_reduced_motion:
        add("no-reduced-motion",
            f"Animations in {len(stats.animated_files)} file(s) but no reduced-motion "
            "handling anywhere.")
    return found


def iter_files(paths: Iterable[str]) -> Iterable[str]:
    for root_path in paths:
        if os.path.isfile(root_path):
            yield root_path
            continue
        for directory, subdirs, files in os.walk(root_path):
            subdirs[:] = sorted(d for d in subdirs if d not in SKIP_DIRS and not d.startswith("."))
            for name in sorted(files):
                if ".min." in name:
                    continue
                if os.path.splitext(name)[1].lower() in EXTENSIONS:
                    yield os.path.join(directory, name)


def scan_paths(paths: Iterable[str]) -> List[Finding]:
    stats = ProjectStats()
    findings: List[Finding] = []
    for path in iter_files(paths):
        try:
            if os.path.getsize(path) > MAX_FILE_BYTES:
                continue
            with open(path, encoding="utf-8", errors="replace") as handle:
                text = handle.read()
        except OSError as error:
            print(f"warning: cannot read {path}: {error}", file=sys.stderr)
            continue
        findings.extend(scan_text(text, path, stats))
    findings.extend(project_findings(stats))
    return findings


def format_text(findings: List[Finding]) -> str:
    if not findings:
        return "No mechanical tells found. Now run audit_page.js on the rendered page and check hierarchy by eye (references/tells.md)."
    lines: List[str] = []
    current = None
    for item in findings:
        if item.path != current:
            current = item.path
            if lines:
                lines.append("")
            lines.append(item.path)
        location = f"{item.line}:{item.column}" if item.line else "-"
        detail = f"  `{item.snippet}`" if item.snippet else ""
        lines.append(f"  {location:<8} {item.severity:<5} {item.rule:<20} {item.message}{detail}")
    counts: Dict[str, int] = {name: 0 for name in SEVERITIES}
    for item in findings:
        counts[item.severity] += 1
    files = len({item.path for item in findings if item.path != "(project)"})
    lines.append("")
    lines.append(
        f"{counts['error']} error, {counts['warn']} warn, {counts['info']} info in {files} file(s). "
        "Fix each finding or suppress it on purpose."
    )
    return "\n".join(lines)


def list_rules() -> str:
    rows = [(rule.id, rule.severity, rule.message) for rule in RULES + [FOCUS_REMOVED]]
    rows += [(rule_id, severity, f"Project-level check ({ref})") for rule_id, (severity, ref) in PROJECT_RULES.items()]
    return "\n".join(f"{rule_id:<20} {severity:<5} {message}" for rule_id, severity, message in rows)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Scan UI files for generic-AI-UI tells.")
    parser.add_argument("paths", nargs="*", help="Files or directories to scan")
    parser.add_argument("--json", action="store_true", help="Print findings as JSON")
    parser.add_argument("--min-severity", choices=SEVERITIES, default="info",
                        help="Hide findings below this severity (default: info)")
    parser.add_argument("--fail-on", choices=SEVERITIES + ("never",), default="error",
                        help="Exit 1 if a finding is at or above this severity (default: error)")
    parser.add_argument("--ignore", default="", metavar="RULE[,RULE]",
                        help="Rules to turn off, for app types that relax them (references/app-types.md)")
    parser.add_argument("--list-rules", action="store_true", help="List rules and exit")
    args = parser.parse_args(argv)

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="backslashreplace")

    if args.list_rules:
        print(list_rules())
        return 0
    if not args.paths:
        parser.error("give at least one file or directory")
    missing = [path for path in args.paths if not os.path.exists(path)]
    if missing:
        parser.error("not found: " + ", ".join(missing))

    skipped = {rule_id.strip() for rule_id in args.ignore.split(",") if rule_id.strip()}
    unknown = skipped - {rule.id for rule in RULES + [FOCUS_REMOVED]} - set(PROJECT_RULES)
    if unknown:
        parser.error("unknown rule: " + ", ".join(sorted(unknown)))

    floor = SEVERITY_RANK[args.min_severity]
    findings = [f for f in scan_paths(args.paths) if SEVERITY_RANK[f.severity] >= floor and f.rule not in skipped]

    if args.json:
        print(json.dumps([asdict(f) for f in findings], indent=2, ensure_ascii=False))
    else:
        print(format_text(findings))

    if args.fail_on == "never":
        return 0
    threshold = SEVERITY_RANK[args.fail_on]
    return 1 if any(SEVERITY_RANK[f.severity] >= threshold for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main())
