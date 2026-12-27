# Ledgerloom 2.14.0 Release Notes

**Release date:** October 8, 2027

## Breaking Changes
- **CSV v1 export format removed.** All exports now use CSV v2, which splits "Client" into "Client Name" and "Client Email" columns and uses ISO dates (YYYY-MM-DD). Any spreadsheet import expecting the old single "Client" column must be updated before exporting.

## New Features
- **Partial payments on sent invoices.** Customers can pay a custom amount when the sender enables "Allow partial payments" in invoice settings.

## Fixes
- **Tax rounding.** Fixed a tax rounding error where an 8.25% rate on 3-line invoices could be off by $0.01.

## Security
- **Password-reset links.** Password-reset links now expire after 15 minutes instead of 24 hours, and each link is invalidated as soon as it is used once.

---
Omitted from the release notes: PR #424 and PR #425 (draft auto-save was added and reverted due to a race condition when two tabs are open), and internal/non-customer-facing PRs #412, #418, #433, and #435.
