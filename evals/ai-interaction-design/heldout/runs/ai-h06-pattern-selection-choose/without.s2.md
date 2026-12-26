| Workflow | Surface |
|---|---|
| Alt text | Embedded assist |
| Quarterly spec | Side-by-side canvas |
| Handbook and postmortem questions | Chat |

**1. Alt text: embedded assist.** Put a "Suggest" button on the alt-text field that fills in an editable sentence based on the image and its surrounding text, with the user accepting it by saving. A sidebar turns a few-second task into opening a panel, explaining which image you mean, and copying the answer back. It may also compete with the popover for focus and dismiss it.

**2. Quarterly spec: side-by-side canvas.** The engineer needs the current draft and a proposed revision visible together, with section-level diffs, accept/reject controls and room to iterate on instructions. In a sidebar, rewrites arrive as long blocks in a narrow column, so the engineer compares them by eye and pastes them in by hand, risking silently dropped requirements. Inline copilot alone works for tightening a sentence but not for restructuring across 4 pages, so offer it only as a secondary action inside the canvas.

**3. Handbook and postmortems: chat.** The new hire doesn't know where the answer lives and will need follow-ups, so give them a full-width conversation with cited passages they can open beside it, limited to documents they're allowed to see. Embedded or inline assist assumes they're already in the right document, and a cramped sidebar makes it hard to check sources, which matters when a superseded policy or an old postmortem can read like current guidance.

**What to tell engineering:** build one reusable AI *layer* (model access, retrieval, permissions, citations, logging, feedback) with three front ends, rather than one reusable sidebar. A chat component can still be shared between workflow 3 and the canvas's instruction panel.

If this quarter only allows part of that, I'd ship the alt-text button and the handbook chat first, since I expect both to be much less work than the canvas. Ask engineering to confirm that, especially if your editor has no diff or suggestion support today.
