The shipped design is already sound: it's optional, shows what it reads, streams into an editable box, can be stopped or discarded, and never sends. I wouldn't add a chat panel, confidence score or "AI is thinking" animation to make it look more AI-native. Those add work for agents without helping them write a better reply. This version keeps the behavior and tightens the presentation.

## Draft reply: UX spec

**Entry**
- An optional secondary button, **Draft reply**, in the reply editor toolbar. A small AI icon is fine if your design system has one. Send stays the primary action.

**Context line** (above the box)
- `Using: Order #4821 · 3 thread messages`
- Style it as a quiet metadata row. The items are informational, so they shouldn't look like removable or clickable chips.

**States**

| State | In the editor | Controls and labels |
|---|---|---|
| Idle | Agent's own text, if any | **Draft reply** |
| Generating | Text streams into the editable box | **Stop**; tag `AI draft — review before sending` |
| Draft ready | Editable draft | **Shorter**, **Warmer**, **Discard**; same tag |
| Order service timeout | Draft from thread messages only | Banner: `Order details unavailable — draft uses thread messages only.` Context line: `Using: 3 thread messages` |

**Behavior**
- **Discard** restores what the agent had typed before clicking **Draft reply**, including after using **Shorter** or **Warmer**.
- **Shorter** and **Warmer** are one-tap adjustments.
- Sending is always manual. The AI never sends a message.

**Visual treatment**
- Group the context line, editor and draft controls so they read as one component.
- Keep the AI tag muted but legible, with a subtle cursor or edge accent during streaming only.

The one change in substance is the context line on timeout: it should drop the order number, so it never contradicts the banner. If your build already does that, this just documents it.

**For marketing:** "Modern here means fast, clear about what it read, and easy to overrule."

**To confirm with engineering:** what happens to partial text on **Stop** or a dropped stream? I'd keep it, with **Discard** still available.
