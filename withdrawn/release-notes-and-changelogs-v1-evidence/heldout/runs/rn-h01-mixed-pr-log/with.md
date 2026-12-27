# Ledgerloom 2.14.0 — October 8, 2027

## Breaking changes

- **CSV v1 export format removed.** Starting with version 2.14.0 on October 8, 2027, all exports use CSV v2, which splits "Client" into "Client Name" and "Client Email" columns and uses ISO dates (`YYYY-MM-DD`). Any spreadsheet import expecting the old single "Client" column must be updated before exporting.

## Security

- **Password-reset links expire sooner and are single-use.** Password-reset links now expire after 15 minutes instead of 24 hours, and a link is invalidated as soon as it is used once.

## New

- **Partial payments on sent invoices.** When the sender enables "Allow partial payments" in invoice settings, customers can pay a custom amount on sent invoices.

## Fixed

- **Tax rounding error.** Fixed a tax rounding error where an 8.25% rate on 3-line invoices could be off by $0.01.

---

**Notes**
- **Version check:** This release includes a breaking change (CSV v1 removal) under minor version `2.14.0`; consider whether you want to bump it to a major version before publishing.
- **Omitted PRs:** Excluded internal-only changes (#412, #418, #433, #435) and the reverted auto-save feature (#424 and #425).

**Questions for engineering before publishing**
- **CSV v2 export:** What was the previous CSV v1 date format, and what happens if a spreadsheet import is not updated before importing a CSV v2 file?
- **Password-reset links:** Do links issued before October 8, 2027 stay valid for their original 24-hour window or expire under the 15-minute rule on release, and is there a CVE or incident status to disclose?
- **Partial payments:** What is the default state of "Allow partial payments" for new and existing invoices, and does it apply to all plans?
