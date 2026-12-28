# Renaming, equity protection, and migration plans

Load when a user asks whether to rebrand, proposes replacing a recognized company or product name, or needs a phased migration plan across UI, CLI/API identifiers, docs, billing, domains, and customer notices.

## Climb the escalation ladder before a full rename

Replacing a name people already trust, bookmark, and recommend destroys earned search equity and forces every buyer to relearn who you are. Test cheaper steps in order and stop at the lowest rung that solves the problem:

1. **Keep the name unchanged.** Choose this when the name still works and only a marketing team wants novelty or polish.
2. **Keep the name and add a plain descriptor.** Best when the company expanded into an adjacent offering (for example, keeping a trusted firm name and adding a two- or three-word service descriptor beneath it). Preserves 100% of referral and domain continuity.
3. **Introduce an endorsed sub-brand or named line.** Best when one new offering serves a meaningfully different buyer or scope while keeping the parent's credibility visible.
4. **Execute a full rename.** Reserve for genuine triggers: a real legal/trademark conflict, an actively misleading name (buyers routinely think the product is broken or does the wrong job), a name tied to an abandoned narrow product, or severe pronunciation/spelling failure blocking word of mouth.

**Costs to weigh before a full rename:** customer confusion and support load, lost referral chains and word-of-mouth memory, broken bookmarks/search rankings if redirects slip, reprinted signage/labels/packaging, contract and invoice amendments, internal habits, and engineering churn across APIs, SDKs, or CLI flags. Never invent dollar or revenue-loss figures to justify keeping or changing a name; describe the structural risk plainly.

## What makes a rename plan reckless

Flag immediately when a plan proposes any of these:
- **Big-bang overnight swap** that erases the legacy name everywhere with zero prior notice.
- **Deleting the old domain** or failing to put permanent 301/308 redirects in place for every known URL, email alias, and asset path.
- **Zero dual-labeling window** ("New Name (formerly Old Name)") leaving active clients unable to connect invoices, emails, or training guides.
- **Ignoring contractual notice commitments** or silently breaking CLI flags, REST endpoints, or exported column headers used by customer scripts.
- **Replacing a credible, recognized name with a generic cliché coinage** that fits the buyer worse than what it replaced (especially in trust-heavy regional, financial, legal, medical, or industrial markets).

## Phased migration blueprint

Scale phase lengths strictly to stated constraints (for example, exact contractual notice windows). Never invent calendar dates, automated migration tools, or SLAs the brief did not supply:

1. **Decision & canonical alias lock.** Finalize the new canonical display name, technical slugs (CLI/API), short UI label, and billing line. Freeze one mapping table so engineering, docs, support, and billing never ship conflicting variants.
2. **Pre-announcement & stakeholder briefing.** Notify active customers (naming the exact count if supplied) and internal support/sales/billing staff ahead of the transition window. Dual-address **both technical and billing/AP contacts** when APIs or invoice lines change so accounts payable matching does not stall. Track delivery and bounces per account so contractual notice clocks stay defensible. Explain *why* the name changed, confirm *what did not change* (functionality, pricing, history), and publish the legacy-to-new map — attach a concise, placeholder-safe starter notice draft (no invented dates or links) when the team will send customer comms directly.
3. **Dual-labeling & parallel support window.** Across the stated notice period, schedule **initial launch notice, midpoint reminder, and final pre-cutoff reminder** (referencing relative milestones inside the notice window rather than invented calendar dates):
   - Display *New Name (formerly Old Name)* on UI headers, existing-account notices, release notes, and billing invoice lines — while keeping **new-signup onboarding emails clean** of legacy parentheticals new users never saw.
   - Keep legacy CLI flags and API endpoints active and functional alongside the new names; emit non-breaking deprecation warnings safely (on `stderr` or HTTP deprecation headers, never corrupting `stdout`/JSON payloads).
   - Keep billing SKU/internal product IDs stable even when the invoice display label changes, and leave already-issued historical invoices untouched.
   - Keep the old domain resolving with permanent redirects and old email aliases forwarding.
   - Keep old terms indexed/searchable in docs so customers searching the legacy phrase land directly on the updated guide.
