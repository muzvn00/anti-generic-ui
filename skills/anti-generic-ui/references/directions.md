# Directions

Pick one direction per project and state it in one line in your brief. Choose from the product and its users, not from habit: if the last project was "Quiet ink tool", look hard at whether another one fits better this time. A specific real-world reference that fits the product (a printed timetable, a lab notebook, a ship's chart) is also a valid direction.

Each direction below has a feel, the decisions it implies, and starting token values for `assets/tokens.css`. The values are starting points: adjust the hue to the product, keep the relationships.

## Contents
- [Quick catalog](#quick-catalog)
- [Quiet ink tool](#quiet-ink-tool)
- [Editorial](#editorial)
- [Swiss / grid](#swiss--grid)
- [Technical / terminal](#technical--terminal)
- [Warm product](#warm-product)
- [Calm finance](#calm-finance)
- [Bold / brutalist](#bold--brutalist)
- [Soft tactile](#soft-tactile)

## Quick catalog

| Direction | Feel | Fits |
|---|---|---|
| Quiet ink tool | Precise, calm, premium | SaaS tools, schedulers, CRMs, internal tools, AI tools |
| Editorial | Magazine, confident | Publishing, research, portfolios, content-heavy marketing |
| Swiss / grid | Rational, precise | Data products, transit, docs, design-literate audiences |
| Technical / terminal | Dense, pro tool | Dev tools, observability, CI, trading terminals |
| Warm product | Friendly, human | Consumer apps, health, education, small business |
| Calm finance | Trustworthy, quiet | Banking, accounting, payroll, insurance |
| Bold / brutalist | Loud, memorable | Campaigns, creative studios, events, launches |
| Soft tactile | Playful, consumer | Social, games, kids, lifestyle |

## Quiet ink tool

Near-monochrome. Warm or cool off-white surfaces, near-black ink for the primary button, toggles and the selected item. Integration logos and faces are the only real color. One muted semantic set for status.

- **Type**: one neo-grotesk (Inter, Geist, Söhne-like) at 400/500, plus a mono for data, timestamps and tiny overlines. Optional serif for the wordmark only.
- **Surfaces**: hairlines, background-step active states, soft radius (8–12 on items, 16–24 on panels). Shadow only on the one floating card and menus.
- **Signature move**: one bespoke data module per screen (mini calendar, pipeline bar, run histogram).
- **Dark variant**: deep tinted charcoal, surfaces get lighter as they rise, primary button inverted (cream fill, ink text). Partial dark also works: a dark icon rail or header band over a light panel.

```css
--bg: #f7f6f3; --surface: #ffffff; --surface-2: #efeeea; --line: #e4e2dc;
--text: #1b1b1a; --text-2: #6b6a65; --text-3: #9b9a94;
--accent: #1b1b1a; --accent-text: #ffffff;
--ok: #4f7a5a; --warn: #a0702a; --bad: #b4533c;
--font-sans: "Inter", system-ui, sans-serif; --font-mono: "JetBrains Mono", ui-monospace, monospace;
--radius-sm: 8px; --radius-md: 12px; --radius-lg: 20px;
```

## Editorial

Off-white paper, ink text, one bold accent used sparingly. Big confident headlines, long-form reading, hairline rules.

- **Type**: serif display (Fraunces, Instrument Serif, Newsreader) + clean sans for UI (Inter Tight, Source Sans 3). Large size jumps.
- **Surfaces**: sharp (0–4 radius), rules instead of boxes, lots of whitespace, asymmetric columns.

```css
--bg: #f6f3ec; --surface: #fbf9f4; --line: #d9d3c5;
--text: #1a1814; --text-2: #5e584c;
--accent: #c2410c; --accent-text: #ffffff;
--font-display: "Fraunces", Georgia, serif; --font-sans: "Inter Tight", system-ui, sans-serif;
--radius-sm: 2px; --radius-md: 4px; --radius-lg: 4px;
```

## Swiss / grid

Strict grid, flush-left text, big weight contrast, one strong primary color. Nothing decorative.

- **Type**: one neo-grotesk (Helvetica Now, Inter Display, Neue Haas-like) with heavy/regular contrast; numbers large.
- **Surfaces**: no shadows, 0–4 radius, color blocks and rules.

```css
--bg: #ffffff; --surface: #f4f4f4; --line: #111111;
--text: #111111; --text-2: #555555;
--accent: #e11d2a; --accent-text: #ffffff;
--font-sans: "Inter Display", "Helvetica Neue", Arial, sans-serif;
--radius-sm: 0; --radius-md: 2px; --radius-lg: 4px;
```

## Technical / terminal

Dense, keyboard-first, dark tinted neutral with one signal color. Data is the interface.

- **Type**: sans for labels + mono for all data (IBM Plex Sans + IBM Plex Mono, Geist + Geist Mono). 13–14px base.
- **Surfaces**: compact 28–32px rows, 1px borders, tiny radius (2–6), no shadows. Status by small dots and text.

```css
--bg: #0f1112; --surface: #16191b; --surface-2: #1d2124; --line: #272c30;
--text: #e6e8e6; --text-2: #9aa29e; --text-3: #6a716d;
--accent: #c6f432; --accent-text: #0f1112;
--ok: #6cc28a; --warn: #e2b04a; --bad: #ef6a5a;
--font-sans: "IBM Plex Sans", system-ui, sans-serif; --font-mono: "IBM Plex Mono", ui-monospace, monospace;
--radius-sm: 3px; --radius-md: 4px; --radius-lg: 6px;
```

## Warm product

Cream and sand neutrals, an earthy accent, friendly but adult.

- **Type**: humanist or soft grotesk (Bricolage Grotesque, Manrope) for headings + Geist or DM Sans for UI.
- **Surfaces**: soft radius (10–14), background steps, minimal shadows, real photos and faces.

```css
--bg: #f5efe6; --surface: #fffaf3; --surface-2: #ede4d6; --line: #e2d6c3;
--text: #2b241c; --text-2: #75695a;
--accent: #b5562b; --accent-text: #fffaf3;
--font-display: "Bricolage Grotesque", system-ui, sans-serif; --font-sans: "DM Sans", system-ui, sans-serif;
--radius-sm: 8px; --radius-md: 12px; --radius-lg: 16px;
```

## Calm finance

Cool tinted neutrals, a deep ink or green accent, generous spacing, nothing that moves unless money moves.

- **Type**: neutral sans with excellent tabular figures (Inter, IBM Plex Sans); mono for amounts in tables.
- **Surfaces**: borders, restrained radius (6–8), green/red only for change.

```css
--bg: #f4f6f7; --surface: #ffffff; --surface-2: #eaeef0; --line: #dbe1e4;
--text: #142026; --text-2: #5a6970;
--accent: #0f4c45; --accent-text: #ffffff;
--ok: #2f7d4f; --bad: #b23b3b;
--radius-sm: 4px; --radius-md: 6px; --radius-lg: 8px;
```

## Bold / brutalist

High contrast, one saturated color, oversized type, visible structure. Memorable on purpose.

- **Type**: heavy display (Archivo Black, Space Grotesk Bold, Druk-like) + a plain mono or grotesk.
- **Surfaces**: thick 2–3px borders, hard offset shadows (the only direction where they're allowed on static elements), 0 radius.

```css
--bg: #fffdf5; --surface: #ffffff; --line: #000000;
--text: #000000; --text-2: #333333;
--accent: #ffd400; --accent-text: #000000;
--shadow-hard: 4px 4px 0 #000000;
--radius-sm: 0; --radius-md: 0; --radius-lg: 0;
```

## Soft tactile

Pastel neutral base with one saturated accent, larger radius, gentle depth and playful but short motion.

- **Type**: rounded sans (Nunito, Quicksand for display only, or Rubik) + a plain sans for body.
- **Surfaces**: radius 16–24, subtle layered depth, illustrations with one consistent style.

```css
--bg: #f6f4fb; --surface: #ffffff; --surface-2: #eeeaf7; --line: #e3def0;
--text: #221f2e; --text-2: #6c6780;
--accent: #ff5a36; --accent-text: #ffffff;
--font-sans: "Rubik", system-ui, sans-serif;
--radius-sm: 10px; --radius-md: 16px; --radius-lg: 24px;
```

Note that even the playful direction does not use violet by default; pick the accent from the product.
