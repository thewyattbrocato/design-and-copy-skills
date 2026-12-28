**Architecture call: Keep all three modules under Harborline (branded house).** None deserve a standalone brand name.

*Assumption: US-market English only (implied by multi-state tax filing and W-9 collection), and all three modules ship inside the existing Harborline login and contract.*

Because these modules serve the same mid-market HR and finance buyer inside one platform and share the same compliance trust bar, standalone brands would split recognition, slow invoice approval and onboarding, and add maintenance overhead without serving a separate audience. Plain functional modifiers under `Harborline` make each job obvious in one glance.

## Recommended Module Names

| Canonical display name | In-app label (signed in) | Technical slug | Subtitle / invoice line | Scope & watch-out |
| --- | --- | --- | --- | --- |
| **Harborline Multi-State Tax Filing** | `Multi-State Tax Filing` | `multi-state-tax-filing` | Automated multi-state tax filing | Omit *Automated* from the title so it stays crisp as automation becomes baseline. Do not clip to `Tax Filing`, which implies federal or local coverage. |
| **Harborline Contractor Onboarding** | `Contractor Onboarding` | `contractor-onboarding` | Contractor onboarding packets with W-9 collection | Keep *W-9* in the subtitle/invoice line so the title stays parallel and clean. Do not clip to `Contractors` or `Onboarding` (blurs with employee onboarding or implies payouts). |
| **Harborline Off-Cycle Bonus Calculator** | `Off-Cycle Bonus Calculator` | `off-cycle-bonus-calculator` | Off-cycle bonus calculator | Longest in-app label (26 chars) and the one tool noun alongside two process nouns; keeping *Calculator* beats awkward alternatives like *Bonus Calculation*. Use `Bonus Calculator` only inside an off-cycle context; avoid bare `Bonuses` or `Calculator`. |

**Quick checks on the set**
- **Clarity & tone:** Plain HR/finance vocabulary with zero coined words or forced maritime puns (*Anchor*, *Beacon*, *Manifest*). The slight nautical echo in *Onboarding* stays subtle because it is standard HR terminology.
- **Parallelism:** Every canonical name follows `Harborline + [Scope/Subject] + [Literal Job Noun]`, with exact workflow boundaries carried in the subtitle rather than invented inside the title.
- **Scope discipline:** None of the three names imply adjacent features not stated in the brief (such as federal/local tax filing, contractor payouts, year-end tax forms, or automated bonus disbursement).

## Reusable Naming Rule for Future Modules

Copy this into your product or launch wiki:

> **Harborline Module Naming Rule**
>
> 1. **Default pattern:** Ship every in-platform module as **`Harborline + [2–4 word literal functional noun]`** in Title Case. Skip coined names, puns, marketing adjectives (*Automated*, *Smart*, *Pro*, *Plus*), and calendar years. Put form numbers and exact scope details in the subtitle and invoice line.
> 2. **In-app UI:** Drop `Harborline` inside the logged-in product. Shorten tab labels only if they keep full workflow scope—never clip a specific workflow down to a generic noun (`Tax Filing`, `Onboarding`, `Contractors`, `Bonuses`). Keep tabs, filters, buttons, and settings literal and unbranded in sentence case.
> 3. **Exception bar (when to leave Harborline):** Propose an endorsed sub-brand (*Name by Harborline*) or a standalone brand only when **at least two** of these hold:
>    - a different primary buyer (not mid-market HR/finance),
>    - an independent budget, sales motion, or contract,
>    - a conflicting risk profile, regulatory surface, or brand tone, or
>    - a realistic standalone sale or spin-off path.
>
> When a launch clears two or more tests, pause and run full external name screening before committing to a mark.