4. **Sunset gate & cleanup.** Retire legacy identifiers, drop `(formerly ...)` parentheticals, and archive old redirects *only* after:
   - The stated contractual notice window has expired in full for notified accounts.
   - Verified usage checks confirm legacy CLI/API calls have dropped to an agreed floor (or remaining accounts have been contacted directly). **Flag whether usage telemetry, redirect infrastructure, or deprecation headers already exist as items to verify** — never assume the product ships them.
   - Documentation search, bookmarks, and billing records reconcile cleanly.
   Keep external domain redirects active well beyond UI cleanup whenever you own the old domain.

Pair the rollout with a brief **owner & surface-risk note** naming which role owns each surface (engineering, docs, billing, customer comms) and the main breakage risk to guard against — keeping every detail strictly inside the stated facts.

## Legacy-to-new alias mapping template

Open with the **canonical display name and short UI label** right at the top row, keep identifier prefixes and invoice wording strictly consistent across rows, and include only surfaces mentioned in the brief (add no unstated endpoints or tools):

| Surface | Legacy identifier / label | New canonical label / identifier | Transition handling | Removal condition |
| --- | --- | --- | --- | --- |
| Canonical display name | Old Display Name | New Display Name (short UI: *Short Label*) | Dual-label existing UI; clean copy for new signups | End of window |
| CLI flag | `--old-flag` | `--new-flag` | Both accepted; non-breaking `stderr` warning on old | Notice expired + usage verified |
| REST endpoint | `/v1/old-path` | `/v1/new-path` | Parallel alias; deprecation header if supported | Notice expired + client check |
| Billing invoice | Old Invoice Line | New Invoice Line (SKU unchanged) | Parenthetical reference on new invoices; past invoices untouched | First cycle after notice window |
| Docs & emails | Old articles / existing-user copy | Updated pages + search alias | Keep legacy terms in search metadata; omit from brand-new signups | After transition settles |
| Domain / email | `old-domain.example` | `new-domain.example` | Permanent redirect & mail forwarding | Retain indefinitely if owned |

Add one **Misuse boundary** line underneath noting what the new canonical name does *not* cover, so adjacent teams do not stretch it onto unrelated features.

## Group alignment without committee hybrids

When multiple partners or teams disagree on a rename:
- Have reviewers read the shortlist individually against the brief *before* meeting, noting which concrete test each candidate passes or fails.
- Reject "compromise hybrids" that weld half of one rejected option to half of another — hybrids usually combine both weaknesses.
- Resolve stalemates with a quick buyer check rather than internal voting: share the candidate with a handful of real target users (hear it once, spell it, state what it likely does, and ask them to recall it the next day). Never present internal opinions as market proof.

## Invented worked example: print-shop batch export rename

**Context:** Pressmark (commercial print workflow software) uses the label *Scratch Batch* for saved dry-run preflight exports that verify ink coverage without sending sheets to a press. Customers assume *Scratch Batch* means corrupted or discarded jobs. Affected surfaces: UI menu label, CLI flag `--scratch`, CSV export header `scratch_batch_id`, help articles, and 60 active print shops. Stated obligation: 90-day customer notice before dropping legacy identifiers.

**Replacement decision:** Full feature rename warranted because the legacy label actively misleads buyers into assuming data loss. New canonical name: **Preflight Dry Run** (short UI label: *Dry Run*; CLI: `--dry-run`; CSV header: `dry_run_id`).

**Phased rollover (90-day notice window):**
- *Day 0 (notice start):* Send transition notice to all 60 print shops clarifying behavior is unchanged; publish alias table in help docs.
- *Days 1–90 (dual-label window):* UI and help pages show *Preflight Dry Run (formerly Scratch Batch)*. Keep `--scratch` and `scratch_batch_id` working alongside `--dry-run` and `dry_run_id`, adding non-breaking deprecation notes in CLI output and docs. Ensure docs search indexes *Scratch Batch*.
- *After Day 90 (sunset gate):* Remove legacy flag/header only after the 90-day window ends and remaining usage on `--scratch` is confirmed cleared; drop the `(formerly ...)` parenthetical in UI. (No unstated migration scripts, dates, or SLA tiers invented.)
