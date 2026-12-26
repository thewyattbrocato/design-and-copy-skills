**Ship A for v1, and take one thing from B:** the ability to give an instruction without selecting text first. Its output should be the same tracked changes in the document. Don't ship a chat panel or "Replace document".

## Why A fits this job

An ops lead updating an SOP isn't writing a new document. They're changing a procedure people already follow, and they need to know exactly what changed. The worst failure is an unnoticed change: "within 24 hours" becomes "within 48 hours", "must" becomes "should", or an exception disappears.

| Concern | A: inline diff | B: rewrite and replace |
|---|---|---|
| Verifying the change | Review only what changed | Compare two versions of about 1,200 words by eye |
| Untouched text | Stays untouched | Can drift anywhere |
| Partly good output | Keep the good, reject the rest | All or nothing, or copy and paste |
| Comments, links, tables, numbering | Easier to preserve | Easily broken by wholesale replacement |
| Multi-section requests | Weak if selection is required | Strong |
| Knowing where to edit | User has to find it | AI finds it |

B's last two advantages are real. "Update the escalation steps and tighten the intro" touches two separate places, and a change to a refund threshold may also appear in a table or FAQ that the lead forgot about. Selection-only editing would leave the SOP contradicting itself.

## The combined design

Use **one review surface with two ways in**:

1. **Highlight text:** a small popover with two or three quick edits (Tighten, Clarify steps, Fix grammar) and an instruction field.
2. **No selection:** an "Edit with AI" button or shortcut that opens the same field, scoped to the whole document.

Both produce in-place tracked changes. A document-wide request adds only a slim bar, such as "4 changes in 2 sections · Previous / Next", which disappears when review ends. There's no permanent panel or transcript.

## Details that matter more than A versus B

- **Missing facts:** "Update the refund escalation steps" doesn't say what the new steps are. The AI should ask, not invent a plausible policy.
- **Related mentions:** If a threshold changes, flag other places that still use the old one, and propose those as separate changes.
- **Diff granularity:** Group by step or sentence. Word-by-word red and green becomes unreadable after a rewrite.
- **Meaning changes:** Call out edits to numbers, deadlines, roles, and words like "must" or "may".
- **Accessibility:** Use strikethrough and underline as well as red and green.
- **Draft safety:** Pending suggestions shouldn't be visible to SOP readers until accepted and published.
- **Concurrent edits:** If the underlying text changed after generation, mark the suggestion stale instead of applying it.
- **Recovery:** Undo covers the last action, and version history covers mistakes found next week. "Try again" should regenerate one change without resetting decisions on the others.

## v1 scope

**Include:** both entry points, tracked diffs, per-change Accept and Reject, Try again, Undo, and the missing-facts question.

**Defer:** chat history, follow-up conversation, a large quick-edit menu, and cross-document updates.

I'd keep "Accept all", but only after the changes are visible, since forcing 20 clicks on grammar fixes is tedious.

## Settling it with Designer B

Test both prototypes with about five ops leads on a real SOP and the refund task. Plant one unrequested change, such as an altered deadline, in each output. Measure whether they catch it, whether they find every place that needed updating, and how long it takes to reach a version they'd publish.

My prediction is that B feels faster up to the moment of replacement and does worse at catching the planted change. That's a hypothesis to test. A chat panel would earn a place later if leads often need back-and-forth to work out *what* the procedure should say, and even then its edits should land as tracked changes.
