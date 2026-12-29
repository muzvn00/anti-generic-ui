# Restyle an existing screen

For "make it look better", "less generic", "clean this up". You need the brief from `SKILL.md` first.

## Before you change anything

1. **Look at it.** Render it at desktop and phone width and keep the screenshots; they are your "before".
2. **List what must survive**: every action, field, link, state and piece of data, and the names scripts and tests depend on (ids, classes, `data-` attributes, handlers). A restyle that loses a feature is a bug.
3. **Name what already works**, and keep it.
4. **Decide how deep to go.** If the project has a design system, keep its tokens and fix the use of them. If it has none, or it is one of the house looks, derive a direction with step 1 of `playbooks/build.md` and set the tokens first.
5. **Check the skeleton.** If the layout itself is the template (equal cards, hero and three features), new styling won't save it. Plan the new structure with `references/composition.md` now and apply it in step 7.

## The fix pass

Eight steps, in order, one concern at a time. Fixing everything at once turns into restyling instead of removing. Each step has a goal you could write as a caption under a before/after screenshot. If you can't caption a change in a few words, it's probably noise.

**Why this order**: removing comes before restyling, so you don't polish something that should be deleted. Words and type come before color, so hierarchy is fixed in grayscale first. Signature details come last, because they only stand out once the noise is gone.

| # | Step | Goal |
|---|---|---|
| 1 | Declutter | Cut what nobody reads |
| 2 | Copy | Facts, not cheerleading |
| 3 | Font | A chosen, loaded font; few sizes and weights |
| 4 | Imagery | Keyline icons, faces and real logos, not emoji or gradients |
| 5 | Colour | One accent; color means status |
| 6 | Controls | Counts, ⌘K, segmented, grouped with one primary |
| 7 | Layout | Hairlines, aligned numbers, the domain's axis |
| 8 | Signature details | 1–2 details only this product would have |

**App type**: steps 2, 4 and 5 are written for work tools. For a consumer, store or playful screen, check `references/app-types.md` first so you don't remove something that belongs there. On mobile, step 6 follows `references/patterns/mobile.md` instead: no `⌘K` or hover.

## 1. Declutter: cut what nobody reads

Delete before you restyle anything.

- Promo and announcement banners ("Tasklify AI is here!", "Earn up to 12% APY 🚀").
- "NEW", "PRO", "BETA", "AI ✨" pills on nav items.
- Welcome heroes and tip boxes on work screens.
- Stat cards that repeat what the table already shows.
- Icon columns with edit and delete on every row (move to hover or a ⋯ menu).
- Decorative dividers, background blobs, grain, faint grid lines, illustration filler.
- 01 / 02 / 03 markers on things that aren't steps; colored stripes down the side of cards.
- Drawn browser windows and invented terminals.

**Example**: a dashboard with a gradient welcome banner, an AI promo bar and four icon-circle stat cards → a one-line header ("My week · Tue 10 Nov · Synced just now") and two real modules.

## 2. Copy: facts, not cheerleading

Rewrite every string with real, specific content. See `references/content.md`.

- Emoji out of headings, labels and tags; IDs and names in.
- "Amazing! Every visit is covered 🎉" → "All covered · 48 of 48 visits".
- "Welcome back, David! 👋 Let's crush it!" → "Overview · 4 urgent issues".
- Generic buttons → verb + object.

## 3. Font: chosen, loaded, few sizes

- One UI family (or the direction's pair) at 400/500, 600 only for rare emphasis.
- One size for grid cells and table rows.
- Mono only for machine values in work tools (time, IDs, versions, shortcuts).
- Tracked uppercase labels above headings → delete them; most repeat the heading.
- Check that every named font really loads.
- Collapse the type scale to the token sizes; delete in-between sizes.

## 4. Imagery: keyline icons, faces and real logos

- Emoji → one outline icon set at one stroke width.
- Initials in rainbow circles → photos or one illustrated avatar set.
- Gradient coins and app placeholders → real logos and glyphs.
- Icon circles beside headings → nothing.

## 5. Colour: one accent, color means status

- Remove gradients, glows and glassmorphism.
- Don't replace purple with cream and terracotta, or with black and lime. If the palette has no source in the product, go back to `references/directions.md`.
- Pick one accent (ink counts). Neutral everything else.
- Reassign every remaining color to a meaning: status, change (green/red), or category at one shared weight.
- Active nav → background step. Saturated status pills in every cell → a small dot or icon + text.

## 6. Controls: counts, ⌘K, segmented, one primary

- Counts on nav items, muted and right-aligned; a badge only when action is needed.
- Search as a compact field with a `⌘K` hint.
- Dropdowns with 2–5 options → segmented controls.
- Group the toolbar: navigation, view, filters, then one primary action at the end.
- The primary action changes with the state (Cancel → Retry scan).

See `references/patterns/controls.md`.

## 7. Layout: hairlines, aligned numbers, the domain's axis

- Drop shadows on static cards → hairlines or background steps.
- Numbers right-aligned in tabular figures.
- Normalize spacing to the scale; measure row gaps and fix outliers.
- Let the domain's axis drive the layout: time on the x-axis for schedules, one bar per multi-day item in calendars.
- Break the equal card grid: one primary module, the rest smaller. Pick the replacement in `references/composition.md`.

## 8. Signature details: what only this product would have

Add one or two small, functional, data-driven details. See `references/signature-details.md`.

- Team dashboard → a goal line on the chart and deltas next to each person.
- Schedule → a "now" line across the board; peek at a visit without leaving.
- Portfolio → a hairline chart you can scrub, with a readout.
- Calendar → past days step back; weekends hatched and quiet.

## After the pass

Compare before and after: each step should be visible as a change you can name. Then go through your list of what must survive and confirm each item still works.

Finish with `checklists/before-delivery.md`.
