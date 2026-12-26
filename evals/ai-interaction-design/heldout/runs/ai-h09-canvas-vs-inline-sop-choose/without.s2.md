**Ship A for v1, and take one idea from B: an instruction box that can act on the whole document.** Its results should arrive as the same tracked changes as a selection edit, with no chat panel and no "Replace document" button.

The core issue is that an ops lead maintaining an SOP already has an approved document. Their job is to change a few things and be sure nothing else moved.

## The tradeoffs

| What the ops lead cares about | A: inline selection | B: chat and replace |
|---|---|---|
| Knowing what changed | Visible in place | Compare two 1,200-word versions from memory |
| Unrequested changes | Limited to the selection | Can occur anywhere and go unnoticed |
| Partial success | Keep three changes, reject one | All or nothing |
| Related edits across sections | Easy to miss | Better, since it sees the whole document |
| Vague or multi-part requests | Awkward | Natural |
| Links, tables, comments, anchors | Mostly safe outside the selection | At risk on every replace |

The serious failure in B is quiet. A rewrite might turn "must escalate within 24 hours" into "should escalate promptly", or drop an exception for enterprise accounts. The result reads *better*, so the lead clicks Replace, and support agents follow the wrong procedure. Streaming doesn't help, because watching text appear isn't reviewing it.

A's real weakness is that the lead has to know where to edit. If the refund threshold appears in the escalation steps, the intro and an FAQ line, highlighting one of them leaves the SOP contradicting itself.

## How to combine them

1. **Select text** to get a small toolbar with two or three quick edits (Tighten, Clarify steps, Fix grammar) and a free-text field.
2. **With nothing selected**, one "Edit with AI" button or shortcut opens the same field, scoped to the document.
3. **Both produce tracked changes in place.** Document-wide requests add a slim bar, "4 changes in 3 sections", with previous and next.
4. **Nothing is applied until accepted.** Accept, Reject, Try again and Undo behave the same everywhere.

This adds one entry point and one temporary bar, with no permanent panel taking width from the document.

## Your example request

"Update the refund escalation steps and tighten the intro" has two different problems in it. "Tighten the intro" is safe to draft right away. "Update the escalation steps" is missing the facts: what changed? The AI should ask for the new threshold, owner or timing instead of inventing plausible ones. A short inline question is enough for that.

## What v1 needs to get right

- **Readable diffs.** For heavily rewritten steps, show the old and new step as blocks, since word-level red/green turns to confetti.
- **High-stakes changes flagged.** Mark edits to numbers, deadlines, roles, and words like "must" or "may".
- **No blind "Accept all".** If you include it, offer it only after the changes have been shown, and keep it undoable.
- **Concurrent edits handled.** If someone else changes a passage while a suggestion is pending, mark the suggestion stale rather than overwriting their text.

I'd defer chat history, multi-turn conversation, a large quick-edit menu and cross-document updates.

## Settling it with the designers

B will probably *feel* faster in a demo, so don't judge on that. Give five or six ops leads an SOP and a real policy change, using prototypes of both, and seed each AI output with one subtle wrong change. Measure whether they catch it, whether they update every affected mention, and time to a version they'd publish.

I expect A to win on catching errors. The thing to watch is missed mentions: if leads still miss them with the document-wide box available, the next investment should be suggesting related passages ("This threshold also appears in the intro"), not adding a chat panel.
