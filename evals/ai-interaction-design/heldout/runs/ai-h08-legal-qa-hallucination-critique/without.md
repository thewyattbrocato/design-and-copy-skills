**The drawer invites any policy question, answers from a narrow and outdated source, and sounds equally sure either way.** HR managers act on these answers and are accountable for them. One answer they know is wrong, such as the California one, means every other answer has to be checked by hand, and then the tool saves no time. This is my inference from your description, so confirm it with a few of those managers.

- **Hidden scope:** "Ask anything about company policy" promises coverage you don't have. It is now late December 2026 and only the 2024 handbook is indexed, so check for 2026 changes as well as the 2025 ones.
- **Silent gap-filling:** This is the most serious failure. California generally requires employers with five or more employees to provide up to five days of bereavement leave, while federal law requires none for private employers. An answer based on "US norms" could lead a manager to deny leave an employee is owed.
- **Unhelpful confidence score:** "94%" doesn't say 94% of what, and can sit on an answer with no relevant source.
- **Unverifiable sources:** A filename doesn't let anyone check a claim.
- **Dead-end feedback:** A blank box asks the user to do the diagnosis and promises nothing back.

## What to change, in order

**1. Stop unsupported answers.** This needs retrieval and prompt work, not only UI. If the indexed text doesn't support an answer, say so and don't fill in from general knowledge:

> **I can't answer this from the loaded documents.** The California addendum isn't included. Don't rely on the federal handbook for this, since state rules may differ.
> [Send to HR Legal]

For mixed questions, answer the supported part and label what's missing.

**2. Show coverage before and after the question.** Replace the empty state with:

> **Searches:** 2024 Federal Employee Handbook
> **Not included:** 2025 and later updates, state addenda
> Check current policy before acting.

Repeat a short version on each answer, because people copy answers out of the drawer.

**3. Make citations checkable.** Put the section, page, effective date and quoted passage next to the claim, with a link that opens the document at that spot. Show this by default.

**4. Remove the confidence pill.** Replace it with a plain status based on source coverage: "Supported by handbook §X," "Partly covered" or "Not covered." Verify that the cited passage actually supports the claim.

**5. Make feedback actionable.** Offer "Outdated," "Wrong state," "Source doesn't support this," "Missing document" and "Other," with optional text. Route reports to a named owner and tell the reporter what happened.

## Alongside these
- **Load the 2025 and later updates and state addenda**, then add a state selector so retrieval uses the right one.
- **Check past answers.** If you have logs, find state-specific and recently changed topics, and tell affected managers what to re-check. Bring in HR Legal.

## Before relaunching
Build a test set of real HR questions, including ones the tool *should* refuse. Set a release bar, with zero unflagged out-of-scope answers on that set. Then pilot with a few of the managers who stopped using it, and tell them specifically what changed.

If you can only ship one thing this week, ship item 1 with the coverage notice from item 2. If you can't block unsupported answers reliably yet, I'd pause the drawer for state-specific questions until you can.
