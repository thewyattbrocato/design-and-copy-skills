**Ship A for v1, and take one thing from B:** an instruction box that works on the whole document but returns its edits as tracked changes in the page. No chat panel and no "Replace document".

The deciding factor is that maintaining an SOP mostly means changing a few things while guaranteeing everything else stays put.

| For an ops lead | A: inline selection | B: chat rewrite |
|---|---|---|
| Checking what changed | Changes appear in context | Compare two 1,200-word versions from memory |
| Unrequested changes | Limited to the selection | A threshold, exception or "must" can quietly change |
| Partly good output | Keep the good, reject the rest | Take it all or ask again |
| Links, comments, tables, embeds | Untouched outside the edit | Easily lost on replacement |
| Edits spanning sections | **Weak:** you have to find every spot | **Strong:** one request covers them |
| Vague intent ("make this clearer") | Needs you to pick a target | Easy to express |

**Where A falls short.** "Update the refund escalation steps" may also affect the intro, a role table and a troubleshooting note further down. With selection only, the lead fixes the steps, misses the table, and publishes an SOP that contradicts itself. B handles the request better, but its review step makes mistakes hard to catch.

**The combined design**

1. **Select text:** a small toolbar offers two or three quick edits and a short instruction field.
2. **Nothing selected:** an "Edit with AI" button or shortcut opens a one-line input over the document.
3. **Both produce the same review state:** red/green changes in place, with Accept, Reject and Try again on each.
4. **For multiple changes:** a slim bar shows "4 changes in 3 sections · Previous / Next · Accept all · Reject all". It disappears when review ends.

That is one review model with two ways in, and no permanent panel.

**Details that matter more than the entry point**

- **Don't let it invent policy.** "Update the refund escalation steps" doesn't say what the new steps are. The AI should ask, or leave a visible placeholder, rather than write a plausible approver or dollar limit.
- **Group dependent changes.** If the escalation owner changes in two places, accept or reject them together, or warn when they're split.
- **Diff by step or sentence.** Word-level red/green confetti is unreadable in numbered procedures.
- **Flag high-risk edits.** Call out changes to numbers, deadlines, roles and words like "must" or "may".
- **Show possible knock-on spots.** "The role table also mentions Tier 2" is useful even if the AI proposes no edit there.
- **Keep proposals out of the published SOP** until accepted and published. Undo should work after Accept all, backed by version history.
- **Handle concurrent edits.** If someone changes the text under a pending suggestion, mark it stale instead of applying it.

**Cut from v1:** chat history, streaming a full rewrite, a large preset menu and edits across multiple SOPs.

**What to tell Designer B:** the natural-language, whole-document request is right. The chat transcript as the place to review it is the problem. A panel may earn its place later for questions like "does this conflict with our chargeback policy?"

**How to settle it with evidence.** Give a handful of ops leads the same SOP and a change that touches three places, and try both prototypes. Plant one unrequested change, such as an altered refund limit. Measure whether they catch it, whether all three places get updated, and time to a publishable draft. My prediction is that B feels faster and misses the planted change more often. If the combined design still misses the third location, improve the whole-document path before launch.
