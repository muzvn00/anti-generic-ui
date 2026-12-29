# Add or change one component

For a single component, a small tweak or one new section inside a product that already has a design. The product's direction is already chosen: follow it, even if you would have chosen another.

1. **Find the system.** Read the tokens or theme, and two or three existing components that are close to the new one. Note their sizes, radius, borders, states and wording. Reuse a component that already does the job.
2. **Decide its rank.** Is it primary, secondary or tertiary on the screen where it will sit? A new component is rarely the primary one, so it shouldn't be the loudest.
3. **Build with the existing tokens.** Don't add a color, font, radius or shadow the project doesn't have. If the job really needs one, add it as a token and say so.
4. **Include all its states**: hover, focus-visible, active, disabled, loading, empty, error, and very long content (`references/accessibility-and-rtl.md`). For buttons, filters and toolbars read `references/patterns/controls.md`; for fields, `references/patterns/forms.md`.
5. **Check it in place.** Run the scanner on the changed file and look at the component on its real screen, beside its neighbors, at desktop and phone width.

If the project's own design is generic, don't restyle it from inside one component. Match it, and mention in one line what a restyle would change.

Report in one or two lines: what you added, which existing parts you reused, any new token, and how you checked it.
