---
name: anti-generic-ui
description: Use when building or restyling any UI (dashboards, landing pages, app screens, components) to avoid the generic AI look and produce intentional, crafted design with clear hierarchy, a real visual direction and polished details.
---

# Anti-generic UI

AI-generated UI looks the same because it ships the defaults: indigo/violet gradients, Inter, `rounded-2xl` + `shadow-lg` on everything, an icon in a colored circle next to every title, equal grids of identical cards, "Welcome back 👋", and hero → 3 feature cards → testimonials → CTA. Every element is decorated equally, so nothing is important and nothing feels designed.

Good UI comes from **decisions**: a clear direction, a small token system, strong hierarchy, real content, and finished details. Most fixes are subtraction.

---

## Workflow (always in this order)

### 1. Brief (before any code)
Write these down, briefly, in your reasoning:
- **Who** uses this screen and in what situation (glancing on mobile? working 8h/day?).
- **The one thing** they must see or do first.
- **Content inventory**: the real data, labels and actions. Use the user's domain words. If data is missing, invent *realistic* data (see Content).
- **Density**: is this a calm marketing page, or a dense work tool? This changes everything.

### 2. Direction (pick one, commit to it)
Never "modern, clean, minimal": that is the generic default. Choose a concrete direction from the catalog below (or a specific real-world reference that fits the product) and state it in one line. Vary it between projects; don't always pick the same one.

### 3. Tokens (define a tiny system before components)
Write CSS variables or a theme object first: colors, type scale, spacing, radius, elevation, motion. Components only use tokens. This alone kills most randomness.

### 4. Layout and hierarchy
Block out the page in grayscale with real content before styling. Decide what is primary, secondary and tertiary.

### 5. Build
Apply the rules below.

### 6. Removal pass
Go through the **Tells checklist**. Delete or downgrade every tell. Prefer removing over restyling. When unsure, remove it and see if anything is lost.

### 7. Critique (render it if you can; screenshot it)
- **Squint test**: blur your eyes. The first thing you see must be "the one thing" from the brief. If it isn't, fix hierarchy, not decoration.
- **Grayscale test**: hierarchy must still work without color.
- **Swap test**: if you could swap the logo onto any other SaaS and nobody would notice, it's still generic. Push the direction further.
- **Real-content test**: long names, empty values, 0 and 1,000,000, error states: does it still hold?

### 8. Report
In the reply, say in 2-3 lines: the direction chosen, and what you removed in the removal pass.

---

## The 5 core rules

1. **One fixed color.** Neutral surfaces + one accent. No gradient headers, no gradient chart fills, no rainbow. Status colors (green/red/amber) only carry meaning, never decoration.
2. **The content is the hero.** Remove colored icon badges next to every stat or title. If an icon doesn't help someone find or understand something, delete it.
3. **One primary, the rest secondary.** Never an equal grid of same-size cards by default. One item is big (e.g. the main KPI with its breakdown); others are smaller, grouped and quieter. Size, weight and position show importance.
4. **Shadow only for what floats.** Flat surfaces use a subtle border or a background step. Shadows only on menus, popovers, modals, toasts, dragged items. One radius scale, used everywhere.
5. **Numbers with meaning.** Every metric gets context: a period ("1–31 Aug 2026") and a comparison ("+12.5% vs last month"). Tabular figures, right-aligned numeric columns. Replace greetings with useful context.

---

## Color

- **Tinted neutrals**, not pure gray: mix a little of the accent hue (or a warm/cool bias) into the neutral ramp. Avoid pure `#000` and `#fff` for large areas.
- **Proportion ~ 60/30/10**: background / surfaces and text / accent. The accent should cover a small area: primary button, active state, selected item, one highlighted data series.
- **Don't default to indigo/violet/blue-purple.** Pick the accent from the direction and product (ink blue, signal orange, forest green, oxblood, mustard, electric lime…).
- **Dark mode is not inverted light mode.** Elevate surfaces by making them *lighter*, not with shadows. Desaturate and slightly lighten the accent. Avoid pure black backgrounds; use a deep tinted neutral.
- **Contrast**: body text ≥ 4.5:1, large text and UI parts ≥ 3:1. Secondary text is lighter, not tiny *and* light.
- **Charts**: one hue plus gray. Highlight the series that matters in the accent; comparisons and history in neutral. No gradient area fills by default.

## Typography

