---
name: anti-generic-ui
description: Design and restyle user interfaces so they look intentional instead of AI-generated. Use this skill whenever you build, restyle, polish, review or critique any UI (dashboards, admin panels, sidebars, tables, settings screens, landing pages, mobile app screens, components, HTML/CSS, React, Vue, Svelte, Tailwind, shadcn/ui, React Native, Expo), even if the user only says "make it look better", "less generic", "less AI", "more premium", "clean this up", or asks for a screen without mentioning design. Also use it when a UI shows a default AI look: indigo gradients, emoji labels, "Welcome back 👋", equal grids of identical cards, or the newer one, a cream page with a serif headline, terracotta accent and small tracked labels.
---

# Anti-generic UI

AI-generated UI looks the same because it ships the defaults: indigo/violet gradients, `rounded-2xl` + `shadow-lg` on everything, an icon in a colored circle next to every title, equal grids of identical cards, emoji in labels, "Welcome back 👋", and hero → 3 feature cards → testimonials → CTA. When every element is decorated equally, nothing is important and nothing looks designed.

Avoiding that look is not enough. Told "not purple", models move to a second default: a cream page, a serif headline with one italic word, a terracotta accent, small tracked labels and hairlines, or near-black with acid green. It looks tasteful and is just as interchangeable. **The goal is a screen that could only belong to this product**, not a nicer template.

Good UI comes from **decisions**: a direction, a small token system, a clear hierarchy, real content and finished details. Most fixes are subtraction. What remains after subtraction is what makes a screen look designed: one or two details that only this product would have.

## The 6 core rules

These are strict for work tools and most other screens. The app type (step 1) decides which ones relax: a game needs more color and more celebration than a CRM. Everything in `references/` elaborates them.

1. **Derived, not picked.** Color, type and structure each come from something concrete in the product's world, and you can name it. "Clean and warm" is not a source.
2. **One fixed color.** Neutral surfaces plus one accent. Status colors (green, amber, red) carry meaning, never decoration. No gradient headers, gradient text or rainbow chips.
3. **The content is the hero.** If an icon, badge or banner doesn't help someone find, understand or act on something, delete it.
4. **One primary, the rest secondary.** Size, weight and position show importance. Never an equal grid of same-size cards by default; never a row of equally loud buttons.
5. **Shadow only for what floats.** Menus, popovers, modals, toasts, dragged items. Everything else separates with space, a background step or a hairline. One radius scale.
6. **Numbers with meaning.** Every metric has a period and a comparison. Tabular figures and aligned columns; in work tools, machine values (times, IDs) in mono.

## Workflow

Follow the steps in order. Each step names the reference file to read for it; read only what the current task needs. Paths are relative to this skill's folder, not to the user's project.

### 1. Brief
In your reasoning, write down in a few lines:
- **App type**: work tool, consumer, marketing and content, store, or playful. For anything except a work tool, read `references/app-types.md` before going on: it says which rules stay strict and which relax.
- **Platform**: web, or a mobile app. For mobile, `references/patterns/mobile.md` applies on top of everything else.
- **Who** uses the screen and in what situation (glancing on a phone, working in it all day).
- **The one thing** they must see or do first.
- **Content inventory**: the real data, labels and actions, in the user's domain words. In an app mockup, fill gaps with realistic data; on a public page, never invent claims (`references/content.md`).
- **Density**: calm marketing page or dense work tool.
- **The domain's shape**: its natural axis or object (time, a goal, a flow of steps, files, people). The layout should follow it.

### 2. Direction
Read `references/directions.md` and derive the direction; don't pick one from the catalog and stop there. In your reasoning:

1. List 8–10 concrete things from the product's world.
2. Write three candidates, one line each, that differ in **structure**, not only in color. Name the source of the color, the type and the structure.
3. Drop the one you would give any product in this category, and any that matches a house look in that file.
4. State the winner in one line: "Ward board: people down the side, the day across, tape-colored strips for visits." "Modern, clean, minimal" is not a direction.

An existing brand or design system wins over this step, and so does a look the user asked for.

### 3. Tokens
Define colors, type scale, spacing, radius, elevation and motion as CSS variables (or a theme object) **before** writing components. Start from `assets/tokens.css` (`assets/tokens.native.ts` for React Native) and replace its values: they are a gray placeholder, not a design. Load every font you name. Components use only tokens; this alone removes most randomness. For Tailwind, shadcn/ui or React Native, read `references/frameworks.md` to wire the tokens into the theme.

### 4. Layout and hierarchy
Read `references/composition.md` and block out the screen with real content and no boxes before styling. Decide what is primary, secondary and tertiary, and describe the layout in one sentence: if it fits any product, change it now. Then read `references/foundations.md` (layout, type, color, surfaces, icons, motion) and the pattern file for the screen type:

