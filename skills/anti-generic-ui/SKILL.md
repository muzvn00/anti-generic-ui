---
name: anti-generic-ui
description: Design and restyle user interfaces so they look intentional instead of AI-generated. Use this skill whenever you build, restyle, polish, review or critique any UI (dashboards, admin panels, sidebars, tables, settings screens, landing pages, components, HTML/CSS, React, Vue, Svelte, Tailwind, shadcn/ui), even if the user only says "make it look better", "less generic", "less AI", "more premium", "clean this up", or asks for a screen without mentioning design. Also use it when a UI shows indigo gradients, emoji labels, "Welcome back 👋", shadows on every card or an equal grid of identical cards.
---

# Anti-generic UI

AI-generated UI looks the same because it ships the defaults: indigo/violet gradients, `rounded-2xl` + `shadow-lg` on everything, an icon in a colored circle next to every title, equal grids of identical cards, emoji in labels, "Welcome back 👋", and hero → 3 feature cards → testimonials → CTA. When every element is decorated equally, nothing is important and nothing looks designed.

Good UI comes from **decisions**: a direction, a small token system, a clear hierarchy, real content and finished details. Most fixes are subtraction. What remains after subtraction is what makes a screen look designed: one or two details that only this product would have.

## The 5 core rules

These hold in every direction and every product. Everything in `references/` elaborates them.

1. **One fixed color.** Neutral surfaces plus one accent. Status colors (green, amber, red) carry meaning, never decoration. No gradient headers, gradient text or rainbow chips.
2. **The content is the hero.** If an icon, badge or banner doesn't help someone find, understand or act on something, delete it.
3. **One primary, the rest secondary.** Size, weight and position show importance. Never an equal grid of same-size cards by default; never a row of equally loud buttons.
4. **Shadow only for what floats.** Menus, popovers, modals, toasts, dragged items. Everything else separates with space, a background step or a hairline. One radius scale.
5. **Numbers with meaning.** Every metric has a period and a comparison. Tabular figures, aligned columns, machine values (time, money, IDs) in mono.

## Workflow

Follow the steps in order. Each step names the reference file to read for it; read only what the current task needs.

### 1. Brief
In your reasoning, write down in a few lines:
- **Who** uses the screen and in what situation (glancing on a phone, working in it all day).
- **The one thing** they must see or do first.
- **Content inventory**: the real data, labels and actions, in the user's domain words. If data is missing, invent realistic data (`references/content.md`).
- **Density**: calm marketing page or dense work tool.
- **The domain's shape**: its natural axis or object (time, a goal, a flow of steps, files, people). The layout should follow it.

### 2. Direction
Pick one concrete direction and state it in one line. "Modern, clean, minimal" is not a direction; it's the generic default. Read `references/directions.md` for the catalog and the token values for each direction. Vary the direction between projects.

### 3. Tokens
Define colors, type scale, spacing, radius, elevation and motion as CSS variables (or a theme object) **before** writing components. Start from `assets/tokens.css` and fill in the direction's values. Components use only tokens; this alone removes most randomness. For Tailwind or shadcn/ui, read `references/frameworks.md` to wire the tokens into the theme.

### 4. Layout and hierarchy
Block out the screen with real content before styling. Decide what is primary, secondary and tertiary. Read `references/foundations.md` (layout, type, color, surfaces, icons, motion) and the pattern file for the screen type:

| Building… | Read |
|---|---|
| Sidebar or app navigation | `references/patterns/sidebar.md` |
| Dashboard, table, chart, metrics | `references/patterns/dashboard.md` |
| Search, filters, toolbars, segmented controls, buttons | `references/patterns/controls.md` |
| Deploys, uploads, imports, pipelines, anything live or multi-step | `references/patterns/process-states.md` |
| Landing or marketing page | `references/patterns/landing-page.md` |

### 5. Build
Write the UI using the tokens and the rules from the files above. Include hover, focus-visible, active, disabled, empty, loading and error states as you go, not afterwards (`references/accessibility-and-rtl.md`).

### 6. Fix pass
Go through the eight steps in `references/fix-pass.md` **in order, one concern at a time**: declutter, copy, font, imagery, colour, controls, layout, signature details. Fixing everything at once turns into restyling instead of removing. When the task is restyling an existing screen, this pass is the main loop.

For step 8, read `references/signature-details.md`: add one or two details only this product would have. A screen that is clean but anonymous still fails.

Then run the scanner on the files you wrote:

```bash
python scripts/scan_tells.py <path-to-ui-files>
```

It flags mechanical tells (gradients, default purples, emoji in UI text, filler copy, removed focus rings, heavy shadows, off-scale spacing, token sprawl) with a line number and a fix. Fix or consciously keep each finding. It can't judge hierarchy or taste, so also go through `references/tells.md` by eye.

### 7. Critique
Render the screen and take a screenshot if you can. Then check:
- **Before/after**: when restyling, compare old and new side by side. Each change should be nameable in a few words; if you can't name it, it's noise.
- **Squint**: blur your eyes. The first thing you see must be "the one thing" from the brief. If it isn't, fix hierarchy, not decoration.
- **Grayscale**: hierarchy still works without color.
- **Swap**: if the logo could be swapped onto any other SaaS and nobody would notice, add signature details or push the direction further.
- **Real content**: long names, empty values, 0 and 1,000,000, errors, RTL if relevant.

### 8. Report
End your reply with 2–4 short lines in this shape:

```
Direction: <name> (<one line on why it fits the product>)
Removed: <the main things the fix pass cut>
Signature details: <the 1–2 product-specific details>
Scanner: <n> findings left, <why they're kept> (or "clean")
```

## When the request is small

For a single component or a quick tweak, don't run the whole workflow. Apply the core rules, match the project's existing tokens if there are any, and run the scanner on the changed file. Never introduce a new color, font or radius that the project's tokens don't have without saying so.

## Reference map

| File | Contents |
|---|---|
| `references/directions.md` | 8 directions with feel, palette, type, surfaces and token values |
| `references/foundations.md` | Color, typography, layout and spacing, surfaces, icons and imagery, motion |
| `references/content.md` | Copy rules, realistic data, empty states, greetings |
| `references/fix-pass.md` | The 8-step fix pass with before → after examples |
| `references/signature-details.md` | Product-specific details by product type, and the patterns behind them |
| `references/patterns/*.md` | Sidebar, dashboard, controls, process states, landing page |
| `references/accessibility-and-rtl.md` | States, contrast, keyboard, reduced motion, RTL and Arabic |
| `references/frameworks.md` | Tailwind v3/v4, shadcn/ui and CSS-variable setup |
| `references/tells.md` | The full tells checklist, with the scanner rule for each |
| `assets/tokens.css` | Starter token file to copy into the project |
| `scripts/scan_tells.py` | Static scanner for mechanical tells (Python 3.8+, no dependencies) |
