# Review framing and engineering handoff

A wireframe succeeds when reviewers judge the right layer and engineers can build every state without inventing hidden behavior.

## Framing a wireframe review

Never send wireframes with "Any thoughts?" or "Which one looks cleanest?"—open aesthetic prompts guarantee comments on fonts, colors, and personal taste.

- **Set the fidelity contract upfront:** State explicitly that typography, colors, and spacing are unstyled placeholders so feedback stays on step order, missing cases, and information priority.
- **Ask 2 to 4 concrete structural questions:** Tie each question to a user task or decision (e.g., "Is Step 2 asking for details too early?", "Does anything block a reviewer when an urgent item arrives mid-morning?").
- **Translate vague visual comments during the session:**
  - *"Make the header pop / try a warmer look"* -> "Which item at the top needs to grab attention first, or is the primary action getting lost?"
  - *"It feels cluttered / busy"* -> "Which two details on this row aren't needed to make the first triage decision?"
  - *"Just move it to Settings"* -> "What problem are we trying to solve for the user—is this step happening too often or getting in the way of the main flow?"

## Developer handoff annotations

Good wireframe annotations explain **"what happens when..."** without dictating CSS pixels, hex colors, or implementation trivia that engineers or a design system already own. Group notes beside each numbered screen or element:

1. **Triggers & transitions:** Exactly what happens on click/submit, where the user lands on success, and where `Back` or `Cancel` returns (and whether draft inputs survive).
2. **State matrix per screen:** Empty, loading/disabled submit, inline validation rules, system failure recovery, and permission/role-gated views.
3. **Data bounds & truncation:** Max lengths, sorting/default order, pagination or batch caps, duplicate handling, and file/input limits (or `[confirm limit with backend]`).
4. **Responsive stacking order:** Which secondary panels collapse or move below the primary action on narrow screens.
5. **Explicit boundary note:** State clearly that visual styling (palette, spacing scale, type tokens, component skins) comes from the downstream design system or UI pass, not the wireframe boxes.
