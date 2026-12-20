# Signature details

After decluttering, a screen can look clean but anonymous. Signature details are what pass the swap test: put a different logo on the screen and it would no longer make sense.

**Why**: generic UI is generic because every product gets the same components. A detail derived from the product's own data and workflow can't be copied onto another product, so it reads as designed.

## What makes a good one

- **Functional**: it answers a question the user actually has ("am I on track?", "what's happening now?", "what's next?").
- **Data-driven**: it's drawn from real values, not decoration.
- **Small**: a line, a strip, a row of ticks, a pinned card. Not a new section.
- **In the product's own unit**: visits, runs, credits, revisions, SKUs, sprints.
- **One or two per screen.** More than that and they compete.

## Patterns

| Pattern | What it is | Example |
|---|---|---|
| Reference line | A goal, "now", average or limit drawn across data | Goal line on a sprint chart; "now" line across a schedule |
| Scrubbable readout | Hover or drag along a chart to read any point | Portfolio value at any day, with the date and delta |
| Single-hue mini chart | Ticks, histogram, heatmap or sparkline in one hue, one highlight | 24h run histogram with the one retry in amber |
| Progress in the domain's unit | Progress as discrete marks, not a generic bar | $186k of $250k as tick marks · 74.4% |
| Next-up card | One pinned card for the next thing that will happen | Next carrier pickup · 16:30 · 12 of 18 packed |
| Peek panel | Details of a row beside the list, without leaving | Click a visit → caregiver, address, notes on the right |
| Presence | Who's online, what's live, what synced when | Avatars with an online dot; "Synced just now"; "Live" |
| Time that knows itself | Past steps back, today is marked, future is quiet | Past calendar days dimmed; weekends hatched |
| Chain or flow glyphs | The real apps or steps a thing passes through | Typeform › Claude › HubSpot on a workflow row |

## By product type

| Product | Signature details |
|---|---|
| Team dashboard | Goal line on the chart; deltas next to each person; who's online and what's live |
| Calendar / issue tracker | One issue = one bar across its days; weekends hatched; past days step back; a category panel you drag from |
| Schedule / dispatch | "Now" line across the board; peek at a visit; "All covered · 48 of 48" with the reassignment fact |
| Finance / portfolio | Hairline chart you can scrub; green/red only on change |
| Sales / CRM | Target as tick marks; deals closing this week with amount and day |
| Automation | App-chain icons per workflow; 24h run histogram with the retry highlighted; run counts |
| Analytics | Activity heatmap by hour; sparklines in status color beside saved reports |
| Hiring | Pipeline as one segmented bar with stage counts; today's interviews with time and call app |
| Audio / media | Voice previews with play buttons; waveform with the played part in the accent |
| Logistics / commerce | Low-stock items with thumbnails and "2 left"; next carrier pickup with packed count |
| Deploy / CI | Stepper with per-step durations; logs streaming under the current step |
| Research / docs | Open notebook as a tree with page counts; sources count; recent questions with age |
| Architecture / files | Project photo; drawing sets as a tree with counts; file in review with revision |

## How to find one for a new product

1. From the brief, take "the one thing" the user must see first.
2. Ask what question it answers and what the *reference* is: a goal, now, last week, a limit.
3. Draw the reference into the data (a line, a mark, a highlight) instead of adding a new widget.
4. If the product has a natural "next" (pickup, meeting, deploy), pin it as one quiet card.
