---
name: anti-generic-ui
description: Use when building or restyling any UI (dashboards, landing pages, app screens, sidebars, components) to avoid the generic AI look and produce intentional, crafted design with clear hierarchy, a real visual direction and polished details.
---

# Anti-generic UI

AI-generated UI looks the same because it ships the defaults: indigo/violet gradients, Inter, `rounded-2xl` + `shadow-lg` on everything, an icon in a colored circle next to every title, equal grids of identical cards, "Welcome back 👋", and hero → 3 feature cards → testimonials → CTA. Every element is decorated equally, so nothing is important and nothing feels designed.

Good UI comes from **decisions**: a clear direction, a small token system, strong hierarchy, real content, and finished details. Most fixes are subtraction. What's left after subtraction is what makes it look designed: a few details that only this product would have.

---

## Workflow (always in this order)

### 1. Brief (before any code)
Write these down, briefly, in your reasoning:
- **Who** uses this screen and in what situation (glancing on mobile? working 8h/day?).
- **The one thing** they must see or do first.
- **Content inventory**: the real data, labels and actions. Use the user's domain words. If data is missing, invent *realistic* data (see Content).
- **Density**: is this a calm marketing page, or a dense work tool? This changes everything.
- **The domain's own shape**: what is the natural axis or object here? Time (schedule, calendar), a goal (sales target, budget), a flow (pipeline, deploy steps), a set of files, people. The layout should follow it.

### 2. Direction (pick one, commit to it)
Never "modern, clean, minimal": that is the generic default. Choose a concrete direction from the catalog below (or a specific real-world reference that fits the product) and state it in one line. Vary it between projects; don't always pick the same one.

### 3. Tokens (define a tiny system before components)
Write CSS variables or a theme object first: colors, type scale, spacing, radius, elevation, motion. Components only use tokens. This alone kills most randomness.

### 4. Layout and hierarchy
Block out the page in grayscale with real content before styling. Decide what is primary, secondary and tertiary.

### 5. Build
Apply the rules below.

### 6. Fix pass (in this order, one concern at a time)
Fixing everything at once leads to restyling instead of removing. Go through these steps in order; each has a one-line goal. When restyling an existing screen, this is the main loop.

| # | Step | Goal |
|---|---|---|
| 1 | **Declutter** | Cut what nobody reads: promo banners, "NEW"/"PRO" pills, welcome hero, tip boxes, duplicate stats. |
| 2 | **Copy** | Facts, not cheerleading. Exact figures, IDs and names instead of emoji and hype. |
| 3 | **Font** | One family, quiet weights (400/500, 600 for rare emphasis); mono for machine values (time, money, IDs). |
| 4 | **Imagery** | Keyline icons, faces and real logos, not emoji, gradient coins or icon circles. |
| 5 | **Colour** | One accent; color means status. Categories get one hue each at one shared weight. |
| 6 | **Controls** | Counts, ⌘K, segmented controls instead of dropdowns, grouped with one primary. |
| 7 | **Layout** | Hairlines, not drop shadows. Numbers line up. The domain's axis (often time) drives the grid. |
| 8 | **Signature details** | Add 1–2 details only this product would have (see Signature details). |

Then run the **Tells checklist** and delete or downgrade what's left. Prefer removing over restyling. When unsure, remove it and see if anything is lost.

### 7. Critique (render it if you can; screenshot it)
- **Before/after**: when restyling, put the old and new screens side by side (or a split view). Every change should be visible and nameable in a few words; if you can't name it, it's noise.
- **Squint test**: blur your eyes. The first thing you see must be "the one thing" from the brief. If it isn't, fix hierarchy, not decoration.
- **Grayscale test**: hierarchy must still work without color.
- **Swap test**: if you could swap the logo onto any other SaaS and nobody would notice, it's still generic. Add signature details or push the direction further.
- **Real-content test**: long names, empty values, 0 and 1,000,000, error states: does it still hold?

