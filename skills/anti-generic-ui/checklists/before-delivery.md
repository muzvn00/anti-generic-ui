# Before delivery

The last page of every playbook that changes a screen. Do it in this order.

## 1. Scan the source

```bash
python <this-skill>/scripts/scan_tells.py <path-to-ui-files>
```

It reports mechanical tells with a line number and a fix. Fix each one or keep it on purpose. Try `python3`, or `py` on Windows, if `python` is missing; without Python, skip it and say so. It reads web files and React Native styles, not Swift, Kotlin or Dart. If the app type relaxes a rule, pass `--ignore` as shown in `references/app-types.md`.

## 2. Look at the screen

Source code can't show whether a page looks designed. Render it with whatever the session has (a browser tool, Playwright, an emulator) at desktop and phone width, take a screenshot of each, and look at them.

On a web page, also run the whole of `scripts/audit_page.js` as JavaScript in the page, at both widths. It measures what was really drawn: contrast, fonts that didn't load, sideways scroll, small targets, equal card rows, boxes in boxes, and whether the page matches a house look. Its `loudest` list shows what people read first.

## 3. Judge what no script can

- [ ] **Squint**: the first thing you see is "the one thing" from the brief. If it isn't, fix hierarchy, not decoration.
- [ ] **Swap**: with a competitor's name on it, the screen would no longer make sense. If it still works, the direction isn't in the structure yet.
- [ ] **Remove one**: you took away the decoration you like most and checked whether anything was lost.
- [ ] **Grayscale**: hierarchy still works without color.
- [ ] **Covered**: no sticky bar, sheet or button sits on top of a price, a control or a last row.
- [ ] **Real content**: long names, empty values, 0 and 1,000,000, errors, RTL if relevant.
- [ ] **Working**: every control you drew does something, or is clearly marked as not connected.
- [ ] **Honest**: no invented customers, reviews, ratings or statistics on a public page.
- [ ] **Before/after**, when restyling: each change can be named in a few words, and nothing people used is gone.

`checklists/tells.md` has the full list of tells. Use it when something looks off and you can't say why.

## 4. Fix, then look again

Write down the three weakest things you see, fix them, and render again. Do at least one such round; the first render is a draft. A clean scanner and audit mean no known mistakes, not a good design.

## 5. Report

End your reply with a few short lines in this shape:

```
Direction: <name> for a <app type>, from <the source in the product's world>
Removed: <the main things you cut> (leave out for a new screen)
Signature details: <the 1–2 product-specific details>
Checked: <rendered at which widths, or not rendered>; scanner and audit <n> findings left, <why they're kept>
Placeholders: <claims, photos or data the user must supply> (leave out if none)
```

If you have no browser tool, ask the user to paste `scripts/audit_page.js` in the browser's console, or to send a screenshot, when the result matters. If you couldn't render the screen, say so instead of describing how it looks.
