# Ledgerloom 2.14.0

**Release date:** October 8, 2027

## Breaking changes

- **CSV v1 export format removed:** All exports now use CSV v2, which splits "Client" into "Client Name" and "Client Email" columns and uses ISO dates (YYYY-MM-DD). Any spreadsheet import expecting the old single "Client" column must be updated before exporting.

## New features

- **Partial payments on sent invoices:** Customers can pay a custom amount when the sender enables "Allow partial payments" in invoice settings.

## Fixes

- **Tax rounding:** Fixed a tax rounding error where an 8.25% rate on 3-line invoices could be off by $0.01.

## Security

- **Password-reset links:** Password-reset links now expire after 15 minutes instead of 24 hours and are invalidated as soon as they are used once.

---

Omitted as non-customer-facing or reverted: PR #412, #418, #424/#425, #433, and #435.
