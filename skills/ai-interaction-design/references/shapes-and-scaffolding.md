# Shapes, scope and prompt scaffolding

Load when deciding whether an AI feature belongs on the screen at all, picking between an embedded assist, an inline copilot, a side-by-side canvas and a chat panel, or designing the entry state and visible context controls. Scenarios below are invented starting examples.

## First check: should this be AI at all?

Before placing a prompt box on a screen, test whether a deterministic control already solves the job faster and more reliably. Skip AI—or keep it out of sight—when:

- The options are small and fixed (a short settings list, five known filters, a status switch).
- The person wants exact repeatability every time (tax math, permissions, billing totals).
- Typing a natural-language sentence takes longer than one click or a plain search box.

When a stakeholder asks to "add an AI chat" to a simple screen, name the faster direct control first and show where AI would actually earn its keep, if anywhere.

## Choose the interaction shape

Default to the lightest shape that fits the task. A chat panel is the last resort, not the default.

| Shape | How it appears | Fits when | Watch out for |
| --- | --- | --- | --- |
| Embedded quiet assist | Inside an existing control (auto-filled fields, suggested tags, extracted line items) with no prompt box | The job is predictable and repeats on every record | Silent fills that look like user-entered facts; mark suggestions clearly until confirmed |
| Inline copilot | Triggered on a selection, cursor or single field; proposes an edit or short answer right where the person works | Polishing text, explaining a formula, drafting a reply inside a live document | Popping up on every text highlight uninvited, or overwriting the selection without a preview |
| Side-by-side canvas | The document, code or plan takes the main area (roughly 65–75% starting split); a narrower conversation rail sits beside it | Iterating across several turns on one shared artifact | Letting the chat scroll bury the artifact, or making the person copy-paste updates from chat into the document |
| Scoped Q&A or chat | A dedicated thread with explicit source scope and structured answers | Open-ended questions across documents or records where follow-up turns are genuinely needed | Opening on a blank box with no scope statement, or dumping long unlinked essays |

A product can combine shapes—for example, embedded extraction on upload plus an inline copilot on the draft—as long as each surface has one obvious job.

## Entry state and scope framing

An empty text box that says "Ask me anything" forces the person to guess both the product's boundaries and how to phrase a useful request. Replace it with three pieces:

1. **One-line scope statement.** Name what the assistant can read and do, and one main boundary ("Searches this workspace's policy PDFs and drafts replies. Cannot approve exceptions or read private folders.").
2. **Concrete starter actions.** Offer two to four starting prompts tied to the current page, record or selection ("Compare refund rules in the two attached handbooks", "List open blockers from this week's notes"), not generic filler ("Summarize", "Brainstorm", "Help me").
3. **Editable before sending.** Clicking a starter either populates the composer so the person can adjust a date, audience or scope before running, or runs a clearly read-only lookup that is easy to refine.

Once a conversation starts, collapse the starter cards so they do not crowd the workspace, while keeping the scope indicator visible.

## Visible context controls

People cannot judge an AI answer if they do not know what the model actually read.

- **Show active context as inspectable chips** directly above or inside the composer: each attached file, selected passage, folder or filter appears with its name and a one-click remove control.
- **Show scope limits plainly.** If only the first part of a long document fits, if an attached file failed to parse, or if no documents are selected yet, state that next to the chips before the person submits—never silently drop sources.
- **Let the person narrow or widen scope** ("This document only", "Selected folder", "All workspace docs") in one control, and echo the exact scope used at the top of each answer so later readers know what the answer was grounded on.
- **Separate workspace data from general model knowledge.** If the answer falls back to general knowledge because no attached file matched, label that shift visibly rather than blending both into one authoritative paragraph.

## Restraint on lightweight helpers

Low-stakes inline helpers—such as single-line ghost text autocomplete with a faint `Tab` to accept and `Esc` to dismiss hint—succeed because they stay out of the way. Do not add confidence pills, source drawers, feedback modals or a sidebar chat to a helper whose mistake costs one backspace keystroke.
