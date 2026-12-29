# Forms, sign-in and settings

**Why**: the generic form is a small rounded card in the middle of an empty or gradient page, with a logo, "Welcome back" and gray placeholder text for labels. People don't enjoy forms; they want to finish them. The best design here is fewer questions, clear words and errors that help.

## Every form

- **Ask less.** For each field, say what breaks without it. Remove it, or ask later, if nothing does.
- **One column, in the order people think.** Two fields share a row only when they are one answer (expiry and security code, city and postcode).
- **Labels stay visible above the field.** A placeholder is an example of the format, never the label.
- **Field width hints at the answer**: a postcode field is short, an address is long. Don't stretch every field to the full width on desktop.
- **Mark the exception.** If most fields are required, mark the optional ones "(optional)".
- **Group with space and a short heading**, not with a card around each group.
- **Use the right input**: `type`, `inputmode` and `autocomplete` set, radio buttons for 2–5 visible choices, a select for long known lists. Allow paste everywhere, including passwords and codes.
- **Field border at 3:1 contrast** against the page. Pale gray boxes on white are hard to find.

## Errors and saving

- Check a field when the person leaves it, not while they type. Check everything on submit and move focus to the first error.
- Put the message beside the field, say how to fix it ("Use a date after 3 March"), and connect it with `aria-describedby` and `aria-invalid`. Never color alone.
- Keep everything they typed after an error, a refresh or a lost connection where you can.
- The button says what happens: "Create invoice", "Pay £42.10". Don't disable it without saying what is missing.
- While sending, keep the button's width, say "Saving…" and block a second press. Then state the result in place.

## Sign-in and sign-up

- **Start from the person, not the card.** The page can carry what they came for: the workspace they are joining, who invited them, the item waiting in their cart.
- Skip the split screen with a gradient, a stock photo or an invented quote.
- Offer the method most of your users have first. Show other providers with their real logos, as equal secondary buttons.
- Sign-up asks for the minimum. State the password rule before the first attempt, with a show/hide button.
- Say precisely what went wrong without revealing whether an account exists: "Email or password is incorrect", with "Reset password" beside it.

## Settings

- **Group by what people look for** ("Invoices", "Who can sign in"), not by how the system is built ("Preferences", "Advanced").
- Rows with the setting's name, its current value and one control. No card per setting.
- **One saving model per page.** Either every change applies at once and says so, or there is one save bar that appears when something changed.
- Show the effect beside the choice: "Invoices will read 03/12/2026".
- Dangerous actions sit at the end, named plainly, with what will be lost. No red box on a page where nothing is wrong.

## Long forms

- Split by topic only if each step makes sense alone. Show the step names, not only dots, and let people go back without losing answers.
- Show what's needed before they start: "You'll need your VAT number and a bank statement".
- End with a summary they can check, with an edit link for each part.

## Signature details

- The document itself, filling in as they type: the invoice, the label, the ticket.
- A check that uses the domain's knowledge: "That's a Sunday. We deliver Monday to Friday."
- A sensible default taken from last time: "Same as your order on 4 May".
