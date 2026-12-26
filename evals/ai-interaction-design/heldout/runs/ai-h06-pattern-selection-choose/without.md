**1. Alt text in the image popover: embedded assist**

Put a "Suggest" button on the alt-text field that fills in an editable draft from the image and its surrounding page context. The output is one sentence with one destination, so the user should accept or tweak it without leaving the popover. A sidebar makes them open a panel, explain which image they mean and copy the answer back, which is more work than typing it, and opening the panel may dismiss the popover.

**2. Four-page quarterly spec: side-by-side canvas**

Keep the current draft stable and show proposed rewrites beside it as section-level diffs the engineer can accept, reject or revise, with a prompt box for instructions and inline actions for small selection edits. This work is iterative and comparative, and restructuring needs a view of the whole document. In a chat sidebar, revisions pile up as long blocks in a narrow scroll, leaving the engineer to diff and paste by hand, with a real chance of silently dropping a requirement.

**3. Handbook, HR policies and postmortems: chat**

A new hire doesn't know where the answer lives or even the right terms, so open-ended questions and follow-ups are the point. Answers need to cite and link their sources, show policy dates, respect document permissions and say when nothing authoritative was found. Embedded or inline assist fails because it assumes the user is already in the relevant doc, and uncited chat risks a new hire acting on a superseded policy or treating a postmortem's account of what happened as current procedure.

**What to tell engineering:** reuse the layer underneath rather than the sidebar itself: model access, context and retrieval, permissions, streaming, feedback logging and evals. On top of that, build three thin surfaces. The sidebar component fits the third case, ideally with room to open full-width for reading sources.

The canvas is the most expensive of the three, mainly because of diffing and accept/reject state. If it can't all ship this quarter, I'd cut its scope (rewrite one selected section and show a before/after diff) before falling back to chat.
