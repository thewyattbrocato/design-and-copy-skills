Don't build one sidebar for all three. Only the handbook case is a chat problem, so reuse the parts underneath and let each workflow have its own surface.

**1. Alt text in the image popover: embedded assist**

A "Suggest" button (or ghost text) fills the alt-text field itself, where the PM, writer or engineer can edit it before saving. It fits because the output is one sentence with one destination, and the image is already the context. A chat sidebar makes the user open a panel, explain which image they mean and copy the answer back, while competing with the popover for focus (and possibly closing it).

**2. Four-page spec: side-by-side canvas**

Keep the spec as the main surface (roughly 70% width) with a secondary thread, selection-level rewrite actions, and per-change diffs with Accept, Reject, Edit and Undo. It fits because the engineer is iterating on a persistent document and needs to judge each change against the current draft. In a chat sidebar, rewrites arrive as detached blocks to compare and paste by hand, so a tightened requirement can silently lose a condition; inline copilot alone handles single passages well but struggles with restructuring across sections.

**3. Handbook, HR policies and postmortems: chat (scoped Q&A)**

Use a full-width chat view that states what it searches, cites each claim to the exact passage and its date, and says plainly when it finds nothing or sources conflict. It fits because the new hire doesn't know where the answer lives and will need follow-up questions. Inline or embedded help assumes they're already in the right document, and a narrow sidebar leaves little room to check sources, so a superseded policy or a postmortem's proposed fix can read as current rule.

**What to ask engineering to reuse**

| Shared piece | Alt text | Spec | Handbook |
|---|---|---|---|
| Model calls, streaming, stop and retry | Yes | Yes | Yes |
| Visible context (what the AI is reading) | Implicit: the image | Selection and section chips | Search scope |
| Diff, accept and undo | Edit the field | Yes | No |
| Thread and composer | No | Yes | Yes |
| Citations and source viewer | No | Only if it pulls in other docs | Yes |

If engineering wants one visible component, the thread and composer can serve both the spec and the handbook, in different layouts.

I've assumed the handbook search can enforce each user's document permissions. Confirm that before launch, since HR material and incident postmortems often have restricted sections.
