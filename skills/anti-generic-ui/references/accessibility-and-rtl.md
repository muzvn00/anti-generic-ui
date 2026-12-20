# Accessibility, states and RTL

Bake these in while building. Retrofitting them later means redesigning.

## States

- Every interactive element has **hover, focus-visible, active and disabled** states.
- **Visible focus rings**, never removed. If you remove the default outline, replace it in `:focus-visible` with a 2px ring in the accent at 2px offset.
- **Loading**: skeletons that match the real layout, not a centered spinner for the whole page.
- **Empty, error and success** states designed and written (see `content.md`).
- **Long content**: truncation with an ellipsis and a tooltip; wrapping where reading matters.
- **Touch targets** ≥ 40–44px on mobile.

## Accessibility

- Semantic HTML first: `button`, `a`, `nav`, `main`, `header`, `table`, `label`, `fieldset`. No clickable `div`s.
- Color is never the only signal: add text, an icon or a shape (status dot + label).
- Contrast: body text ≥ 4.5:1, large text and UI parts ≥ 3:1. Check muted text on tinted backgrounds, it fails most often.
- Keyboard: logical tab order, visible focus, `Esc` closes overlays, arrow keys inside menus and segmented controls.
- Icon-only buttons have an `aria-label`; decorative icons have `aria-hidden="true"`.
- Live regions (`aria-live="polite"`) for streaming status and toasts.
- `prefers-reduced-motion`: turn transitions and spinners into instant changes and static icons.
- `prefers-color-scheme`: if dark mode exists, follow the system by default.

## RTL and multilingual

- Use logical CSS properties (`margin-inline-start`, `padding-inline`, `inset-inline-end`, `border-start-start-radius`) so the layout mirrors correctly. In Tailwind use `ms-*`, `me-*`, `ps-*`, `pe-*`, `start-*`, `end-*`.
- Set `dir="rtl"` on the root, not per element.
- Mirror directional icons (arrows, chevrons, back, forward). Don't mirror logos, media controls, checkmarks, or charts' time axis unless the product requires it.
- Fonts designed for the script: IBM Plex Sans Arabic, Readex Pro, Alexandria, Noto Kufi Arabic (headings), Noto Sans Arabic (body). Arabic usually needs more line-height (1.6–1.8 for body).
- Don't letter-space Arabic, and don't use all-caps overlines for it; use weight or size instead.
- Format numbers, currencies and dates with `Intl.NumberFormat` and `Intl.DateTimeFormat` for the locale; decide explicitly between Western and Eastern Arabic digits.
- Test with real translated strings: German and Arabic expose overflow fast.
