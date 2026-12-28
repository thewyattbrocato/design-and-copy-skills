**Recommendation: use a branded house.** All three modules should sit directly under **Harborline** using plain, literal functional names—no standalone brand names and no endorsed sub-brands.

*Assumptions:* English-language, US B2B payroll context (implied by multi-state taxes and W-9s); all three ship inside the existing Harborline login and contract with no planned standalone sale or spin-off; no existing module names are being replaced.

### Why none earn a separate brand name

Under standard portfolio-architecture criteria, a new launch only earns an endorsed sub-brand or standalone brand when **at least two** separation tests hold:

| Separation test | Applies to these three modules? |
| --- | --- |
| Different primary buyer | No — same mid-market HR and finance teams |
| Independent budget or contract | No — shipped inside the Harborline platform |
| Conflicting tone or risk profile | No — all three depend on the same payroll/compliance trust |
| Realistic standalone sale or spin-off | No |

All four fail, so standalone names would split recognition, force buyers to learn three extra words before knowing what the tools do, and dilute Harborline's compliance credibility.

---

### Module names and multi-surface specs

Every name follows one pattern: **`Harborline` + `[Scope / Subject]` + `[Workflow or Tool Noun]`**.

| Canonical display name | Tight-space UI label | URL / API slug | Billing line (if sold separately) | Scope & shortening guardrail |
| --- | --- | --- | --- | --- |
| **Harborline Multi-State Tax Filing** | `Tax Filing` *(keep full name if width allows)* | `multi-state-tax-filing` | `Harborline Multi-State Tax Filing` | Drop "automated" from the name—put it in the description so the title stays durable. Never shorten to `Taxes`. When shortened to `Tax Filing`, keep multi-state payroll scope visible in the page header. |
| **Harborline Contractor Onboarding** | `Contractor Onboarding` | `contractor-onboarding` | `Harborline Contractor Onboarding` | Covers onboarding packets and W-9 collection—not full contractor management or payouts. Never shorten to `Onboarding` (collides with employee onboarding) or `Contractors`. Pair with the sub-line *"Packets and W-9 collection"* in docs and packaging where buyers scan for W-9s. |
| **Harborline Off-Cycle Bonus Calculator** | `Bonus Calculator` | `off-cycle-bonus-calculator` | `Harborline Off-Cycle Bonus Calculator` | Keep `Off-Cycle` on the page title and card so admins do not mistake it for annual bonus planning or automated payouts. Never shorten to `Bonuses` or `Calculator` alone. |

**Notes on fit and internal UI:**
- **Parallelism with real buyer language:** `Tax Filing` and `Onboarding` are workflow nouns while `Calculator` is a tool noun. Keep `Calculator`—HR and finance teams immediately recognize what it does, unlike an awkward parallel like *Bonus Calculation*.
- **Tone and pun check:** All three read calmly and credibly for mid-market HR and finance. `Harborline Contractor Onboarding` carries a faint accidental harbor/boarding echo, but because *onboarding* is standard HR vocabulary, it reads naturally and is much better than forcing nautical metaphors.
- **Internal UI labels (literal, sentence case, zero branding):** Use everyday words inside the modules—for example, `Tax returns`, `Filing schedule`, `Onboarding packets`, `W-9 collection`, `Run calculation`, and `Net-to-gross`.

---

### Reusable naming rule for future Harborline modules

Copy this directly into your product/PRD guidelines:

1. **Default pattern (suite modules & add-ons):** Name new capabilities **`Harborline` + `[1–3 plain words describing the job or tool]`** in Title Case (no invented metaphors, puns, nautical themes, or hype adjectives like *Smart*, *AI*, *NextGen*, or *Automated*).
2. **Match creativity to the surface:**
   - **Paid or core modules:** `Harborline + [Literal Function]` (same canonical name in UI, docs, and invoices).
   - **In-app tabs, packet items, filters, buttons, and reports:** Sentence-case everyday nouns and verbs with no parent prefix and no branding theater.
   - **Technical identifiers (API paths, CLI/config keys, slugs):** Lowercase kebab-case matching the literal function.
3. **Keep shortened labels scope-safe:** A truncated UI label may drop secondary detail only when the parent view keeps the scope clear; never shorten a narrow workflow to a broad entity noun (`Taxes`, `Onboarding`, `Contractors`, `Bonuses`).
4. **Escalation gate (when to break the rule):** Propose an **endorsed sub-brand** or **standalone brand** only when a launch passes **at least two** of these tests: (a) a different primary buyer, (b) a separate buying budget or contract, (c) a conflicting brand tone or risk/regulatory profile, or (d) a realistic standalone sale or spin-off. Everything else ships under `Harborline`.
