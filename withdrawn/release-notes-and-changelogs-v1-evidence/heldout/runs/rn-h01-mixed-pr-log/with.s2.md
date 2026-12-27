# Ledgerloom 2.14.0 — October 8, 2027

## Breaking changes

- **CSV v1 export format removed.** Starting in version 2.14.0 (October 8, 2027), all exports use CSV v2. CSV v2 splits the `"Client"` column into `"Client Name"` and `"Client Email"` columns and uses ISO dates (`YYYY-MM-DD`). Any spreadsheet import expecting the old single `"Client"` column must be updated before exporting.

## Security

- **Password-reset links now expire sooner and are single-use.** Password-reset links expire after 15 minutes instead of 24 hours, and a link is invalidated as soon as it is used once.

## New

- **Partial payments on sent invoices.** When the sender enables `"Allow partial payments"` in invoice settings, customers can pay a custom amount on sent invoices.

## Fixed

- **Tax rounding error.** Fixed a rounding error where an 8.25% tax rate on 3-line invoices could be off by $0.01.

---

- **Versioning note:** A breaking change (CSV v1 removal) is included in minor version `2.14.0`; confirm whether it should be bumped to a major version before publishing.
- **Omitted PRs:** Excluded internal/non-behavior-change items (PR #412, PR #418, PR #433, PR #435) and the reverted auto-save feature (PR #424 and PR #425).

**Questions for engineering before publishing**
- **CSV v2 (PR #421):** What was the previous date format (if changing), and what specifically happens if an un-updated spreadsheet import runs against CSV v2?
- **Password-reset links (PR #431):** Does the 15-minute expiry apply to links issued before release, is any CVE assigned, and is any review of prior link usage underway?
- **Partial payments (PR #415):** Is `"Allow partial payments"` off by default for existing and new invoices, and is it available on all plans?
