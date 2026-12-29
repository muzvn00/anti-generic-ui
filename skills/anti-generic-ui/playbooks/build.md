# Build a new screen

For a screen, page or app that doesn't exist yet. You need the brief from `SKILL.md` first.

## 1. Direction

Read `references/directions.md` and derive the direction; don't pick one from the catalog and stop there. In your reasoning:

1. List 8–10 concrete things from the product's world.
2. Write three candidates, one line each, that differ in **structure**, not only in color. Name the source of the color, the type and the structure.
3. Drop the one you would give any product in this category, and any that matches a house look in that file.
4. State the winner in one line: "Ward board: people down the side, the day across, tape-colored strips for visits." "Modern, clean, minimal" is not a direction.

An existing brand or design system wins over this step, and so does a look the user asked for.

## 2. Layout without style

Read `references/composition.md`, then the pattern file for the screen type (table in `SKILL.md`). Block out the screen with real content and no boxes. Decide what is primary, secondary and tertiary.

Describe the layout in one sentence. If the sentence fits any product, change the layout now; it's the cheapest moment.

## 3. Tokens

Define colors, type scale, spacing, radius, elevation and motion as CSS variables (or a theme object) **before** writing components. Start from `assets/tokens.css` (`assets/tokens.native.ts` for React Native) and replace its values: they are a gray placeholder, not a design. Load every font you name. Components use only tokens; this alone removes most randomness.

For Tailwind, shadcn/ui or React Native, read `references/frameworks.md` to wire the tokens into the theme.

## 4. Build

Read `references/foundations.md` (color, type, layout, surfaces, icons, motion) and write the UI with the tokens. Include hover, focus-visible, active, disabled, empty, loading and error states as you go, not afterwards (`references/accessibility-and-rtl.md`).

## 5. Signature details

Read `references/signature-details.md` and add one or two details only this product would have. A screen that is clean but anonymous still fails.

## 6. Subtract

Go through the first column of the table in `playbooks/restyle.md` once, in order. You are looking for things that slipped in by habit, so most steps should take a moment.

## 7. Deliver

Go through `checklists/before-delivery.md`. It includes the checks, at least one round of fixes, and the report.
