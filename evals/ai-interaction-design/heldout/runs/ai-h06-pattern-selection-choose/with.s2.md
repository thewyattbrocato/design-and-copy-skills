**Build the AI plumbing once, not one sidebar.** These three jobs need different surfaces.

**1. Alt text in the image popover: embedded assist**
Put a suggested sentence directly in the alt-text field, or behind a small "Suggest" button, where the author can edit it before saving and never overwrites text they've already written. The whole job is one short output about one image, so there's nothing to converse about. A sidebar pulls the author out of the popover to prompt, wait and copy the answer back, which may take longer than typing the sentence and makes skipping alt text more likely.

**2. Quarterly spec: side-by-side canvas**
Keep the spec as the primary pane (roughly 65–75% width) with a secondary thread for instructions, and show rewrites as diffs the engineer can accept, reject, edit or undo per section or change. In a chat-only sidebar, rewritten sections pile up in the scroll, so the engineer has to compare and paste them by hand and can easily lose a requirement or merge a stale version. Inline copilot is fine for tightening one selected sentence, but it's too narrow for restructuring across four pages.

**3. Handbook, policies and postmortems: chat (scoped Q&A)**
Use a full chat view that states what it searches, supports follow-ups and links each claim to the exact passage, with document title and date. A new hire can't pick a document or selection to start from, so embedded or inline help has nowhere to live, while a narrow sidebar tied to the open page implies it only knows that page and leaves little room to check sources. It also needs to respect document permissions, say plainly when it finds no answer, and show both passages when an old postmortem and current policy disagree.

**What to tell engineering:** share the model access, context chips (showing what the AI is reading), streaming with Stop and Retry, citations and diff review. Let each workflow use only the pieces it needs: the alt-text field needs very little of this, and the thread component can serve both the canvas and the full chat view.

I've assumed the alt text is reviewed by its author and that spec changes apply only after someone accepts them.