- **Make a type decision.** Max 2 families (+ optional mono). A display face with character for headings and a highly readable face for UI/body, or one strong family used with real weight contrast.
- Example pairings (rotate; match the direction, don't reuse the same one every time):
  - Editorial: Fraunces / Instrument Serif + Inter Tight or Source Sans 3
  - Technical: IBM Plex Sans + IBM Plex Mono / JetBrains Mono
  - Warm product: Bricolage Grotesque or Manrope + Geist or DM Sans
  - Arabic: IBM Plex Sans Arabic, Readex Pro, Alexandria, Noto Kufi Arabic (headings), Noto Sans Arabic (body)
- **A real scale** with visible jumps, e.g. 12 / 14 / 16 / 20 / 28 / 40 / 56. Few sizes, used consistently.
- **Hierarchy via weight and size, not color alone.** Labels small and muted; values big and strong.
- Headings: line-height 1.05–1.2, slightly negative letter-spacing at large sizes. Body: line-height 1.45–1.6, line length 55–75 characters.
- **Sentence case** for buttons, labels and headings. All-caps only for tiny overlines, with added letter-spacing.
- `font-variant-numeric: tabular-nums` for any numbers that update or align.

## Layout and hierarchy

- Use a **grid** (e.g. 12 columns or a clear column system) and align everything to it. Left-align text by default; center only short, isolated content.
- **Break symmetry on purpose**: mix sizes (one 2-column-wide block next to stacked small ones) instead of equal tiles.
- **Group by proximity**, not by boxing everything. Spacing *between* groups must be clearly larger than spacing *within* groups.
- **Spacing scale** on a 4/8 base (4, 8, 12, 16, 24, 32, 48, 64, 96). Never random values.
- **One primary action per view.** Other actions are secondary (outline/ghost) or tertiary (text link).
- **Density matches use**: work tools can be compact (32–36px rows, 13–14px text); marketing pages breathe.
- Avoid **cards inside cards**. If a section needs a container, the items inside don't.

## Surfaces, radius and elevation

- Three ways to separate: **space**, **background step**, **1px border**. Use shadows last.
- **Elevation levels**: 0 (page), 1 (surface, border or bg step), 2 (floating: menu/popover, soft shadow), 3 (modal, stronger shadow + overlay). Nothing else.
- **Radius scale** tied to the direction: sharp (0–4), soft (6–10), round (12–20). Pick one family. **Nested radius**: inner radius = outer radius − padding.
- Pills only for tags/status, not every button. No badges and chips on everything.

## Icons and imagery

- One icon set, one stroke width, one size per context (16 inline, 20 in nav).
- Icons go where they speed up scanning (navigation, actions, status), not next to every heading.
- No icon-in-colored-circle by default.
- Prefer real product screenshots, real data and specific illustrations over generic abstract blobs, 3D shapes and stock gradients.

## Content and copy

- **Real, specific words** from the user's domain. Ban filler: "Unlock your potential", "Seamless", "Supercharge", "Elevate", "All-in-one", "Next-gen".
- **Realistic data**: non-round numbers ($48,317 not $50,000), varied deltas (+3.1%, −0.8%, +12.4%), realistic names in the target language, real dates.
- **Buttons are verbs + object**: "Export CSV", "Invite member", not "Submit" or "Click here".
- Replace greetings with **useful context**: period, status, what changed, what needs attention.
- Write empty states that tell people what to do next.

## Dashboards and data

- One **hero metric** with its breakdown; secondary metrics compact and grouped.
- Every number: label, value, period, comparison. Units next to values.
- Tables: right-align numbers, left-align text, tabular figures, light or no vertical lines, row hover, sticky header for long tables.
- Charts: minimal axes, light gridlines, label directly instead of legends when possible, highlight the latest value or the anomaly. Avoid donut/pie for more than 3 parts and never 3D.
- Status colors only on the values that need attention, not on every delta.

## Landing pages

- Don't ship the hero → 3 icon cards → testimonials → CTA template unchanged.
- Lead with the product itself (real screenshot, live demo, concrete outcome) and one specific headline.
- One idea per section; **vary section rhythm** (full-bleed, split, dense list, big quote) instead of repeating the same block.
- Proof must be specific: numbers, names, logos the user actually has. Never fabricate testimonials.

## States and details (what makes UI feel crafted)

- Every interactive element has **hover, focus-visible, active, disabled** states. Visible focus rings, never removed.
- **Loading**: skeletons that match the real layout, not a centered spinner for the whole page.
- **Empty, error and success** states designed, not left blank.
- Consistent **alignment of icons and text baselines**; truncation with ellipsis + tooltip for long values.
- Minimum touch target 40–44px on mobile.

## Motion

- Purposeful only: feedback, continuity, spatial meaning. 120–250ms, ease-out for entering, ease-in for leaving.
- No bouncy or staggered animations on everything; no animated gradients.
- Respect `prefers-reduced-motion`.

## RTL and multilingual

- Use logical CSS properties (`margin-inline-start`, `padding-inline`, `inset-inline-end`) so layouts mirror correctly.
- Mirror directional icons (arrows, chevrons, back) in RTL; don't mirror logos, media controls, or charts' time axis unless the product requires it.
- Choose fonts designed for the script; check line-height (Arabic often needs more).
- Keep numbers, currencies and dates formatted for the locale (`Intl.NumberFormat`, `Intl.DateTimeFormat`).

## Accessibility (baked in, not added later)

- Semantic HTML first (button, nav, main, table, label).
- Color never the only signal (add text, icon or shape).
- Contrast targets above; keyboard navigation works in a logical order.

## Tailwind / component-library notes

- Override the theme: define your own colors, radius, shadows and fonts. Don't ship default `indigo-*`, `shadow-lg`, `rounded-2xl` everywhere.
- With shadcn/ui or similar: change the tokens (`--primary`, `--radius`, fonts) so it doesn't look like every other shadcn app.

---

## Direction catalog (pick one per project)

| Direction | Feel | Color | Type | Surfaces |
|---|---|---|---|---|
| Editorial | Magazine, confident | Off-white paper, ink, one bold accent | Serif display + clean sans | Sharp, hairline rules, lots of whitespace |
| Swiss / grid | Rational, precise | White/black + one strong primary (red, blue) | Neo-grotesk, big weight contrast | Strict grid, no shadows, 0–4 radius |
| Technical / terminal | Dense, pro tool | Dark tinted neutral + signal color (lime, amber) | Sans + mono for data | Compact rows, borders, tiny radius |
| Warm product | Friendly, human | Warm neutrals (cream, sand) + earthy accent | Humanist or soft grotesk | Soft radius, bg steps, minimal shadows |
| Calm finance | Trustworthy, quiet | Cool tinted neutrals + deep ink/green | Neutral sans, tabular figures | Borders, generous spacing, restrained |
| Bold / brutalist | Loud, memorable | High contrast, one saturated color | Heavy display, oversized type | Thick borders, hard shadows, 0 radius |
| Soft tactile | Playful, consumer | Pastel neutral + one saturated accent | Rounded sans | Larger radius, subtle depth, playful motion |

---

## Tells checklist (removal pass)

Color and decoration
- [ ] Purple/blue/indigo gradients, gradient text, glassmorphism, glowing blobs
- [ ] More than one decorative accent color
- [ ] Colored icon circles next to titles/stats

Type
- [ ] Inter/system font with no decision; everything the same weight
- [ ] Too many sizes, or no clear jump between them
- [ ] Emoji in headings or greetings; Title Case Everywhere

Layout
- [ ] Equal grid of identical cards; no primary element
- [ ] Cards inside cards; everything boxed
- [ ] Everything centered; no grid alignment; random spacing

Surfaces
- [ ] Shadows on static cards; mixed radii; pills, badges and chips on everything

Content
- [ ] "Welcome back, Name 👋"; filler marketing copy
- [ ] Round fake numbers; the same +12.5% on every metric
- [ ] Generic button labels ("Submit", "Learn more" ×5)

Craft
- [ ] Missing hover/focus/empty/loading/error states
- [ ] Animations on everything; no reduced-motion support
- [ ] Contrast failures; broken RTL or long-text handling

## Final check before delivering

- [ ] Direction stated and visible in color, type and surfaces
- [ ] Tokens defined; no random values in components
- [ ] One clear primary element and one primary action per view
- [ ] Only one decorative accent; status colors only for meaning
- [ ] Shadows only on floating layers; consistent radius
- [ ] Every number has period/comparison; tabular figures
- [ ] Real, specific copy; realistic data
- [ ] All interactive states, empty/loading/error states present
- [ ] Passes squint, grayscale, swap and real-content tests
