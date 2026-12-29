# Foundations

Rules for color, type, layout, surfaces, icons and motion. They apply in every direction; the direction decides the values.

## Contents
- [Color](#color)
- [Typography](#typography)
- [Layout and spacing](#layout-and-spacing)
- [Surfaces, radius and elevation](#surfaces-radius-and-elevation)
- [Icons and imagery](#icons-and-imagery)
- [Motion](#motion)

## Color

**Why**: color is the strongest signal on a screen. If it is spent on decoration, nothing is left to point at what matters.

- **Tinted neutrals**, not pure gray: mix a little of the direction's own hue into the ramp. Cream is not the safe choice; it is the most common one (`directions.md`). Avoid pure `#000` for large areas.
- **60/30/10**: background / surfaces and text / accent. The accent covers a small area: the primary button, the active state, the selected item, one highlighted data series.
- **Ink is a valid accent** for dense tools: a near-black primary button, toggle and selected date leave all color free for status.
- **Don't default to indigo, violet or blue-purple.** Pick the accent from the product and name the object it comes from. Terracotta, burnt orange and lime are the usual second guesses; use them only with a source.
- **Color means status.** In schedules, boards and tables, color encodes a state (confirmed, in progress, missed, at risk). Items without a state stay neutral.
- **Categories: one hue each, one shared weight.** When categories need color (calendar labels, projects), give each its own hue at the same lightness and saturation, shown as a small dot or a light tint, never a saturated fill.
- **Finance**: one accent plus green and red, used only for change.
- **Third-party logos carry the color.** Real integration logos (Zoom, Shopify, HubSpot, Snowflake…) in their own colors are often all the color a sidebar needs; your chrome stays neutral.
- **The active nav item is a background step**, not an accent-filled pill.
- **Status colors are muted** (sage, amber, terracotta) except where something is really failing.
- **Dark mode is not inverted light mode.** Raise surfaces by making them *lighter*, not with shadows. Desaturate and slightly lighten the accent. Use a deep tinted neutral, not pure black. Invert the primary button (light fill, dark text). No neon glows.
- **Contrast**: body text ≥ 4.5:1, large text and UI parts ≥ 3:1. Secondary text is lighter, not tiny *and* light.

## Typography

**Why**: type carries most of the hierarchy. A screen with one family at real weight contrast and a strict scale looks designed even in grayscale.

- **Make a type decision.** At most 2 families plus an optional mono. A display face with character for headings and a readable face for UI, or one strong family with real weight contrast.
- **For dense tools, one family at quiet weights is a decision**: 400 and 500, 600 for rare emphasis, one size for grid cells. The character comes from structure, not the font.
- **Mono is for machine values in work tools**: times, durations, IDs, versions, shortcuts, and amounts people compare. Names, titles, descriptions and section labels stay in the UI font. On marketing and consumer screens use tabular figures in the main font; mono there is costume.
- **Load what you name.** A font in the CSS that never loads silently shows the fallback. Self-host it, use the framework's font loader, or choose a font the platform has. `scripts/audit_page.js` reports the ones that didn't load.
- **Choose from the lettering of the product's world**, then look for a font that has it. These are free; they are examples of the method, not a new default:
  - Signs and transport: Overpass, B612, Barlow, Schibsted Grotesk
  - Print, posters, packaging: Anton, Big Shoulders, Alfa Slab One, Bowlby One, Chivo
  - Books, newspapers, archives: Literata, Besley, Source Serif 4, Libre Franklin, Spectral
  - Labels, instruments, forms: IBM Plex Sans Condensed, Sometype Mono, Share Tech, Saira
  - School, play, home: Andika, Grandstander, Baloo 2, Figtree
  - Inter, Geist, Space Grotesk, Poppins, Fraunces, Instrument Serif and Playfair Display are what generated pages reach for first. Use one only when you can say why it beats the alternatives.
  - Arabic: IBM Plex Sans Arabic, Readex Pro, Alexandria, Noto Kufi Arabic (headings), Noto Sans Arabic (body)
- **A real scale** with visible jumps, e.g. 12 / 14 / 16 / 20 / 28 / 40 / 56. Few sizes, used consistently.
- **Hierarchy by weight and size, not color alone.** Labels small and muted; values big and strong.
- Headings: line-height 1.05–1.2, slightly negative letter-spacing at large sizes. Body: line-height 1.45–1.6, 55–75 characters per line.
- **Sentence case** for buttons, labels and headings. No small tracked uppercase label above headings. If a label helps people find something (a sidebar group, a table column), set it in sentence case in the UI font first.
- `font-variant-numeric: tabular-nums` for numbers that update or align.

## Layout and spacing

**Why**: alignment and spacing are what people read as "quality" before they read any word.

- **Use a grid** and align everything to it. Left-align text; center only short, isolated content.
- **The domain's axis drives the layout.** Schedules: time is the x-axis, people are rows. Calendars: one item is one bar spanning its days, not a chip repeated on each day. Pipelines: steps left to right. Don't force everything into cards.
- **Break symmetry on purpose**: one wide block next to stacked small ones, instead of equal tiles.
- **Group by proximity**, not by boxing. Space *between* groups clearly larger than space *within* groups.
- **Spacing scale** on a 4/8 base (4, 8, 12, 16, 24, 32, 48, 64, 96). Measure what you built: if rows are 26, 36 and 40px apart, normalize them.
- **Hairlines, not drop shadows**, between rows and panels. A hairline between every element is the same noise as a box around it: try space first.
- **Numbers line up**: tabular figures, right-aligned in their column, consistent units.
- **One primary action per view.** Others are secondary (outline or ghost) or tertiary (text link).
- **Density matches use**: work tools 32–36px rows and 13–14px text; marketing pages breathe.
- **No cards inside cards.** If a section is a container, its items aren't.
- **Details without leaving**: a side panel or peek on row click beats navigating away.

## Surfaces, radius and elevation

**Why**: when everything floats, nothing does. Depth should tell people what they can move or dismiss.

- Separate with **space**, then a **background step**, then a **1px border**. Shadows last.
- **Elevation levels**: 0 page; 1 surface (border or background step); 2 floating (menu, popover; soft shadow); 3 modal (stronger shadow + overlay). Nothing else.
- **Radius scale** from the direction: sharp (0–4), soft (6–12), round (16–24). One family. **Nested radius**: inner = outer − padding.
- Pills only for tags and status, not every button. No chips on everything.

## Icons and imagery

**Why**: icons speed up scanning only when they are rare and consistent; emoji and icon circles add noise without information.

- One icon set, one stroke width, one size per context (16 inline, 20 in nav). **Keyline (outline) icons**, not emoji.
- Icons where they speed up scanning (navigation, actions, status), not beside every heading.
- No icon in a colored circle by default.
- **Faces over initials in rainbow circles.** Real photos or one consistent illustrated avatar set; overlap 2–3 for participants.
- **Real logos and glyphs** for third-party things (apps, payment methods, carriers, coins), not gradient placeholders.
- **Thumbnails** when the item is a physical product or a file (a shoe, a floor plan).
- Real product screenshots and specific illustrations over abstract blobs, 3D shapes and stock gradients.

## Motion

**Why**: motion should explain what changed. Decorative motion competes with content and tires people who use the tool all day.

- Purposeful only: feedback, continuity, spatial meaning. 120–250ms, ease-out to enter, ease-in to leave.
- Good uses: a step completing, a log line appearing, a value changing, a panel opening from the row that was clicked.
- No bounce, no stagger on everything, no animated gradients, no pulsing glows.
- Respect `prefers-reduced-motion`.
