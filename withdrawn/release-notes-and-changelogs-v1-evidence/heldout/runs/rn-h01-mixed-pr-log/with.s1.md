## Ledgerloom 2.14.0 — October 8, 2027

### Breaking changes

- **CSV v1 export format removed:** Starting with version 2.14.0 on October 8, 2027, all exports use CSV v2, which splits the "Client" column into "Client Name" and "Client Email" columns and uses ISO dates (`YYYY-MM-DD`). Any spreadsheet import expecting the old single "Client" column must be updated before exporting.
  - Before: single "Client" column
  - After: "Client Name" and "Client Email" columns, and ISO dates (`YYYY-MM-DD`)

### Security

- **Password-reset links expire sooner and work once:** Password-reset links now expire after 15 minutes instead of 24 hours, and each link is invalidated as soon as it is used once.

### New

- **Partial payments on sent invoices:** When the sender enables "Allow partial payments" in invoice settings, customers can pay a custom amount on sent invoices.

### Fixed

- **Tax rounding on 3-line invoices:** On 3-line invoices with an 8.25% tax rate, fixed a tax rounding error that could be off by $0.01.

---

- **Versioning note:** This release includes a breaking change (PR #421) under minor version `2.14.0` in case you want to bump it to a major version before publishing.
- **Omitted items:** Left out internal-only and reverted changes — PR #412 (PDF worker refactor, no behavior change), PR #418 (GitHub Actions checkout bump), PR #424 and PR #425 (auto-save added and reverted), PR #433 (internal database column rename), and PR #435 (ESLint rules and formatting).

**Questions for engineering before publishing**
- **PR #421 (CSV v2):** What was the previous CSV v1 date format, and what happens if a spreadsheet import expecting the old format runs after export?
- **PR #415 (partial payments):** Is "Allow partial payments" off by default for new and existing invoices?
- **PR #431 (password-reset links):** Are previously issued, unused links affected on release, and is there any incident status or CVE to include?
