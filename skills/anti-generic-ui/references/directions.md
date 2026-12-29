# Directions

A direction is a set of decisions that make sense for one product and would look wrong on another. Derive it first, then use the catalog below for the mechanics.

## Contents
- [Derive it from the product](#derive-it-from-the-product)
- [House looks: the defaults to avoid](#house-looks-the-defaults-to-avoid)
- [Catalog](#catalog)

## Derive it from the product

**Why**: choosing "a tasteful style" from a list gives every product the same tasteful style. Screens built from the product's own world can't converge, because their worlds differ.

1. **List its world.** Write 8–10 concrete things the users see or handle at work: documents, tools, materials, signs, instruments, places. Be literal. For a bakery wholesaler: delivery crates, flour sacks, order slips, oven timers, van doors. Not "warmth" or "craft".
2. **Take each decision from one of them, and name the source.**
   - *Color*: a real object's color ("the blue stencil on the flour sacks"), not a mood.
   - *Type*: the lettering of that world (stencil, timetable, label printer, textbook, ledger, shop sign).
   - *Structure*: how that world lays out information (a slip, a board, a shelf, a map, a logbook, a score). This matters most: a new palette on the same layout is still the same page.
3. **Write three candidates**, one line each. They must differ in structure, not only in color.
4. **Drop the one you would have given any product in this category.** It is usually the first. Also drop any that lands in a house look below.
5. **Choose the one that helps the user most**, and check it against the job: people working in it all day need calm and density; people deciding once can take more character.

Keep the source in the decisions, not as a costume. A clinic tool can borrow the structure of a ward whiteboard; it shouldn't draw a wooden frame and marker strokes.

| Product | First guess (drop) | Derived |
|---|---|---|
| Coffee roaster shop | Cream page, serif headline, brown accent | Cupping form: each coffee is a scored row with its flavor notes, colors taken from the sack printing, stencil caps for lot numbers |
| Home-care scheduling | White cards, blue accent, stat tiles | Ward board: people down the side, the day across, a tape-like strip per visit, cover gaps as visibly empty board |
| Climbing gym app | Dark, neon accent, big photo hero | Route tags: each grade is its hold color, the wall plan is the navigation |
| Dev log viewer | Black, mono everywhere, acid green | Chart recorder: time runs down one continuous strip, quiet mid-gray ground, one pen color for the selected trace |

**When a brand or design system exists**, its color, type and logo win. Derive only the structure and the signature detail.
**When the user names a look**, including one listed below, do that look, and do it with real content and good structure.

## House looks: the defaults to avoid

These are where generated UI lands when nobody decides. The second one is what a model produces when told to avoid the first, so "not purple" is not enough.

| Look | How to recognize it |
|---|---|
| **Indigo SaaS** | Indigo or violet accent, gradients, `rounded-2xl` cards with shadows, icon circles, Inter |
| **Cream editorial** | Cream or beige page, high-contrast serif headline (often one word in italics), terracotta, clay or forest accent, small tracked mono labels, hairlines everywhere |
| **Acid terminal** | Near-black page, one lime, mint or orange accent, mono labels, faint grid or grain, a glowing status dot |
| **Sticker brutalist** | Thick black borders, hard offset shadows, yellow, pink and mint blocks |
| **Bento** | Rounded tiles in mixed sizes, one icon or stat in each, no reading order |

Two signs from the same row are a warning; three mean start the derivation again. A single ingredient is fine when you can name its source: a wine list may be cream because the labels are.

## Catalog

Use the nearest entry for its mechanics: density, surfaces, type contrast. The hex values show the relationships (how far text sits from the page, how strong a line is) and pass contrast checks. **Replace the hues and the fonts with the ones you derived**; shipping an entry unchanged is just another default.

| Direction | Feel | Fits | Goes generic when |
|---|---|---|---|
| Quiet ink tool | Precise, calm | SaaS tools, schedulers, CRMs, internal tools | Nothing on the screen belongs to the product |
| Editorial | Confident, readable | Publishing, research, portfolios | It turns into cream, italics and tiny labels |
| Swiss / grid | Rational, exact | Data products, transit, docs | It is a white page with a red rectangle |
| Technical | Dense, pro | Dev tools, observability, trading | Dark mode and mono stand in for density |
| Warm product | Friendly, adult | Consumer, health, education, small business | Warm means beige |
| Calm finance | Trustworthy, quiet | Banking, accounting, payroll | Every number gets its own card |
| Bold | Loud, memorable | Campaigns, studios, events | Borders and offset shadows replace an idea |
| Soft tactile | Playful, physical | Social, games, kids, lifestyle | Everything is a pastel pill |

### Quiet ink tool

Near-monochrome, so status, faces and third-party logos are the only color.

- **Type**: one sans at 400/500; tabular figures. Character comes from the data module, not the font.
- **Surfaces**: background steps first, then hairlines. Shadow only on menus and the one floating card.
- **Structure**: one working surface that fills the screen, with detail opening beside it.
- **Dark**: deep tinted charcoal, surfaces lighter as they rise, primary button inverted.

```css
--bg: #f3f4f7; --surface: #ffffff; --surface-2: #e8eaf0; --line: #dadde5;
--text: #171a21; --text-2: #5a6070; --text-3: #959bab;
--accent: #1c2333; --accent-text: #ffffff;
--ok: #2c6e4f; --warn: #80570f; --bad: #a83a32;
--font-sans: "Hanken Grotesk", system-ui, sans-serif;
--radius-sm: 6px; --radius-md: 10px; --radius-lg: 16px;
```

### Editorial

Reading comes first. Type and measure do the work; the page has a clear order from top to bottom.

- **Type**: a text face people can read for ten minutes, and big jumps in size. The display face can be a sans, a slab or a condensed; a high-contrast serif is only one option.
- **Surfaces**: sharp, whitespace and columns instead of boxes. Rules only where a newspaper would need one.
- **Structure**: uneven columns, a lead story that is much larger than the rest, captions beside images.

```css
--bg: #eef1ea; --surface: #f8faf5; --surface-2: #e2e7db; --line: #c9d0bf;
--text: #161a12; --text-2: #50574a;
--accent: #8c1d3f; --accent-text: #ffffff;
--font-display: "Besley", Georgia, serif; --font-sans: "Libre Franklin", system-ui, sans-serif;
--radius-sm: 0; --radius-md: 2px; --radius-lg: 2px;
```

### Swiss / grid

A strict grid, flush-left text and extreme weight contrast. Nothing decorative.

- **Type**: one grotesk, heavy against regular, with numbers as the largest thing on the page.
- **Surfaces**: no shadows; color fields and alignment instead of borders.
- **Structure**: 12 columns you can see in the alignment, with whole columns left empty on purpose.

```css
--bg: #ffffff; --surface: #f1f1f1; --line: #111111;
--text: #111111; --text-2: #555555;
--accent: #d4121f; --accent-text: #ffffff;
--font-sans: "Schibsted Grotesk", "Helvetica Neue", Arial, sans-serif;
--radius-sm: 0; --radius-md: 0; --radius-lg: 0;
```

### Technical

Dense and keyboard-first. Data is the interface. It does not have to be dark: control rooms and lab instruments are often mid-gray or light.

- **Type**: sans for labels, mono for values people compare or copy. 13–14px base.
- **Surfaces**: 28–32px rows, 1px borders, tiny radius, no shadows. Status by dot and text.
- **Structure**: panes that resize, one selected thing, everything else following the selection.

```css
--bg: #1a1d23; --surface: #21252c; --surface-2: #2a2f38; --line: #363c47;
--text: #e3e6ea; --text-2: #a5adb9; --text-3: #737c89;
--accent: #7cc7ff; --accent-text: #0e1a24;
--ok: #74c69d; --warn: #e5b567; --bad: #f08a7a;
--font-sans: "IBM Plex Sans", system-ui, sans-serif; --font-mono: "IBM Plex Mono", ui-monospace, monospace;
--radius-sm: 2px; --radius-md: 4px; --radius-lg: 6px;
```

### Warm product

Friendly but adult. Warmth comes from photos of real people, plain words and one unexpected color pair, not from beige.

- **Type**: a humanist or soft grotesk with some character in the headings.
- **Surfaces**: soft radius, background steps, almost no shadow.
- **Structure**: one question or task at a time, in the order a person would explain it.

```css
--bg: #faf0ef; --surface: #ffffff; --surface-2: #f3e2e0; --line: #e8d2cf;
--text: #33191c; --text-2: #734e52;
--accent: #1f6b5c; --accent-text: #ffffff;
--font-sans: "Figtree", system-ui, sans-serif;
--radius-sm: 8px; --radius-md: 12px; --radius-lg: 16px;
```

### Calm finance

Cool neutrals, a deep accent, and nothing that moves unless money moves.

- **Type**: a sans with excellent tabular figures; amounts aligned on the decimal.
- **Surfaces**: borders, restrained radius, green and red only for change.
- **Structure**: a statement: opening balance, what happened, closing balance.

```css
--bg: #f4f6f7; --surface: #ffffff; --surface-2: #eaeef0; --line: #dbe1e4;
--text: #142026; --text-2: #5a6970;
--accent: #0f4c45; --accent-text: #ffffff;
--ok: #2b7549; --bad: #b23b3b;
--font-sans: "Public Sans", system-ui, sans-serif;
--radius-sm: 4px; --radius-md: 6px; --radius-lg: 8px;
```

### Bold

One saturated color covers the page, not just the button. One idea at poster size.

- **Type**: one heavy or condensed display face, set very large, with a plain face for everything else.
- **Surfaces**: flat fields that meet edge to edge. No offset shadows.
- **Structure**: a sequence of posters. Each screen says one thing.

```css
--bg: #f7a8c4; --surface: #ffffff; --surface-2: #f394b5; --line: #111111;
--text: #111111; --text-2: #3a2530;
--accent: #111111; --accent-text: #f7a8c4;
--font-display: "Anton", Impact, sans-serif; --font-sans: "Archivo", system-ui, sans-serif;
--radius-sm: 0; --radius-md: 0; --radius-lg: 0;
```

### Soft tactile

Things look pressable because they are. Depth marks what can be tapped, in one consistent style.

- **Type**: a rounded or soft sans for display, a plain one for reading.
- **Surfaces**: large radius on things you touch, none on the rest. One illustration style.
- **Structure**: objects on a surface (cards you hold, tiles you move), not a page of text.

```css
--bg: #eaf4fb; --surface: #ffffff; --surface-2: #d9ebf6; --line: #c3dceb;
--text: #10293a; --text-2: #45636f;
--accent: #c9234f; --accent-text: #ffffff;
--font-sans: "Rubik", system-ui, sans-serif;
--radius-sm: 10px; --radius-md: 16px; --radius-lg: 24px;
```