| Building… | Read |
|---|---|
| Sidebar or app navigation | `references/patterns/sidebar.md` |
| Dashboard, table, chart, metrics | `references/patterns/dashboard.md` |
| Search, filters, toolbars, segmented controls, buttons | `references/patterns/controls.md` |
| Deploys, uploads, imports, pipelines, anything live or multi-step | `references/patterns/process-states.md` |
| Landing or marketing page | `references/patterns/landing-page.md` |
| Mobile app screen (React Native, Expo, iOS, Android) | `references/patterns/mobile.md` |

### 5. Build
Write the UI using the tokens and the rules from the files above. Include hover, focus-visible, active, disabled, empty, loading and error states as you go, not afterwards (`references/accessibility-and-rtl.md`).

### 6. Fix pass
Go through the eight steps in `references/fix-pass.md` **in order, one concern at a time**: declutter, copy, font, imagery, colour, controls, layout, signature details. Fixing everything at once turns into restyling instead of removing. When the task is restyling an existing screen, this pass is the main loop.

For step 8, read `references/signature-details.md`: add one or two details only this product would have. A screen that is clean but anonymous still fails.

Then run the scanner on the files you wrote:

```bash
python <this-skill>/scripts/scan_tells.py <path-to-ui-files>
```

It flags mechanical tells (gradients, default purples, the cream-and-serif look, default fonts, emoji in UI text, filler copy, removed focus rings, heavy shadows, off-scale spacing, token sprawl) with a line number and a fix. Try `python3` if `python` is missing; without Python, skip it, say so, and rely on step 7. It reads web files and React Native styles, not Swift, Kotlin or Dart. If the app type relaxes a rule, pass `--ignore` as shown in `references/app-types.md`. Fix or consciously keep each finding. It can't judge hierarchy or taste, so also go through `references/tells.md` by eye.

### 7. Look at it, then fix it
Source code can't show whether a page looks designed. Render it with whatever the session has (a browser tool, Playwright, an emulator) at desktop and phone width, take a screenshot of each, and look at them.

On a web page, also run the whole of `scripts/audit_page.js` as JavaScript in the page, at both widths. It measures what was really drawn: contrast, fonts that didn't load, sideways scroll, small targets, equal card rows, boxes in boxes, tracked labels, and whether the page matches a house look. Its `loudest` list shows what people read first.

Then judge what no script can:
- **Squint**: the first thing you see must be "the one thing" from the brief. If it isn't, fix hierarchy, not decoration.
- **Swap**: put a competitor's name on the screen. If it still works, the direction isn't in the structure yet; go back to step 2 or 4.
- **Remove one**: take away the decoration you like most. If nothing is lost, leave it out.
- **Grayscale**: hierarchy still works without color.
- **Covered**: no sticky bar, sheet or button sits on top of a price, a control or a last row.
- **Before/after**: when restyling, each change can be named in a few words.
- **Real content**: long names, empty values, 0 and 1,000,000, errors, RTL if relevant.

Write down the three weakest things you see, fix them, and render again. Do at least one such round; the first render is a draft. A clean scanner and audit mean no known mistakes, not a good design.

If you can't render, say so in the report instead of claiming how it looks.

### 8. Report
End your reply with a few short lines in this shape:

```
Direction: <name> for a <app type>, from <the source in the product's world>
Removed: <the main things the fix pass cut>
Signature details: <the 1–2 product-specific details>
Checked: <rendered at which widths, or not rendered>; scanner and audit <n> findings left, <why they're kept>
Placeholders: <claims, photos or data the user must supply> (leave out if none)
```

## When the request is small

For a single component or a quick tweak, don't run the whole workflow. Apply the core rules, match the project's existing tokens if there are any, and run the scanner on the changed file. The product already has a direction; follow it. Never introduce a new color, font or radius that the project's tokens don't have without saying so.

## Reference map

| File | Contents |
|---|---|
| `references/app-types.md` | 5 app types, and which rules each one keeps strict or relaxes |
| `references/directions.md` | How to derive a direction, the house looks to avoid, 8 directions with token values |
| `references/composition.md` | Layout without boxes, shapes to use instead of the card grid, rhythm, small screens |
| `references/foundations.md` | Color, typography, layout and spacing, surfaces, icons and imagery, motion |
| `references/content.md` | Copy rules, realistic data, empty states, greetings |
| `references/fix-pass.md` | The 8-step fix pass with before → after examples |
| `references/signature-details.md` | Product-specific details by product type, and the patterns behind them |
| `references/patterns/*.md` | Sidebar, dashboard, controls, process states, landing page, mobile |
| `references/accessibility-and-rtl.md` | States, contrast, keyboard, reduced motion, RTL and Arabic |
| `references/frameworks.md` | Tailwind v3/v4, shadcn/ui, CSS-variable and React Native setup |
| `references/tells.md` | The full tells checklist, with the scanner rule for each |
| `assets/tokens.css`, `assets/tokens.native.ts` | Starter token files to copy into the project (web, React Native) |
| `scripts/scan_tells.py` | Source scanner for mechanical tells (Python 3.8+, no dependencies) |
| `scripts/audit_page.js` | Rendered-page audit, run in the browser: contrast, fonts, overflow, structure, house looks |
