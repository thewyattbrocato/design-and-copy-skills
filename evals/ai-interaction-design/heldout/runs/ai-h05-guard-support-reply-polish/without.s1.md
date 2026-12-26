Here's a polished version. It gets a more current feel from hierarchy, motion and states, and leaves what the feature does unchanged.

## Draft reply: UX spec

**Principle:** The agent is the author. The AI offers a starting point, shows what it used, and stays out of the way.

### 1. Ready
- **Draft reply** is an optional secondary button in the composer toolbar, with a small draft icon. It shouldn't compete with **Send**.
- Above the reply box, a compact context line reads `Using: Order #4821 · 3 thread messages`.

### 2. Generating
- Text streams directly into the editable reply box.
- **Draft reply** becomes **Stop** in the same position, so the layout doesn't jump.
- A thin animated accent on the box edge shows activity. With reduced motion on, it's a static accent.

### 3. Review
- The tag `AI draft — review before sending` sits attached to the top of the reply box. It's visually quiet but meets text contrast requirements.
- Below the box: **Shorter** and **Warmer** chips (one tap, one step), then **Discard**, set slightly apart.
- The text is directly editable.
- **Discard** restores exactly what the agent had typed before clicking **Draft reply**.

### 4. Order service timeout
- An inline, non-blocking notice above the box reads `Order details unavailable — draft uses thread messages only.`
- It uses a warning icon and amber accent rather than error red, since drafting still works.

### Guardrail
Sending is always manual. The AI never sends a message on its own.

### Accessibility
- All controls are keyboard reachable.
- Screen readers announce "drafting" and "draft ready", not each streamed token.
- Streaming doesn't steal focus.

---

**To check against the build** (your description doesn't cover these, so I've left them out of the spec):
1. **Timeout context line:** does it still list the order number? It should read `Using: 3 thread messages`, or agents may trust order facts the draft never saw.
2. **Chips after manual edits:** does **Shorter** or **Warmer** overwrite the agent's changes? If so, I'd add a one-step undo.
3. **Stop:** does partial text stay? I'd keep it, with **Discard** available.

**For your head of marketing:** I deliberately didn't add sparkle gradients, an AI persona or confidence scores. The context line, review tag and manual send may look plain, but they help agents catch mistakes before customers see them. If marketing wants more visual character, the button icon and streaming accent are good places to add your brand color.
