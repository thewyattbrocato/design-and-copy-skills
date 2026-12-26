# Reviewable diffs, reversible edits and generative UI

Load when the AI proposes changes to user-owned text, code or records, or when a response should render structured interactive UI components instead of plain prose.

## Reviewing and applying drafted edits

Silently replacing text a person wrote destroys trust and makes subtle errors hard to spot. Every AI-proposed edit to existing content needs a clear review state.

- **Show what changed, not just the replacement.** Default to an inline or side-by-side diff (removed text struck through with a tint, added text highlighted with a cue besides color such as `+` / `-` or clear labels) so the reader can inspect the exact delta in seconds.
- **Three explicit controls on a proposal.** Offer **Accept** (apply the change), **Reject** (discard and leave original untouched), and **Edit** (adjust before applying, or refine with a short follow-up instruction). For multi-hunk or multi-field edits, allow accepting or rejecting individual parts rather than forcing all-or-nothing.
- **Keep one-step Undo / Revert after applying.** Accepting a suggestion must push cleanly onto the document's undo stack and show a brief, non-blocking revert option right after apply.
- **State why a change was proposed.** A short one-line note above the diff ("Shortened opening and matched dates to the attached schedule") helps the person spot when the model solved the wrong problem.
- **Preserve user ownership.** When the person edits a draft manually and then asks the AI for another pass, respect their manual edits or clearly mark any section the new pass wants to touch again.

## When to render structured / generative UI in a response

Wall-of-text answers work poorly when the person is comparing options, narrowing a set, inspecting a schedule, or confirming structured fields. Render a bounded UI component inside the response when the structure directly helps the decision:

| User intent | Prefer over prose | Include |
| --- | --- | --- |
| Comparing 2–5 options | Compact comparison table or aligned option cards | Consistent rows (price, key limits, tradeoffs), direct pick or filter action |
| Narrowing results | Inline filter chips or short shortlist with live counts | Visible active filters, direct link to open full view |
| Reviewing extracted fields | Editable structured form preview | Source snippet next to uncertain or low-clarity fields, explicit Save / Apply button |
| Inspecting a timeline or plan | Ordered checklist or schedule block | Editable dates/owners, clear distinction between proposed and saved state |

### Rules for in-stream UI components

1. **Use the product's own components and visual grammar.** A generated widget inside an assistant response should look like a calm, inspectable part of the host app—not a random micro-app with clashing fonts, neon gradients or invented badges.
2. **Keep every widget bounded and stateful.** Clearly label whether the widget is a **proposal / preview** or **live saved state**. Changing a filter or toggle inside a preview card should update cleanly without unexpectedly mutating production records.
3. **Never hide actions behind chat re-prompting.** If a card shows three dates or four filters, let the person click the control directly instead of typing "change option 2 to Thursday" back into the chat box.
4. **Provide a plain-detail fallback.** Allow expanding raw details, copying structured data, or opening the item in its full workspace screen when the compact card is not enough.
5. **Graceful degradation.** If the structured payload is incomplete or the response stopped early, render the valid fields clearly and mark missing ones as incomplete rather than showing a broken layout or raw JSON.

## Separating exploration from commitment

Keep a visible line between **exploring** (asking questions, previewing diffs, adjusting sliders in a generated card) and **committing** (saving to a record, sending an email, publishing a change). Exploration is instant and reversible; commitment always requires a plain, named action ("Apply 3 edits to draft", "Save extracted fields") that states exactly what will change.
