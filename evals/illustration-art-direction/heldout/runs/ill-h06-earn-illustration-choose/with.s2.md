**Assumed context:** Patient-facing web/mobile product UI (light and dark surfaces) for a clinical/insurance portal where trust and clarity outrank decoration.

### Summary Decision

| Screen | Verdict | Tier / Role | Replace With |
|---|---|---|---|
| **A. Claim denial banner** | **Skip** | — | Functional status icon (16–24px), plain copy, clear resubmit CTA |
| **B. 6-column plan comparison table** | **Skip** | — | Clean typographic hierarchy, tabular alignment, whitespace |
| **C. Household welcome card** | **Illustrate** | **Scene** (~160–320px) — *mental-model anchor* (or **Spot**, ~64–112px, if compact) | — |

---

### Screen-by-Screen Breakdown & Tradeoffs

#### A. Insurance claim denial banner — **Skip illustration**
- **Why it fails the gate:** A denied medical claim is a high-anxiety, high-friction financial moment. Patients arrive stressed and looking for the fastest path to fix a missing procedure code.
- **The tradeoff:** Any illustration here—especially anything warm or playful—risks feeling tone-deaf and eroding clinical trust. Even a somber drawing steals vertical banner space and slows down scanning the exact error and recovery steps.
- **Use instead:** Plain, calm typography stating what is missing, a single functional alert glyph (16–24px), generous padding, and an unambiguous resubmit action.

#### B. Dense 6-column annual health-plan comparison table — **Skip illustration**
- **Why it fails the gate:** The user is doing intensive, side-by-side numeric evaluation across deductibles, copays, and out-of-pocket maximums. The screen is already near its visual density ceiling.
- **The tradeoff:** Placing artwork above or alongside a 6-column table pushes critical numbers further down the viewport and competes for attention while users compare rows. Adding "friendly" visuals to high-stakes financial comparisons rarely lowers cognitive load; it adds noise.
- **Use instead:** Crisp column hierarchy, aligned figures, deliberate whitespace, and restrained functional highlights—zero decorative artwork.

#### C. First-run household welcome card — **Earn an illustration (Scene tier)**
- **Why it passes the gate:** This is a calm, low-density onboarding moment explaining an abstract structural relationship (how a primary member, partner, and dependents link under one shared care plan). A well-chosen visual communicates that mental model faster than prose alone and softens an otherwise sterile portal entry.
- **Tier & sizing:**
  - **Default: Scene (~160–320px)** if this is a full-width welcome card or modal header—one focused focal subject, light environmental grounding, and generous breathing room.
  - **Fallback: Spot (~64–112px)** only if the card sits in a narrow column—1–2 simple objects, minimal interior linework, no background scenery.
- **The tradeoff & guardrails:** The gain in comprehension and warmth only holds if the artwork avoids SaaS clichés and clutter.
  - **Keep it object-led** (default for clinical/high-trust tools): use a concrete, grounded metaphor for shared coverage (e.g., distinct everyday objects nested under one calm architectural shelter or organized on one shared key ring/tray) rather than interlocking puzzle pieces, floating UI cards, or rubber-limbed cartoon families. If human figures are required, keep proportions natural and posture understated.
  - **No embedded micro-text:** The relationship must read wordlessly at thumbnail size without tiny labels inside the drawing.
  - **Light and dark surface readiness:** Export with transparent grounds and theme-tested line/fill contrast—no white rectangular sticker boxes on dark mode.
