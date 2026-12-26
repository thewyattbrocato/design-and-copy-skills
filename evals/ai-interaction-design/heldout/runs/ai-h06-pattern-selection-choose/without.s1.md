| Workflow | Surface |
|---|---|
| 1. Alt text in image popover | **Embedded assist** |
| 2. Quarterly spec restructuring | **Side-by-side canvas** |
| 3. Handbook, policy and postmortem questions | **Chat** |

**1. Alt text: embedded assist.** A "Suggest" button fills the alt-text field with an editable draft, using the image and surrounding page as context, so the user accepts, tweaks or ignores it without leaving the popover. A chat sidebar turns a one-sentence task into opening a panel, saying which image you mean, then copying the answer back, so many people will likely skip alt text altogether.

**2. Spec: side-by-side canvas.** Keep the current draft stable while proposed rewrites appear beside it as section-level diffs that the engineer can edit, accept or reject. A chat sidebar buries revisions in a scrolling transcript, leaving the engineer to compare and paste by hand and risking a silently dropped requirement. Inline copilot is fine for tightening one sentence, but it's too narrow for moving sections across four pages.

**3. Company knowledge: chat.** The new hire doesn't know where the answer lives or even the right terms, so they need to ask in plain language, get an answer with links to the source passages, and follow up. Embedded assist or inline copilot assumes they're already in the right doc, and uncited chat is risky because they can't tell current HR policy from an old postmortem's recommendation.

**What to tell engineering:** reuse the layer underneath, not the sidebar. Model access, permission-aware retrieval, citations, streaming, diffing and feedback logging can be shared, with a thin UI for each surface. Permissions matter especially for workflow 3, since answers must not expose HR material or incident details the person couldn't open directly.

If this quarter's capacity only allows one new chat UI, spend it on workflow 3. Alt text needs only a button in the existing popover, but the canvas is likely the largest build, so scope it early. A first version could be section-by-section "propose rewrite" with accept/reject.

Inline copilot isn't the primary choice for any of these three. It suits in-flow writing, such as completing or rephrasing text as someone types, so don't build it just to fill out the set.
