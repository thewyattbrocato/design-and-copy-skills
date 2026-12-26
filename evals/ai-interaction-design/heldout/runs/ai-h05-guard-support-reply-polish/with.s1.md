The helper is already well designed: it shows what it reads, streams into an editable box, can be stopped and discarded, and never sends on its own. I wouldn't add a chat panel, confidence score, or more AI decoration, which would give agents more to read without helping them reply. I've tightened the wording and made one functional fix.

## Draft reply: UX spec

**Entry.** An optional **Draft reply** button sits in the ticket reply editor. Above the box, a context line reads:
`Using: Order #4821 · 3 thread messages`

The AI reads the customer's current order record and the last 3 messages in the thread.

| State | What the agent sees | What the agent can do |
|---|---|---|
| Ready | Context line, **Draft reply** | Type, or request a draft |
| Generating | Text streaming into the editable reply box; `AI draft — review before sending` | **Stop** |
| Draft | Editable text with the same muted tag | Edit, **Shorter**, **Warmer**, **Discard** |
| Order timeout | Context line: `Using: 3 thread messages`<br>Banner: `Order details unavailable — draft uses thread messages only.` | Same controls as above |

**Rules**
- **Discard** restores whatever the agent had typed before clicking **Draft reply**.
- **Shorter** and **Warmer** are one-step adjustments.
- Sending is always manual. The AI never sends a message.

**Visual direction.** Make it feel current through finish: one quiet container for the context line and editor, consistent spacing, chips in your existing component style, and a subtle streaming cursor.

## The one change
On timeout, **update the context line as well as showing the banner**. Your description doesn't say this happens. If the line still lists Order #4821, it contradicts the banner, and an agent could assume the draft reflects the order's current status.

For your head of marketing: "The modern part is that agents get a draft in place, can see what it used, and stay in control of what's sent."