### 8. Report
In the reply, say in 2-3 lines: the direction chosen, what you removed, and the signature details you added.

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
- **Ink is a valid accent.** A near-black primary button, toggle and selected date on warm or cool neutrals often looks more designed than any brand color. Keep one muted semantic set (sage green, amber, terracotta) for status.
- **Don't default to indigo/violet/blue-purple.** Pick the accent from the direction and product (ink blue, signal orange, forest green, oxblood, mustard, electric lime…).
- **Color means status.** In schedules, boards and tables, color encodes state (confirmed, in progress, missed, at risk), not decoration. Everything without a state stays neutral.
- **Categories: one hue each, one shared weight.** If categories need color (calendar labels, projects), give each its own hue but the same lightness and saturation, as a small dot or a tint, never full saturated fills.
- **Finance**: one accent plus green and red, used only for change (deltas, up/down), never for decoration.
- **Third-party logos carry the color.** Integration logos (Zoom, Shopify, HubSpot, Snowflake…) in their real colors are often the only color a sidebar needs; your own chrome stays neutral.
- **Active nav is a background step**, not an accent-filled pill.
- **Dark mode is not inverted light mode.** Elevate surfaces by making them *lighter*, not with shadows. Desaturate and slightly lighten the accent. Avoid pure black backgrounds; use a deep tinted neutral. Invert the primary button (light fill, dark text). No neon glows.
- **Partial dark** is a direction too: a dark icon rail or a dark header band over a light panel.
- **Contrast**: body text ≥ 4.5:1, large text and UI parts ≥ 3:1. Secondary text is lighter, not tiny *and* light.
- **Charts**: one hue plus gray. Highlight the series that matters in the accent; comparisons and history in neutral. No gradient area fills by default.

## Typography

