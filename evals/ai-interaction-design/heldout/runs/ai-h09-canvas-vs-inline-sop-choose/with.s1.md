**Ship A's review model for v1, plus one small piece of B: an instruction box that can target the whole document. No chat panel.** Its results should arrive as the same inline tracked changes A uses.

The risk in an SOP is rarely bad prose. It's a quietly changed step, threshold, owner or exception that people then follow.

## The tradeoffs for an ops lead

| What they need to do | A: inline selection | B: chat + Replace document |
|---|---|---|
| Fix one known section | Fast, and the rest stays untouched | Regenerates everything to change a little |
| Make changes in several places | **Weak:** they must find and select each one | **Strong:** one sentence covers it |
| Check what changed | Reads only the diffs, in context | Has to compare two 1,200-word versions by eye |
| Keep one good change, reject a bad one | Per change | All or nothing |
| Keep headings, numbering, links, callouts | Mostly untouched outside the selection | Can be lost in the round trip through chat |
| Spot a dropped exception | Shows as a red deletion | Easy to miss, because the new text reads smoothly |

B is better at expressing intent, especially when the lead doesn't know every place a policy appears. Its weakness is applying the result. Those two things can be separated.

A has its own blind spot: if the lead selects the escalation steps but the refund limit is also mentioned in the intro or an FAQ, a scoped edit leaves the SOP contradicting itself.

## The combined design

There are two entry points and one review surface:

1. **Select text:** a small toolbar offers "Tighten", "Simplify" and "Tell AI what to change".
2. **No selection:** an "Edit with AI" button (and shortcut) opens the same input, labelled **Scope: whole document**.

For "update the refund escalation steps and tighten the intro":

```text
 2 sections changed · 3 suggestions            [‹ Prev] [Next ›]
 Not changed, but check: "FAQ" also mentions refund approval

 ## Escalation steps
 3. Escalate refunds over [-$200-] {+$350+} to the shift lead.
                                [Accept] [Reject] [Try again]
```

The dollar figures are sample data.

- **Don't invent policy.** "Update the escalation steps" doesn't say what the new steps are. If the instruction lacks them, the AI should ask, in that same input: "What changed: the threshold, the approver, or the order?"
- **Group changes sensibly.** One suggestion per step or sentence, not per word. For a heavily rewritten paragraph, show before and after blocks, since word-level red/green becomes unreadable.
- **Flag meaning changes.** Mark edits that touch numbers, names, deadlines or words like "must" and "may". Leave these out of any "Accept all".
- **Keep drafts separate from the live SOP.** Readers see the published version until the lead resolves the suggestions and publishes.
- **Keep revert easy.** Offer Undo for each accept, plus version history for the whole session.
- **Handle stale text.** If someone edits a passage while its suggestion is pending, mark the suggestion out of date instead of applying it.

## What to leave out of v1

- The persistent right-hand panel and chat history
- A "Replace document" button
- A long menu of tone presets
- Cross-document updates

The panel would earn its place later if leads need back-and-forth, such as "which SOPs conflict with this one?" That is a question-and-answer job, separate from editing.

## What this costs

This is more work than B. Mapping suggestions onto a rich-text document, especially numbered lists and tables, is likely the hardest part. If you have to cut, drop the quick-edit presets and "Try again" before you drop per-change review. The "check this too" note can also wait, but then tell users that selection edits don't check the rest of the document.

## How to settle it between the designers

Prototype both and give a few ops leads the same SOP and the refund task. Plant one trap in the AI output, such as a silently removed exception, and put a second mention of the threshold in the FAQ. See who catches the removal, who updates the FAQ, and how long each takes to reach a version they'd publish. I'd expect B to feel quicker to start and A to do better on catching the removal, but that is a hypothesis to test.

I've assumed that leads edit directly and publish their own changes. If SOPs need a second approver, the tracked changes should carry through to that person's review.
