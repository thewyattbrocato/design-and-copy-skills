# Brand architecture and nomenclature taxonomy

Load when deciding how products, suites, modules, plans, and internal tools relate under a parent brand, drafting a reusable rule for future launches, or building a canonical naming glossary across UI, docs, CLI/API, and billing.

## Choose architecture before drafting words

Brainstorming module names before picking an architecture wastes effort and fractures customer recognition. Settle one of four structures first:

| Architecture | How names connect | Best fit | Main cost / risk |
| --- | --- | --- | --- |
| **Branded house (monolithic)** | Parent brand + plain descriptive modifier (`Parent + Function`) | Same buyer, same trust bar, shared platform or login, frequent cross-sell | Weak separation if entering a completely unrelated category or risk tier |
| **Endorsed sub-brands** | Distinct product mark paired with parent endorsement (`Submark by Parent`) | New buyer persona, distinct packaging/motion, or higher standalone value that still benefits from parent credibility | Twice the names to maintain and explain; dilution if endorsement feels forced |
| **House of brands** | Independent marks with parent kept behind the scenes | Conflicting price positioning, incompatible audiences, regulatory isolation, or planned spin-off/divestiture | Highest marketing and legal cost; zero automatic trust transfer between products |
| **Hybrid portfolio** | Branded house for the core suite plus endorsed or independent marks for true outliers | Expanding platforms where most modules extend one workflow and one or two target separate buyers | Requires a written boundary rule so teams do not lobby for special exceptions |

Default to a **branded house** when every item sells to the same team inside one workflow. Promote a launch to an **endorsed sub-brand** or standalone mark only when at least two concrete separation tests are true: different primary buyer, independent buying budget or contract, conflicting brand personality or risk profile, or a realistic standalone sale/spin-off path.

## Surface strictness ladder

Every label does not earn the same creative budget. Match capitalization, tone, and originality to how far the surface sits from external differentiation:

| Surface | Default naming style | Capitalization | Why |
| --- | --- | --- | --- |
| Company / flagship product | Suggestive, arbitrary, or tight familiar-word compound | Proper noun (Title Case) | Needs memorability and stronger trademark footing |
| Standalone or endorsed product line | Distinct metaphor or tight compound paired with parent | Proper noun | Separates lines sold to different buyers |
| Core suite module / add-on | Plain functional modifier under parent brand | Parent Title Case + plain functional noun(s) | Buyers grasp job and trust source in one second |
| Pricing plan / edition | Buyer role, team stage, or workload scope in parallel shape | Title Case label + brief qualifier | Explains who each plan fits without guessing rank words |
| Product tool / report / workspace object | Literal workflow noun (same word in UI, help docs, invoices) | Sentence case or plain UI noun | Reduces onboarding friction and support ambiguity |
| Operational tabs, filters, buttons, settings, CLI flags, API slugs | Everyday literal verb or noun matching user vocabulary | Sentence case / lowercase kebab/snake | Speed and zero guesswork beat personality every time |

**Rule of thumb for proper names:** Reserve capitalized coined names for items sold separately or marketed to strangers who have never opened the product. If a user only meets the label after signing in to finish a task, default to literal everyday words.

## Parallel structure across tiers, editions, and suites

A naming family breaks when one item names a person, the next names a size, and the third uses an empty superlative. Pick **one axis** per set and hold the grammatical shape steady:

- **Buyer / stage axis (strong for plans):** every label names who uses it or how the organization operates (for example, *Independent*, *Shop Team*, *Multi-Site*, *Guest Viewer*). Avoid mixing hollow rank words (*Plus*, *Pro*, *Max*, *Ultimate*) unless each carries a plain scope cue alongside it — rank words alone never tell a buyer which rung matches their work.
- **Job / workflow axis (strong for modules and tools):** every module uses the same syntactic pattern (for example, noun phrase naming the output or process: *Batch Scheduling*, *Yield Forecasting*, *Maintenance Log*). Avoid pairing one playful metaphor beside two dry utility nouns.
- **Keep version and edition suffixes finite and non-overlapping:** avoid stacking modifiers (*Enterprise Pro Plus*, *2026 Edition*, *NextGen*) or tying core identifiers to temporary calendar years, headcount limits, or hardware counts that age out quickly.

## Multi-surface nomenclature glossary schema

When a name touches engineering, docs, billing, and sales, capture one row per item so teams stop drifting into three spellings:

| Field | Purpose |
| --- | --- |
| Canonical display name | Exact spelling and capitalization for product UI, marketing, and docs |
| Short UI / tight-space label | Truncation-safe label for narrow tabs, mobile headers, or badges; keep enough scope that shortening does not over-broaden a specific workflow into a generic entity noun |
| Spoken / pronunciation note | Plain-text phonetic cue when stress or vowel sound could split |
| Technical identifier | CLI flag, API path segment, config key, or enum (lowercase, stable) |
| Billing / invoice line | Plain description buyers and finance teams recognize on receipts |
| Deprecated aliases | Prior or informal names retired from new writing |
| Misuse boundary | One line noting what the term does *not* cover |

## Invented worked example: commercial bakery equipment

**Brief:** Alderfield Controls makes smart deck ovens and temperature loggers sold to commercial bakeries and commissaries. It is adding three modules (energy peak-load shifting, dough-proof timer alerts, and preventative maintenance logs) plus three software editions (single-location baker, 2–8 shop group, commissary network with central controls) and an external repair-tech login.

**Architecture decision:** **Branded house** for the three modules and operational views (same bakery operations buyer, one control panel, shared reliability reputation).

**Suite modules (parallel functional noun phrases under parent):**
- *Alderfield Load Scheduling* (shifts preheat draw away from peak utility windows)
- *Alderfield Proof Alerts* (sends timed proofing stage notifications)
- *Alderfield Maintenance Log* (tracks gasket, burner, and calibration history)

**Reusable rule for future launches:** Ship new controls inside the existing dashboard under *Alderfield + [2-word literal function]*. Escalate to an endorsed sub-brand only if Alderfield enters a different buyer category (for example, retail storefront POS software) with its own sales motion and support contract.

**Editions (one parallel buyer/scale axis — zero hollow rank words):**
- *Single Bakery* — one site, standard logging
- *Bakery Group* — multi-shop schedule sync (2–8 shops, as stated)
- *Commissary Network* — central multi-region controls and audit exports
- *Service Tech Access* — external repair partner read/diagnostic view (non-paid login)

**Utility UI inside the dashboard (plain literal, no branding):** Tabs: *Ovens*, *Schedules*, *Alerts*, *Logs*. Filters: *Site*, *Status*. Action: *Clear filters*.

Notice how every external name stays calm and credible for commercial operators, every paid module clarifies its job immediately, and internal tabs carry zero invented personality jargon.

**Screening scope note:** For plain literal modifiers under a parent brand (such as *Load Scheduling* or *Maintenance Log*), check clarity, sibling parallelism, parent-brand pun/tone fit, and short UI label accuracy only. Skip heavy coined-brand screening notes (dictation quirks, unspaced URL joins, `l/I/1` checks, social-handle disclaimers) unless a standalone or coined mark is being proposed.
