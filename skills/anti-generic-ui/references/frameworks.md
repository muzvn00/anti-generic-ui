# Frameworks: Tailwind, shadcn/ui, plain CSS and React Native

**Why**: the generic look is mostly the framework defaults. Override the theme once, at the token level, and components follow.

## Plain CSS

Copy `assets/tokens.css` into the project, fill in the direction's values (`directions.md`), and use only `var(--…)` in components. Keep raw hex values, pixel sizes and shadows out of component styles.

## Tailwind v4 (CSS-first config)

Map the tokens in `@theme` so utilities use them, and avoid default palette classes (`indigo-*`, `violet-*`, `purple-*`) in markup.

```css
@import "tailwindcss";
@import "./tokens.css";

@theme inline {
  --color-bg: var(--bg);
  --color-surface: var(--surface);
  --color-surface-2: var(--surface-2);
  --color-line: var(--line);
  --color-text: var(--text);
  --color-text-2: var(--text-2);
  --color-accent: var(--accent);
  --color-accent-text: var(--accent-text);
  --color-ok: var(--ok);
  --color-warn: var(--warn);
  --color-bad: var(--bad);
  --font-sans: var(--font-sans);
  --font-mono: var(--font-mono);
  --radius-sm: var(--radius-sm);
  --radius-md: var(--radius-md);
  --radius-lg: var(--radius-lg);
}
```

Then write `bg-surface border-line text-text-2 rounded-md`, not `bg-white shadow-lg rounded-2xl text-gray-500`.

## Tailwind v3 (`tailwind.config.js`)

```js
module.exports = {
  theme: {
    extend: {
      colors: {
        bg: "var(--bg)", surface: "var(--surface)", "surface-2": "var(--surface-2)",
        line: "var(--line)", text: "var(--text)", "text-2": "var(--text-2)",
        accent: "var(--accent)", "accent-text": "var(--accent-text)",
        ok: "var(--ok)", warn: "var(--warn)", bad: "var(--bad)",
      },
      fontFamily: { sans: "var(--font-sans)", mono: "var(--font-mono)" },
      borderRadius: { sm: "var(--radius-sm)", md: "var(--radius-md)", lg: "var(--radius-lg)" },
      boxShadow: { float: "var(--shadow-float)", modal: "var(--shadow-modal)" },
    },
  },
};
```

## shadcn/ui

shadcn apps look alike because they keep the default tokens. Change them in the global CSS:

- `--primary` / `--primary-foreground` → the direction's accent (often ink).
- `--radius` → the direction's base radius.
- `--background`, `--card`, `--muted`, `--border` → the tinted neutral ramp.
- Fonts → the direction's families via `--font-sans` / `--font-mono`.
- Remove `shadow-sm`/`shadow` from `Card` if the direction separates with hairlines.
- Prefer `ToggleGroup` / `Tabs` over `Select` for 2–5 options.

## React Native and Expo

Copy `assets/tokens.native.ts` into the project as `tokens.ts` and fill in the direction's values. Colors come from a hook so dark mode works; the rest are constants.

```tsx
const c = useColors();

<Pressable
  accessibilityRole="button"
  onPress={onPress}
  style={({ pressed }) => ({
    minHeight: touch,
    paddingHorizontal: space.lg,
    justifyContent: "center",
    backgroundColor: pressed ? c.surface2 : c.surface,
  })}
>
  <Text style={[type.body, { color: c.text }]}>Log a run</Text>
</Pressable>
```

With NativeWind, put the same values in the Tailwind config as above and avoid the default palette. With React Native Paper, Tamagui or Gluestack, set the theme from the tokens before building screens. For how the screens should behave, read `patterns/mobile.md`.

## Component libraries in general (MUI, Chakra, Mantine, Radix Themes)

Set the theme's palette, typography, radius and shadows from the tokens before building screens. Turn off elevation on static surfaces (`Paper`/`Card` variant outlined).
