# Tells checklist

Signs that a UI was generated with defaults. Go through this list during the fix pass. Items marked with a `rule` are also flagged by `scripts/scan_tells.py`; the rest need your eyes.

The list assumes a work tool. In a playful app, emoji, bounce and more color can be deliberate; see `app-types.md`.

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
- [ ] Too many sizes, or no clear jump between them — `font-size-sprawl`
- [ ] Times, money and IDs in the body font with proportional figures
- [ ] Emoji in headings, nav labels, tags, buttons or greetings — `emoji-in-ui`
- [ ] Title Case Everywhere

## Layout
- [ ] Equal grid of identical cards; no primary element
- [ ] Cards inside cards; everything boxed
- [ ] Everything centered; no grid alignment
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
- [ ] Contrast failures; broken RTL or long-text handling
- [ ] Clean but anonymous: no signature detail
