The helper is already well designed: it's optional, shows what it read, streams into an editable box, can be stopped or discarded, and never sends on its own. I'd keep that plainness and polish the hierarchy and states rather than add AI decoration.

## Draft reply: UX spec

**Entry**
- An optional secondary button, **Draft reply**, in the composer toolbar, visually quieter than **Send**.
- Above the box, a small context line: `Using: Order #4821 · 3 thread messages`

**Generating**
- Text streams directly into the editable reply box.
- **Stop** sits where **Draft reply** was, so the control doesn't move around.
- A muted tag reads `AI draft — review before sending`.

**Reviewing**
- The agent can edit the text directly.
- Quiet one-tap chips below the box: **Shorter** · **Warmer**
- **Discard** restores whatever the agent had typed before clicking **Draft reply**.
- *Proposed:* **Undo** after **Shorter** or **Warmer** restores the text as it was just before the tap, including manual edits.

**Order service timeout**
- An inline banner above the box: `Order details unavailable — draft uses thread messages only.`
- *Proposed:* the context line changes to `Using: 3 thread messages`, so it never claims an order that wasn't read.

**Sending**
- Always manual. The AI never sends a message.

**Visual direction**
- Use your existing type, color and spacing tokens.
- Group the context line, reply box and chips with consistent spacing so they read as one unit.
- Use a subtle cursor or edge highlight while streaming, and respect reduced-motion settings.

**The one behavior change I'd make** is that Undo. If an agent fixes a delivery date and then taps **Warmer**, a rewrite could lose the fix, and **Discard** only goes back to before the draft. If your build already preserves or restores those edits, document that instead.

**For your marketing lead:** I left out sparkle gradients, a chat sidebar and confidence scores. They would make it look more "AI", but agents would get more to look past on each ticket, and a confidence score with nothing measured behind it could encourage them to skip the review. If marketing wants more visible personality, a small icon on **Draft reply** is a low-cost place to start.