- **Make a type decision.** Max 2 families (+ optional mono). A display face with character for headings and a highly readable face for UI/body, or one strong family used with real weight contrast.
- **For dense tools, one family with quiet weights is a decision.** Inter or a similar neo-grotesk at 400/500, one size for grid cells, plus a mono for data. The character comes from structure and detail, not the font.
- **Mono for machine values, sans for human words.** Times (09:30), durations (15.0s), money ($84.00 / $200), IDs (ENG-214, RD-42), versions (v12), timezones (UTC +02:00), shortcuts (⌘K) and section overlines in mono. Names, titles and descriptions in sans.
- Example pairings (rotate; match the direction, don't reuse the same one every time):
  - Editorial: Fraunces / Instrument Serif + Inter Tight or Source Sans 3
  - Technical: IBM Plex Sans + IBM Plex Mono / JetBrains Mono
  - Warm product: Bricolage Grotesque or Manrope + Geist or DM Sans
  - Serif wordmark + sans UI: a serif for the product name only, on an otherwise sans interface
  - Arabic: IBM Plex Sans Arabic, Readex Pro, Alexandria, Noto Kufi Arabic (headings), Noto Sans Arabic (body)
- **A real scale** with visible jumps, e.g. 12 / 14 / 16 / 20 / 28 / 40 / 56. Few sizes, used consistently.
- **Hierarchy via weight and size, not color alone.** Labels small and muted; values big and strong.
- Headings: line-height 1.05–1.2, slightly negative letter-spacing at large sizes. Body: line-height 1.45–1.6, line length 55–75 characters.
- **Sentence case** for buttons, labels and headings. All-caps only for tiny overlines, with added letter-spacing.
- `font-variant-numeric: tabular-nums` for any numbers that update or align.

## Layout and hierarchy

- Use a **grid** (e.g. 12 columns or a clear column system) and align everything to it. Left-align text by default; center only short, isolated content.
- **The domain's axis drives the layout.** Schedules: time is the x-axis, people are rows. Calendars: one issue is one bar spanning its days, not a chip repeated on each day. Pipelines: steps left to right. Don't force everything into cards.
- **Break symmetry on purpose**: mix sizes (one 2-column-wide block next to stacked small ones) instead of equal tiles.
- **Group by proximity**, not by boxing everything. Spacing *between* groups must be clearly larger than spacing *within* groups.
- **Spacing scale** on a 4/8 base (4, 8, 12, 16, 24, 32, 48, 64, 96). Never random values. Measure: if nav rows are 26, 36 and 40px apart, normalize them.
- **Hairlines, not drop shadows**, to separate rows, sections and panels.
- **Numbers line up**: tabular figures, right-aligned in one column, units consistent.
- **One primary action per view.** Other actions are secondary (outline/ghost) or tertiary (text link).
- **Density matches use**: work tools can be compact (32–36px rows, 13–14px text); marketing pages breathe.
- Avoid **cards inside cards**. If a section needs a container, the items inside don't.
- **Details without leaving**: prefer a side panel or peek (click a row, see its details on the right) over navigating to a new page.

## Surfaces, radius and elevation

- Three ways to separate: **space**, **background step**, **1px border**. Use shadows last.
- **Elevation levels**: 0 (page), 1 (surface, border or bg step), 2 (floating: menu/popover, soft shadow), 3 (modal, stronger shadow + overlay). Nothing else.
- **Radius scale** tied to the direction: sharp (0–4), soft (6–10), round (12–20). Pick one family. **Nested radius**: inner radius = outer radius − padding.
- Pills only for tags/status, not every button. No badges and chips on everything.

## Icons and imagery

- One icon set, one stroke width, one size per context (16 inline, 20 in nav). **Keyline (outline) icons**, not emoji.
- Icons go where they speed up scanning (navigation, actions, status), not next to every heading.
- No icon-in-colored-circle by default.
- **Faces over initials-in-rainbow-circles.** Real photos or one consistent illustrated avatar set; overlap 2–3 in a stack for participants.
- **Real logos and glyphs** for third-party things (apps, payment, carriers, coins), not generic gradient circles.
- **Product thumbnails** when the item is a physical product or a file (a shoe, a floor plan, a drawing).
- Prefer real product screenshots, real data and specific illustrations over generic abstract blobs, 3D shapes and stock gradients.

## Content and copy

- **Real, specific words** from the user's domain. Ban filler: "Unlock your potential", "Seamless", "Supercharge", "Elevate", "All-in-one", "Next-gen".
- **Facts, not cheerleading.** "Nothing needs cover. Desmond's 3 visits went to Marisol, Emil and Bronagh at 8:52 AM", not "Amazing! Your team is crushing it! 💪".
- **Exact figures and IDs**: "ENG-214", "2 left", "12 of 18 packed", "$186k of $250k", not emoji or vague words.
- **Realistic data**: non-round numbers ($48,317 not $50,000), varied deltas (+3.1%, −0.8%, +12.4%), realistic names in the target language, real dates.
- **Meta lines with middots**: "30 min · Meet", "A1.02 · Revision 06", "#084 · Running".
- **Buttons are verbs + object**: "Export CSV", "Invite member", "Retry scan", not "Submit" or "Click here".
- Replace greetings with **useful context**: period, status, what changed, what needs attention. If a greeting stays, its subline must carry the fact ("Monday, 27 April · 2 workflows need attention").
- Write empty states that tell people what to do next.

## Controls

- **Counts on navigation** (muted, right-aligned, tabular). Only counts that need action get a badge (unread, due, low stock), and only one badge style per meaning.
- **Search with a shortcut hint** (`⌘K` in a small kbd) instead of a giant search bar.
- **Segmented controls, not dropdowns**, for 2–5 options (Day / Week, 1D / 7D / 1M / 1Y, Staging / Production, My deals / Team / Forecast).
- **Group controls**: navigation (‹ Today ›), view (Day/Week), filters, then one primary action at the end. Not a row of equally loud buttons.
- **The primary action follows the state**: "Cancel" while a deploy runs becomes "Retry scan" when it fails.

## Signature details (what passes the swap test)

After decluttering, a screen can look clean but anonymous. Add 1–2 details that only make sense for this product. They are usually small, functional and data-driven, not decorative.

| Product | Signature details |
|---|---|
| Team dashboard | A goal line on the chart and the deltas next to each person; who's online and what's live |
| Calendar / issue tracker | One issue = one bar spanning its days; weekends hatched and quiet; past days step back; a category panel you drag from |
| Schedule / dispatch | A "now" line across the board; peek at a visit without leaving |
| Finance / portfolio | A hairline chart you can scrub to any point with a readout |
| Sales | Target progress as tick marks ($186k of $250k, 74.4%) |
| Automation | App-chain icons per workflow (Typeform › Claude › HubSpot) and a 24h run histogram with the one retry highlighted |
| Analytics | Activity heatmap by hour; sparklines in status color next to each saved report |
| Hiring | Pipeline as one segmented bar with stage counts |
| Audio | Voice previews with play buttons; a waveform with the played part in the accent |
| Logistics | Low-stock items with thumbnails and "2 left"; the next carrier pickup and "12 of 18 packed" |
| Deploy / CI | A stepper with per-step durations; logs streaming under the current step |

Patterns behind these: a **reference line** (goal, now, average), a **scrubbable readout**, a **mini chart in a single hue** (ticks, histogram, heatmap, sparkline), a **"next up" card** pinned at the bottom, a **peek panel**, and the domain's **own unit** (visits, runs, credits, revisions).

## Sidebars

A sidebar is the fastest place to look generic or crafted. Structure:

1. **Brand row**: logo mark + wordmark, then one utility (new, collapse, workspace switcher ⌃⌄). Not three icons.
2. **One top control**: search with ⌘K, or a primary action with its shortcut (`+ Create audio ⌘N`), or a segmented scope (Hiring / People / Reports). Pick one.
3. **Nav**: keyline icon, label, muted count. Active = background step. A badge only when something needs action.
4. **Sections** with a small mono overline (LINKED FILES, LOW STOCK, RECENT RUNS) and at most one trailing action (+, ⋯, filter, chevron).
5. **One domain module** in the middle: mini calendar with event dots, file tree with hairline connectors, model toggles, pipeline bar, voice list. This is the signature detail of the sidebar.
6. **Bottom-anchored**: one "now" card (next pickup, file in review, monthly spend, current audio) above the identity row (avatar, name, role, switcher or settings).

Use space, not dividers, between most groups; one hairline before a major section is enough.

## Dashboards and data

- One **hero metric** with its breakdown; secondary metrics compact and grouped.
- Every number: label, value, period, comparison. Units next to values.
- Tables: right-align numbers, left-align text, tabular figures, light or no vertical lines, row hover, sticky header for long tables. No per-row edit/delete icon columns; use row hover actions or a ⋯ menu.
- Status and priority in tables: a small dot or icon + text, not a saturated pill in every cell.
- Charts: minimal axes, light gridlines, label directly instead of legends when possible, highlight the latest value or the anomaly. A hairline, not a purple flood. Avoid donut/pie for more than 3 parts and never 3D.
- Status colors only on the values that need attention, not on every delta.

## Live and process states

- **Steppers**: done steps show a check and their duration in mono; the current step shows a spinner ring and a live timer; future steps are empty and quiet. Show "Step 3/5".
- **Streaming logs**: new lines fade in under the current step; the line in progress has a spinner; finished lines get a done icon. Don't show the whole log at once.
- **Failure**: the failed step and its line turn red with the reason ("2 high-severity issues"), the status pill says "Failed", the primary action becomes the fix ("Retry scan"). Nothing else turns red.
- **Live**: a small dot + "Live", "Synced just now", "2m ago". No pulsing glow.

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
- Good uses: a step completing, a log line appearing, a value changing, a panel opening from the row that was clicked.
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
| Quiet ink tool | Precise, calm, premium | Warm or cool off-white + near-black ink, muted sage/amber for status | One neo-grotesk at quiet weights + mono overlines and data | Hairlines, bg-step active states, soft radius, logos and faces as the only color |
| Bold / brutalist | Loud, memorable | High contrast, one saturated color | Heavy display, oversized type | Thick borders, hard shadows, 0 radius |
| Soft tactile | Playful, consumer | Pastel neutral + one saturated accent | Rounded sans | Larger radius, subtle depth, playful motion |

---

## Tells checklist (removal pass)

Color and decoration
- [ ] Purple/blue/indigo gradients, gradient text, glassmorphism, glowing blobs
- [ ] Neon-on-dark with glows; pure black backgrounds
- [ ] More than one decorative accent color
- [ ] Colored icon circles next to titles/stats
- [ ] Accent-filled pill for the active nav item
- [ ] Saturated rainbow category chips; a colored pill in every status/priority cell

Type
- [ ] Inter/system font with no decision; everything the same weight
- [ ] Too many sizes, or no clear jump between them
- [ ] Times, money and IDs in the body font with proportional figures
- [ ] Emoji in headings, nav labels, tags or greetings; Title Case Everywhere

Layout
- [ ] Equal grid of identical cards; no primary element
- [ ] Cards inside cards; everything boxed
- [ ] Everything centered; no grid alignment; random spacing (26 / 36 / 40px rows)
- [ ] A schedule or calendar as a grid of chips instead of following time

Surfaces
- [ ] Shadows on static cards; mixed radii; pills, badges and chips on everything
- [ ] "NEW", "PRO", "AI ✨" badges on nav items

Content
- [ ] "Welcome back, Name 👋"; filler marketing copy; cheerleading ("crushing it!", "Let's go 🚀")
- [ ] Promo and announcement banners nobody reads ("Earn 12% APY", "Our AI is here!")
- [ ] Round fake numbers; the same +12.5% on every metric
- [ ] Generic button labels ("Submit", "Learn more" ×5)

Controls and imagery
- [ ] Dropdowns for 2–5 options; a row of equally loud buttons
- [ ] Edit/delete icon columns on every table row
- [ ] Initials in rainbow circles; gradient coin/app placeholders instead of real logos
- [ ] Gradient area chart fill (the "purple flood")

Craft
- [ ] Missing hover/focus/empty/loading/error states
- [ ] Animations on everything; no reduced-motion support
- [ ] Contrast failures; broken RTL or long-text handling
- [ ] Clean but anonymous: no signature detail

## Final check before delivering

- [ ] Direction stated and visible in color, type and surfaces
- [ ] Tokens defined; no random values in components
- [ ] One clear primary element and one primary action per view
- [ ] Only one decorative accent; status colors only for meaning
- [ ] Shadows only on floating layers; consistent radius
- [ ] Every number has period/comparison; tabular figures; machine values in mono
- [ ] Real, specific copy; realistic data
- [ ] 1–2 signature details that only this product would have
- [ ] All interactive states, empty/loading/error states present
- [ ] Passes before/after, squint, grayscale, swap and real-content tests
