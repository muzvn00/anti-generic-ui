# Dashboards, tables and charts

**Why**: a dashboard exists to answer "is it OK, and what needs me?". Equal grids of stat cards answer neither; hierarchy and context do.

## Structure

- **One hero module** with its breakdown (the main KPI with a chart and a goal line, or the main list). Secondary metrics compact and grouped in one strip.
- **A header that carries facts**: title, period, sync state, what needs attention ("My week · Tue 10 Nov · Synced just now · 2 workflows need attention").
- **No welcome hero, no promo banner, no tip box.**
- Break symmetry: one wide module next to stacked smaller ones.

## Metrics

- Every number: label, value, period, comparison. Units next to values.
- Value large and strong; label small and muted; comparison small, colored only if it needs attention.
- "of" framing when there is a limit or goal: "$84.00 / $200", "23 of 28 live", "$186k of $250k".
- No icon circles on stat cards.

## Tables

- Left-align text, right-align numbers, tabular figures, mono for IDs.
- Light or no vertical lines; hairline row separators or zebra by background step.
- Row hover; actions on hover or a ⋯ menu, not an edit/delete icon column on every row.
- Status and priority as a small dot or icon + text, not a saturated pill in every cell.
- Sticky header on long tables; truncation with an ellipsis and a tooltip.
- Row click opens a peek panel instead of navigating away.

## Charts

- One hue plus gray. The series that matters in the accent; comparisons and history in neutral.
- **A hairline, not a flood**: line charts without gradient area fills by default.
- Minimal axes, light gridlines, direct labels instead of legends when possible.
- Highlight the latest value or the anomaly (one amber bar in a gray histogram).
- Add the reference: a goal line, an average, a limit, "now".
- Scrubbable readout on time series where people compare points.
- No donut or pie for more than 3 parts. Never 3D.

## Schedules and calendars

- Time is the axis. People or resources are rows.
- A multi-day item is one bar across its days, not a chip repeated per day.
- Past steps back (dimmed), today is marked, weekends are hatched and quiet.
- A "now" line on day views.
- Color means status (confirmed, in progress, missed, at risk); categories at one shared weight.
- Gaps between visits shown as small mono durations ("12m") when travel time matters.
