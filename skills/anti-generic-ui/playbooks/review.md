# Review a UI

For "review", "critique", "what's wrong with this" and "does this look AI-generated". **Change no files.** The result is a short ranked list the user can act on. If they also asked for the fixes, review first, then continue with `playbooks/restyle.md`.

## 1. See it

Render the screen at desktop and phone width and look at the screenshots before you read the code. Code explains a problem; it doesn't show which one matters. If you only have a screenshot, review what is visible. If you only have code, say that you haven't seen it drawn.

Write the brief from `SKILL.md` from what you see: who it's for, the one thing they must see or do first, the app type. If you had to guess the one thing, that is already a finding.

## 2. Measure

Run both checks as described in `checklists/before-delivery.md`. Treat the output as evidence, not as the review: confirm each finding on the screen, drop the ones the app type or the brand justifies, and merge the ones with the same cause.

## 3. Judge

Work down this list and stop where the serious problems are. A page with the wrong first read doesn't need notes on its border radius.

1. **First read**: what do you see first, and is it the one thing?
2. **Structure**: does the layout follow the content, or a template? Would it fit any other product (`references/composition.md`)?
3. **Content**: real facts and the domain's words, or filler and invented claims?
4. **Use**: can people read it, reach it, operate it by keyboard and understand its states?
5. **Direction**: is there one, and does it come from the product? Is it a house look (`references/directions.md`)?
6. **Finish**: spacing, alignment, type, color, details (`checklists/tells.md`).

Also note what works. A restyle that throws away the good parts is a loss.

## 4. Report

At most seven findings, the most damaging first. Fewer is better. For each one:

- **What**, with its place on the screen and the file and line if you have the code.
- **Why it matters** to the person using it, in one sentence. "Looks generic" is not a reason; "the overdue invoices look the same as the paid ones" is.
- **The change**, concrete enough to do without asking you again.

Use this shape:

```
Verdict: <one sentence: what the screen gets right or wrong for its user>
Findings:
1. <what and where>. <why it matters>. Change: <what to do>.
Keep: <1–3 things that work>
Start with: <the one change with the most effect>
Checked: <rendered at which widths, or not rendered>; scanner and audit <run or not>
```

Keep taste and fact apart. A contrast failure is a fact. A color you would not have chosen is an opinion; leave it out, or say that it is one.
