---
name: anti-generic-ui
description: Design and restyle user interfaces so they look intentional instead of AI-generated. Use this skill whenever you build, restyle, polish, review or critique any UI (dashboards, admin panels, sidebars, tables, settings screens, landing pages, mobile app screens, components, HTML/CSS, React, Vue, Svelte, Tailwind, shadcn/ui, React Native, Expo), even if the user only says "make it look better", "less generic", "less AI", "more premium", "clean this up", or asks for a screen without mentioning design. Also use it when a UI shows a default AI look, such as indigo gradients, emoji labels, "Welcome back 👋", equal grids of identical cards, or the newer one, a cream page with a serif headline, terracotta accent and small tracked labels.
license: MIT
compatibility: Works in any agent that loads Agent Skills, on Windows, macOS and Linux. The source scanner needs Python 3.8+ and the page audit needs a browser the agent can control. Without them the skill still works and says what it skipped.
---

# Anti-generic UI

AI-generated UI looks the same because it ships the defaults: indigo/violet gradients, `rounded-2xl` + `shadow-lg` on everything, an icon in a colored circle next to every title, equal grids of identical cards, emoji in labels, "Welcome back 👋", and hero → 3 feature cards → testimonials → CTA. When every element is decorated equally, nothing is important and nothing looks designed.

Avoiding that look is not enough. Told "not purple", models move to a second default: a cream page, a serif headline with one italic word, a terracotta accent, small tracked labels and hairlines, or near-black with acid green. It looks tasteful and is just as interchangeable. **The goal is a screen that could only belong to this product**, not a nicer template.

Good UI comes from **decisions**: a direction, a small token system, a clear hierarchy, real content and finished details. Most fixes are subtraction. What remains after subtraction is what makes a screen look designed: one or two details that only this product would have.

## The 6 core rules

These are strict for work tools and most other screens. The app type in the brief decides which ones relax: a game needs more color and more celebration than a CRM. Everything in `references/` elaborates them.

1. **Derived, not picked.** Color, type and structure each come from something concrete in the product's world, and you can name it. "Clean and warm" is not a source.
2. **One fixed color.** Neutral surfaces plus one accent. Status colors (green, amber, red) carry meaning, never decoration. No gradient headers, gradient text or rainbow chips.
3. **The content is the hero.** If an icon, badge or banner doesn't help someone find, understand or act on something, delete it.
4. **One primary, the rest secondary.** Size, weight and position show importance. Never an equal grid of same-size cards by default; never a row of equally loud buttons.
5. **Shadow only for what floats.** Menus, popovers, modals, toasts, dragged items. Everything else separates with space, a background step or a hairline. One radius scale.
6. **Numbers with meaning.** Every metric has a period and a comparison. Tabular figures and aligned columns; in work tools, machine values (times, IDs) in mono.

## 1. Write the brief

Paths below are relative to this skill's folder, not to the user's project. Read only what the task needs.

In your reasoning, write down in a few lines:
- **App type**: work tool, consumer, marketing and content, store, or playful. For anything except a work tool, read `references/app-types.md` before going on: it says which rules stay strict and which relax.
- **Platform**: web, or a mobile app. For mobile, `references/patterns/mobile.md` applies on top of everything else.
- **Who** uses the screen and in what situation (glancing on a phone, working in it all day).
- **The one thing** they must see or do first.
- **Content inventory**: the real data, labels and actions, in the user's domain words. In an app mockup, fill gaps with realistic data; on a public page, never invent claims (`references/content.md`).
- **Density**: calm marketing page or dense work tool.
- **The domain's shape**: its natural axis or object (time, a goal, a flow of steps, files, people). The layout should follow it.

For one component or a small tweak, skip the brief and open its playbook.

## 2. Open one playbook and follow it

| The user wants | Playbook |
|---|---|
| A new screen, page or app | `playbooks/build.md` |
| An existing screen to look better, cleaner or less generic | `playbooks/restyle.md` |
| An opinion, critique or review, with no changes | `playbooks/review.md` |
| One component, a small tweak or a new section in an existing design | `playbooks/component.md` |

If two fit, take the one that changes less. For a new screen in a product that already has a design system, use `playbooks/build.md` and keep the system's color, type and components.

## 3. Read the pattern for the screen

| Building… | Read |
|---|---|
| Sidebar or app navigation | `references/patterns/sidebar.md` |
| Dashboard, table, chart, metrics | `references/patterns/dashboard.md` |
| Search, filters, toolbars, segmented controls, buttons | `references/patterns/controls.md` |
| Forms, sign-in, sign-up, settings, checkout fields | `references/patterns/forms.md` |
| Deploys, uploads, imports, pipelines, anything live or multi-step | `references/patterns/process-states.md` |
| Landing or marketing page | `references/patterns/landing-page.md` |
| Product list, product page, cart | `references/patterns/store.md` |
| Game, kids' learning, quiz, event toy | `references/patterns/playful.md` |
| Mobile app screen (React Native, Expo, iOS, Android) | `references/patterns/mobile.md` |

## 4. Finish with the checklist

Every playbook that changes a screen ends with `checklists/before-delivery.md`: scan the source, look at the rendered screen, fix the weakest things, look again, report. Don't skip the look; a page that passes every rule can still be dull or broken.

## Reference map

| File | Contents |
|---|---|
| `playbooks/*.md` | Build, restyle, review, component: the steps for each kind of request |
| `checklists/before-delivery.md` | The checks, the by-eye tests and the report format |
| `checklists/tells.md` | The full tells checklist, with the scanner or audit rule for each |
| `references/app-types.md` | 5 app types, and which rules each one keeps strict or relaxes |
| `references/directions.md` | How to derive a direction, the house looks to avoid, 8 directions with token values |
| `references/composition.md` | Layout without boxes, shapes to use instead of the card grid, rhythm, small screens |
| `references/foundations.md` | Color, typography, layout and spacing, surfaces, icons and imagery, motion |
| `references/content.md` | Copy rules, realistic data, empty states, greetings |
| `references/signature-details.md` | Product-specific details by product type, and the patterns behind them |
| `references/patterns/*.md` | One file per screen type, listed in step 3 |
| `references/accessibility-and-rtl.md` | States, contrast, keyboard, reduced motion, RTL and Arabic |
| `references/frameworks.md` | Tailwind v3/v4, shadcn/ui, CSS-variable and React Native setup |
| `assets/tokens.css`, `assets/tokens.native.ts` | Starter token files to copy into the project (web, React Native) |
| `scripts/scan_tells.py` | Source scanner for mechanical tells (Python 3.8+, no dependencies) |
| `scripts/audit_page.js` | Rendered-page audit, run in the browser: contrast, fonts, overflow, structure, house looks |
