**Ship A for v1, and take one thing from B: the ability to ask for a change without selecting text first.** Its results should appear as the same tracked changes in the document, with no chat panel and no "Replace document". I'm assuming frontline staff act on these SOPs, so a wrong threshold or a dropped step has real consequences.

**The tradeoffs for an ops lead**

| What matters | A: inline selection | B: chat rewrite and replace |
|---|---|---|
| Checking the result | Reads only what changed | Has to compare two 1,200-word versions from memory |
| Unrequested changes | Limited to the selection | Can alter a refund limit, soften a "must" or drop an exception unnoticed |
| Partly good output | Keeps the good edits | All or nothing |
| Changes in several places | **Weak:** must find each one | **Strong:** one request |
| Finding related mentions | **Weak:** the intro or an appendix can go stale | Better, though not guaranteed |
| Links, tables, comments | Mostly untouched | At risk when the whole document is replaced |

B's real advantage is that people think "update the escalation process", not "edit paragraph 7". Its problem is the apply step. Undo doesn't fix it, because the lead first has to notice something is wrong.

**The combined design**

- **With a selection:** a small menu offers "Tighten", "Make into steps" and a short instruction field.
- **Without a selection:** one "Suggest edits" command takes something like "update the refund escalation steps and tighten the intro".
- **One review surface for both:**

```
3 suggested changes · Intro, §4, §7          ‹ Prev  Next ›

§4 Refund escalation
  Escalate to the [-shift lead-] {+duty manager+} within
  [-24-] {+4+} hours.
                              Accept · Reject · Try again
```

**Details that decide whether A works**

- **Missing facts:** "update the refund escalation steps" doesn't say what the new steps are. The AI should ask, or leave a visible placeholder, and never invent an owner, limit or deadline. This applies to B too.
- **Scope:** if a selection edit implies a change elsewhere, say "§7 also mentions the 24-hour window" and offer it as a separate suggestion.
- **Linked changes:** renumbered steps and their cross-references should be accepted or rejected together.
- **High-risk edits:** flag changes to numbers, roles, deadlines and words like "must" or "may". Keep them out of any one-click "Accept all".
- **Diff legibility:** use strikethrough and underline as well as red and green. Show heavily rewritten steps as whole before/after blocks, since word-level diffs become confetti.
- **Live document:** suggestions stay in a draft until accepted and published. If a colleague edits the same passage meanwhile, mark the suggestion out of date instead of applying it.

**What I'd leave out of v1:** the chat panel, multi-turn history and pulling in other documents. Add a panel later if leads need to ask questions across SOPs; even then, its edits should land as tracked changes.

**How to settle it with Designer B:** give a few ops leads the same update in both prototypes, and plant one unrequested change in each, such as an altered refund limit. Measure whether they catch it, whether they miss a related section, and how long it takes to publish. I expect A to do better on catching the change. The related-section result is where B could win, and it would tell you how much the no-selection command matters.
