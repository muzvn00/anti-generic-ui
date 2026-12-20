# Process and live states

Deploys, imports, uploads, scans, AI runs: anything that takes time or has steps. These screens feel crafted when they show exactly where things are and change the next action as the state changes.

## Steppers

- Steps left to right (or top to bottom on mobile), connected by a line that fills as steps complete.
- **Done**: check mark, muted, with its duration in mono below ("15.0s").
- **Current**: a spinner ring and a live timer in tabular mono.
- **Future**: empty and quiet.
- A small counter in the header: "Step 3/5".
- Context toggle (Staging / Production) as a segmented control, not a dropdown.

## Streaming logs

- Show the log of the current step only, under the stepper.
- New lines fade in (120–200ms); the line in progress has a small spinner; finished lines get a done icon.
- Each line is a fact with a number: "Resolving 1,096 packages", "Compiling 214 modules", "Unit: 1,102 passed".
- The step's elapsed time sits at the top right of the log panel, in mono.

## Failure

- The failed step and its log line turn red, with the reason in words: "2 high-severity issues".
- The status pill changes to "Failed".
- **The primary action becomes the fix**: "Cancel" → "Retry scan".
- Nothing else turns red. The rest of the UI stays calm so the failure is the only signal.

## Success

- The last step gets its check and duration; the final log line states the outcome ("Live on staging").
- The primary action becomes the next useful thing ("Open staging", "Promote to production").

## Live indicators

- A small dot + "Live", "Synced just now", "2m ago". No pulsing glow.
- Background refreshes don't move the layout; numbers change in place with tabular figures.
- Respect `prefers-reduced-motion`: replace fades and spinners with instant state changes and static icons.
