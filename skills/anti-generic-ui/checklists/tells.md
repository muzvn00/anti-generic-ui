# Tells checklist

Signs that a UI was generated with defaults. Use it in a review or a restyle, and whenever something looks off and you can't say why. Items marked with a `rule` are flagged by `scripts/scan_tells.py` (source code) or, marked *audit*, by `scripts/audit_page.js` (rendered page). The rest need your eyes.

The list assumes a work tool. In a playful app, emoji, bounce and more color can be deliberate; see `references/app-types.md`.

## The second default
What a model makes when it is told to avoid purple. These look tasteful one at a time; together they are as recognizable as the first default.
- [ ] The page matches a house look from `references/directions.md` — `default-editorial`, `house-look` (*audit*)
- [ ] The starter palette shipped unchanged — `starter-tokens`
- [ ] A font chosen by habit — `default-font`
- [ ] Small tracked uppercase or mono labels above headings — `eyebrow-labels` (*audit*)
- [ ] One headline word in italics or another color — `accent-word` (*audit*)
- [ ] 01 / 02 / 03 on things that aren't steps — `numbered-sections` (*audit*)
- [ ] A colored stripe down one side of a card or callout — `side-stripe`
- [ ] Cards that rise or grow on hover — `hover-lift`
- [ ] A drawn browser or terminal window with three colored dots — `fake-window`
- [ ] Pill with a dot above the headline; a pulsing "live" dot — `endless-motion` (*audit*)
- [ ] Hairlines between everything; grain, faint grid lines or crosshair marks as texture
- [ ] A bento grid with one icon or statistic per tile
- [ ] A strip of three big statistics; "Trusted by" logos nobody supplied
- [ ] Every section fading up on scroll
- [ ] An arrow (→ or ↗) on every link and button
- [ ] Slogans: "Not just X. It's Y.", word triplets, poetry about craft

## Color and decoration
- [ ] Purple, violet or indigo gradients; gradient headers and banners — `gradient`
- [ ] Gradient text — `gradient-text`
- [ ] Default Tailwind indigo/violet/purple/fuchsia, or their hex values, as the accent — `default-purple`
- [ ] Glassmorphism, glows, neon on dark — `glass-glow`
- [ ] Pure black backgrounds in dark mode — `pure-black`
- [ ] More than one decorative accent color; too many distinct colors or hues — `color-sprawl`, `hue-sprawl`
- [ ] Colored icon circles next to titles and stats — `icon-circle`
- [ ] Accent-filled pill for the active nav item
- [ ] Saturated rainbow category chips; a colored pill in every status or priority cell

## Type
- [ ] A font with no decision; everything at the same weight
- [ ] Too many sizes, or no clear jump between them — `font-size-sprawl`, `many-sizes` (*audit*)
- [ ] A named font that never loads — `font-not-loaded` (*audit*)
- [ ] Numbers in columns with proportional figures
- [ ] Emoji in headings, nav labels, tags, buttons or greetings — `emoji-in-ui`
- [ ] Title Case Everywhere

## Layout
- [ ] Equal grid of identical cards; no primary element — `equal-cards` (*audit*)
- [ ] Cards inside cards; everything boxed — `nested-boxes` (*audit*)
- [ ] Everything centered; no grid alignment — `all-centered` (*audit*)
- [ ] Every section with the same skeleton; the same gap everywhere
- [ ] Random spacing values off the 4/8 scale — `off-scale-spacing`
- [ ] A schedule or calendar as a grid of chips instead of following time

## Surfaces
- [ ] Large shadows on static cards — `heavy-shadow`
- [ ] Oversized radius on everything; mixed radii — `big-radius`, `radius-sprawl`
- [ ] "NEW", "PRO", "BETA", "HOT" badges on nav items — `hype-badge`
- [ ] Pills, badges and chips on everything

## Content
- [ ] "Welcome back, Name 👋" — `greeting`
- [ ] Filler marketing copy and cheerleading ("Supercharge", "Seamless", "crushing it") — `filler-copy`
- [ ] Generic buttons ("Submit", "Click here", "Learn more") — `generic-cta`
- [ ] Promo and announcement banners on work screens
- [ ] Round fake numbers; the same +12.5% on every metric

## Controls and imagery
- [ ] Dropdowns for 2–5 options; a row of equally loud buttons
- [ ] Edit and delete icon columns on every table row
- [ ] Initials in rainbow circles; gradient coin or app placeholders instead of real logos
- [ ] Gradient area chart fills (the "purple flood")

## Mobile
- [ ] Text that ignores the system font size — `font-scaling-off`
- [ ] A web dashboard on a phone: hamburger menu, 2×2 stat cards, gradient header
- [ ] Main action in a top corner; touch targets under 44pt / 48dp
- [ ] Content under the notch or the gesture bar; keyboard covering the field
- [ ] A three-slide onboarding carousel before anything useful

## Craft
- [ ] Focus outline removed without a replacement — `focus-removed`
- [ ] Bouncing, pulsing or pinging elements — `attention-animation`
- [ ] Animations without `prefers-reduced-motion` handling — `no-reduced-motion`
- [ ] Missing hover, focus, empty, loading or error states
- [ ] Contrast failures — `low-contrast` (*audit*)
- [ ] Sideways scroll, cut-off text, tiny targets — `page-overflow`, `cut-text`, `small-target` (*audit*)
- [ ] Buttons or images without a name — `no-name`, `no-alt` (*audit*)
- [ ] Broken RTL or long-text handling
- [ ] Clean but anonymous: no signature detail
