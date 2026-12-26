**Ship A, plus one document-level instruction box that produces the same tracked changes. Don't ship B's chat panel or "Replace document" in v1.** I'm assuming leads know their procedure well, edits are usually partial, and a wrong step or threshold has real consequences.

## The tradeoffs

| What the ops lead needs | A: inline selection | B: chat and replace |
|---|---|---|
| Change one step | Fast and contained | Regenerates far more than needed |
| Change several places at once | Weak: the lead has to find and select each one | Strong: one sentence covers it |
| Know what changed | Visible in place | Compare about 1,200 words by eye |
| Keep one good edit, drop a bad one | Accept or reject each | All or nothing |
| Protect wording already agreed on | Text outside the selection is untouched | Any line can drift |

B's real risk is a quiet change, such as "within 24 hours" becoming "within 2 business days", or "must" becoming "should", in a section nobody asked about. A polished rewrite makes that easy to miss, and undo only helps once someone notices. Replacing the whole document can also disturb links, comments and formatting.

B does get something important right. "Update the refund escalation steps and tighten the intro" is a natural request, and it touches two places. Refund escalation may also be mentioned in an exceptions section or checklist the lead forgot about. A alone handles that badly.

## The combined design

- **Selection:** highlight text to get "Tighten", "Clarify steps" and a short instruction field.
- **Whole document:** an **Edit with AI** button (plus a keyboard shortcut) opens a one-line input. It closes after use, so there's no permanent panel.
- **One review mode:** both entry points produce red/green changes in the document.

```
Edit with AI: [ Refunds over $500 now go to the Finance lead. Tighten the intro. ]

3 proposed changes                    ‹ Prev  Next ›

Intro        [red/green diff]         Accept · Reject · Try again
Escalation   [red/green diff]         Accept · Reject · Try again
Exceptions   [red/green diff]         Accept · Reject · Try again
```

## Details that matter more than the A/B choice

- **Missing facts:** "update the refund escalation steps" doesn't say what changed. The AI should ask, not invent an approver, amount or deadline.
- **Scope:** show "Editing: selection" or "Editing: whole SOP". If a selection edit makes another section inconsistent, flag it and offer a change there.
- **High-stakes edits:** call out changed numbers, deadlines, roles and obligation words. Highlight them even when the surrounding edit looks like simple tightening.
- **Bulk accept:** leave out "Accept all" in v1, or show those flagged changes before allowing it.
- **Draft versus live:** Accept should change a draft. Publishing stays a separate step.
- **Stale suggestions:** if someone edits the underlying text before Accept, mark the suggestion out of date instead of applying it.
- **Stop and failure:** keep completed suggestions, and say clearly that the pass is incomplete so nobody assumes every mention was checked.

## What this costs

The document-level box is harder to build than either mockup suggests, because it has to locate the right passages and return targeted changes. It can also miss one, so list the sections it changed and don't imply it caught everything.

If v1 has to be cut, ship selection editing alone and add the document-level box next. That is less capable, but safer than whole-document replacement.

## Settling it with the designers

Give a few ops leads the same SOP and the two-part refund task in both prototypes. Plant one unrequested deadline change in each, and include one related mention outside the escalation section. See who catches the bad change, who finds the related mention and how long review takes. A chat panel earns another look if leads need back-and-forth, such as asking questions about the procedure before editing it.
