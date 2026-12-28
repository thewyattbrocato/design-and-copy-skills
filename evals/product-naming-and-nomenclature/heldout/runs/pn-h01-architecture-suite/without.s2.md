## Recommendation: Keep All Three Under Harborline

Use a **branded house** with plain, descriptive names — **do not** give any of these three modules a standalone brand name.

- **Same buyer, same motion:** Standalone brands only pay off when a product sells to a different buyer, can be bought without the core platform, or could plausibly be spun off. All three ship inside Harborline for the same mid-market HR and finance teams.
- **Buyer psychology:** HR and finance leaders buying payroll and compliance want one dependable system of record, not a cluster of sub-brands that looks stitched together from acquisitions.
- **Zero translation tax:** Descriptive names let buyers, reps, and support teams tell what a module does in a second — in nav menus, pricing pages, contracts, and release notes. Invented names and nautical puns (*Beacon, Manifest, Quay, Anchor*) force people to memorize a decoder ring.

One structural note before naming: **not all three sit at the same tier.** Two are true module candidates; the off-cycle bonus calculator is a feature/utility inside Payroll and shouldn't be elevated to a peer SKU alongside tax filing.

---

## Recommended Names

| What You're Shipping | Tier | External / Pricing Name | In-App Label | Keep in the Descriptor (Not the Name) | Why This Name |
| --- | --- | --- | --- | --- | --- |
| Automated multi-state tax filing | Module / paid add-on | **Harborline Multi-State Tax Filing** | Multi-State Tax Filing *(or `Multi-State Tax` if nav is tight)* | Automated filing across U.S. states | Tells buyers the exact job and avoids colliding with federal or single-state filing already in core payroll. *(Drop `Multi-State` and use **Harborline Tax Filing** only if you have no other tax-filing offering.)* |
| Contractor onboarding packets with W-9 collection | Module *(or sub-module under Contractors)* | **Harborline Contractor Onboarding** | Contractor Onboarding *(or `Onboarding` under Contractors)* | Onboarding packets and W-9 collection | Names the workflow rather than a single IRS form, so it won't need renaming when you add W-8BENs, contracts, NDAs, or ACH setup. |
| Off-cycle bonus calculator | Feature / utility inside Payroll | **Off-Cycle Bonus Calculator** *(externally: "in Harborline Payroll")* | Bonus Calculator *(inside Payroll / Off-Cycle Pay)* | Calculate bonus and supplemental pay runs | A calculator isn't a standalone product. Keeping it unprefixed inside Payroll preserves a clear hierarchy between real modules and tools. |

**What to skip:**
- **No standalone brands** for in-platform modules (splits marketing equity and adds standalone trademark work you don't need for descriptive labels).
- **No nautical metaphors or coined names** (`Harborline Manifest`, `Pilot`, `Dock`) — compliance buyers punish cleverness that obscures meaning.
- **No "Auto / Automated / AI" or form numbers** baked into module names (`AutoTax`, `W-9 Collector`) — mechanisms change faster than product lines.

---

## Reusable Naming Rule (Copy Into Your Product Wiki)

> ### Harborline Module Naming Rule
>
> **1. Brand test (default = under Harborline).**
> Every release stays under Harborline unless it passes **all three**: (a) sold to a *different* buyer, (b) usable/sold *standalone* without Harborline, and (c) backed by its own GTM budget or spin-off plan. Only then escalate to marketing and legal for a standalone brand name.
>
> **2. Name by tier.**
> - **Paid module / sellable add-on:** `Harborline + [Plain Job-to-Be-Done]` (1–3 words, noun phrase). Drop `Harborline` inside the logged-in nav.
> - **Feature / tool inside a module:** `[Plain Descriptive Name]` nested under its parent module — no `Harborline` prefix, no peer-SKU card on the pricing page.
>
> **3. Four-point check before shipping.**
> - **Self-evident:** A finance buyer understands what it does with zero tooltip.
> - **Future-proof:** Name the *outcome or workflow*, not today's automation method or single form (put "automated," "AI," and form codes in the one-line description).
> - **Non-colliding:** If an existing area shares the base noun (e.g., `Tax Filing`), add the distinguishing scope word (`Multi-State`) instead of inventing a new word.
> - **One name everywhere:** Nav label, pricing line item, sales deck, and help docs use the same name (allowing only removal of `Harborline` or the parent tab name in-app).

---

## Two Quick Decisions to Confirm Before Locking
1. Does core Harborline already file federal or single-state taxes? If **yes**, keep `Multi-State Tax Filing`. If **no**, shorten to `Harborline Tax Filing` so you don't box in future federal/local filings.
2. Is contractor onboarding priced as its own SKU, or will it roll into a broader `Contractors` module later? The name `Contractor Onboarding` works either way — just decide whether it sits at top-level nav or nested under `Contractors`.
