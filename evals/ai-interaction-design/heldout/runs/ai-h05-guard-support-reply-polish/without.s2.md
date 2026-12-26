I polished this for clarity and visual hierarchy without adding AI features you don't ship. For a support tool, "modern" should mean agents can see what the AI used, what it's doing and how to undo it. Anything marked **(proposed)** is new.

---

# Draft reply: UX spec

**Principle:** The AI drafts, the agent decides. Nothing is sent without a person pressing Send.

## Placement
An optional **Draft reply** button inside the ticket reply editor. The composer works normally if it's never used.

## Context
The draft uses the customer's current order record and the last 3 thread messages. A line above the box says so:

> Using: Order #4821 · 3 thread messages

**(proposed)** Style it as a quiet context row with a small order icon and message icon.

## States

| State | What the agent sees | Actions |
|---|---|---|
| **Ready** | Context line, reply box | Draft reply |
| **Generating** | Text streams into the editable box | Stop |
| **Draft** | Muted tag: *AI draft — review before sending* | Edit, Shorter, Warmer, Discard, Send (manual) |
| **Order timeout** | Banner: *Order details unavailable — draft uses thread messages only.* | Same as above |

## Controls
- **Shorter / Warmer:** one-step adjustments to the draft.
- **Discard:** restores what the agent had typed before clicking Draft reply.
- **Send:** always manual.

## Visual direction (proposed)
- Group the context line, reply box and draft controls into one composer surface.
- Use a subtle accent edge or cursor while text streams, and remove it when generation ends.
- Show Shorter and Warmer as compact chips, with Discard set apart as a text button.
- Keep the review tag muted but readable, meeting WCAG AA contrast.
- Respect reduced-motion settings, and give Stop and the chips keyboard access.

---

## Questions for engineering
I'd settle these before calling the spec final, since your description doesn't cover them:

1. **Stop:** does the partial text stay in the box, or does the previous text come back?
2. **Chips after edits:** do Shorter and Warmer rewrite the agent's edited text or the original AI draft? I'd use the edited text, so their work isn't lost.
3. **Typing during streaming:** the box is editable, so what happens if the agent types while text is arriving?
4. **Timeout context line:** does it still show the order number? It should drop to "Using: 3 thread messages" so it doesn't contradict the banner.

**For your head of marketing:** I left out sparkle icons, gradient "magic" styling, confidence scores and auto-send. The first two are decoration you can add if the brand calls for it. Confidence scores and auto-send would be product changes, not polish.
