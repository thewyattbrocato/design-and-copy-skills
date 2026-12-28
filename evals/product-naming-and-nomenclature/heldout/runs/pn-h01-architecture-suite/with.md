**Decision: Use a branded house — put all three modules under Harborline with plain functional modifiers, not standalone brand names.**

*Assumptions: All three modules ship inside the existing Harborline login to the same US mid-market HR and finance buyers (inferred from W-9 and multi-state tax filing), with no separate sales motion, regulatory isolation, or spin-off planned.*

### Why not standalone brands

All three modules serve the same buyer inside the same payroll and compliance workflow, and none trigger the reasons to split off a separate mark (different buyer group, independent budget/contract, incompatible risk profile, or standalone exit path). Giving them coined standalone names forces HR and finance buyers to learn three extra brands inside one platform, weakens trust transfer from Harborline's compliance reputation, and creates unnecessary naming and marketing overhead. Harborline carries the trust; plain modifiers clarify the job in one second.

---

### Module names

All three follow one structure — **`Harborline + [literal scope + workflow or tool noun]`** — keeping Harborline's calm, credible tone intact (skip nautical puns like *Anchor*, *Dock*, or *Manifest*, and skip suffix blends like *HarborTax* or *HarborPay*).

| Canonical display name | Short UI label | URL / API slug | Billing / invoice line | Watch-out / scope guardrail |
| --- | --- | --- | --- | --- |
| **Harborline Multi-State Tax Filing** | `Multi-State Tax Filing` | `multi-state-tax-filing` | `Harborline Multi-State Tax Filing` | Leaves "automated" out of the title (keep it in descriptive copy so the name stays durable and compact). Do not shorten to `Tax` or `Filings`, which over-broadens into federal/local or non-tax filings. |
| **Harborline Contractor Onboarding** | `Contractor Onboarding` | `contractor-onboarding` | `Harborline Contractor Onboarding (packets & W-9 collection)` | Slightly broader than today's scope — implies fuller onboarding beyond packets and W-9 collection. Keep scope explicit on invoices/sales sheets (or use **Harborline Contractor Onboarding Packets** if packets and W-9 will remain the permanent boundary). Never shorten to `Onboarding` (collides with employee onboarding) or `Contractors` (implies a directory or payout engine). |
| **Harborline Off-Cycle Bonus Calculator** | `Bonus Calculator` *(nested under off-cycle views only)* | `off-cycle-bonus-calculator` | `Harborline Off-Cycle Bonus Calculator` | Longer than its siblings and names a *tool* (`Calculator`) rather than a workflow noun (`Filing`, `Onboarding`) — deliberate so buyers do not mistake a calculation tool for a disbursement/payroll-run engine. On top-level navigation, keep `Off-Cycle` visible. |

*Inside each module, keep operational UI literal and unbranded in sentence case — e.g., tabs/actions like `States`, `Filings`, `Packets`, `W-9 status`, `Calculate bonus`, and `Reset`.*

*Quick cross-check on consistency:*
- **Casing:** Always `Harborline` (lowercase `l`), Title Case on module display names, sentence case on internal controls, lowercase kebab-case on URL/API slugs.
- **Form numbers:** Keeping `W-9` in the billing/scope line rather than the canonical module name prevents the name from going stale if you later add other contractor onboarding forms to the same packet workflow.

---

### Reusable naming rule (copy for your product team)

> **Harborline Module Naming Rule**
>
> 1. **Default format:** Name every new in-platform module `Harborline + [2–4 word plain functional noun]`. Use Title Case for the module name, lowercase kebab-case for URLs/API slugs, and literal sentence-case verbs/nouns for tabs, filters, buttons, and settings.
> 2. **Match scope honestly:** Name the workflow or artifact the buyer actually gets. Do not over-broaden a narrow tool to a generic noun (e.g., never call a calculator a "run" or "payout"), and omit temporary or marketing modifiers like *Automated*, *Smart*, *Pro*, *Plus*, years, or single form numbers unless that qualifier is the permanent product boundary.
> 3. **Keep tone credible:** No coined names, suffix blends, or nautical puns on modules, reports, or UI controls.
> 4. **When to break the rule (escalation gate):** Escalate a launch from a branded-house descriptor to an endorsed sub-brand (`[Name] by Harborline`) or standalone mark **only** if at least **two** of these apply:
>    - Different primary buyer (outside HR and finance)
>    - Separate buying budget, contract, or sales motion
>    - Divergent risk profile, brand tone, or regulatory isolation need
>    - Realistic spin-off or standalone sale path
>
>    *(If a future launch clears that gate, treat it as an external brand-naming project — run distinct-territory exploration, spoken/URL/crop and target-language checks, live domain/registry checks, and trademark counsel review before locking the name.)*
