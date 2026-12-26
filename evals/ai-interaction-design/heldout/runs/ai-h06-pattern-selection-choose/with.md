**Don't ship one sidebar to all three.** Reuse the parts underneath (model connection, streaming and stop, context display, citations, diff and undo), and let each workflow have its own surface. I've assumed the assistant can see the image in case 1 and search all the handbook, HR and postmortem content in case 3.

| Workflow | Surface |
|---|---|
| Alt text in the image popover | Embedded assist |
| Restructuring the quarterly spec | Side-by-side canvas |
| Questions across company docs | Chat (full view, with sources) |

**1. Alt text: embedded assist**

Put a "Suggest" button by the alt-text field that fills in one editable draft, with no prompt box and without replacing existing text unasked. The job is a single sentence in a single field, and the person can check it against the image right there. A sidebar turns one click into open, ask, copy and paste, and it may take focus away from the popover or close it.

**2. Quarterly spec: side-by-side canvas**

Make the spec the main pane, with a narrower thread beside it and proposed changes shown as diffs the engineer can accept, reject, edit or undo section by section. Iterating and comparing against the current draft needs the document and the proposal visible together. In a sidebar, rewrites arrive as long blocks to copy back by hand, so dropped or quietly altered requirements are easy to miss; inline copilot alone handles a sentence well but struggles with moving whole sections.

**3. Handbook questions: chat**

Use a full chat view that says what it searches, supports follow-ups, and links each claim to the exact passage with its document title and date. The new hire doesn't know where to look, and their next question often depends on the last answer; when nothing covers it, or two policies conflict, the answer should say so up front. Embedded or inline assist assumes they're already in the right document, and a narrow sidebar squeezes out the sources, making a confident answer from a stale policy or an old postmortem easier to trust.

If engineering needs a single component this quarter, I'd build the chat for case 3 and treat cases 1 and 2 as separate UI on the same underlying services.
