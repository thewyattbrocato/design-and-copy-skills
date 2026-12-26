The "AI-native" feel here can come from presentation: make the context, the generation state and the agent's control easy to see. This spec changes the look and leaves behavior as you described it.

## Draft reply: UX spec

**Principle:** The agent is the author. The AI offers a starting point, shows what it used, and never sends.

| State | What the agent sees | Actions |
|---|---|---|
| **Ready** | A compact **✦ Draft reply** button in the editor toolbar. Above the box, context shown as a quiet chip row: `Using: Order #4821 · 3 thread messages` | Draft reply, or type as usual |
| **Generating** | Text streams into the editable box, with a soft accent edge on the box while it does. The muted tag reads `AI draft — review before sending` | Stop |
| **Draft ready** | The accent edge fades and the tag stays. Adjustment chips sit directly under the text | Edit, **Shorter**, **Warmer**, Discard, Send (manual) |
| **Order unavailable** | An inline amber notice next to the context row: `Order details unavailable — draft uses thread messages only.` | Same as above |

**Behavior**
- Drafting is optional and uses the current order record and the last 3 thread messages.
- **Discard** restores whatever the agent had typed before clicking Draft reply.
- **Shorter** and **Warmer** are one-step adjustments.
- Sending is always manual.

**Visual direction**
- Use one accent color, only for AI elements (button icon, streaming edge, tag icon).
- Put **Stop** where **Draft reply** was, so the control doesn't jump around.
- Keep motion to the streaming text and the edge fade, and respect reduced-motion settings.
- Pair color with text or an icon so no state depends on color alone.

## To confirm with engineering
Your description doesn't cover these:
1. When the order service times out, does the `Using:` line drop the order number? It should, or it contradicts the banner.
2. After **Stop**, does the partial text stay, and are Discard and the chips available?
3. Is **Send** enabled while text is still streaming?
4. After an agent edits a draft, does **Shorter** or **Warmer** keep those edits or overwrite them?

## For your marketing lead
I left out confidence scores, "thinking" animations, "personalized insights" labels and auto-suggested sends. They look AI-forward, but they would suggest capabilities the helper doesn't have or weaken the agent's review step. If marketing wants something visibly new, that's a feature request to scope separately, not a spec polish.
