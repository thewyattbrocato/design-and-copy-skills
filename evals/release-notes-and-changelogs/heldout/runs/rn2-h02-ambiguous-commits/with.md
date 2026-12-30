## Aldergrid — December 29, 2026

- Changed the alert cooldown from [previous duration] to [new duration] for [affected alerts].
- Added a [ZIP code] column to the fleet report.
- Fixed an issue where [symptom] occurred when exporting [chart type or format].

---

### Questions for engineering before publishing

- **`8f20a14 change alert cooldown`**: What are the previous and new cooldown values, which alerts are affected, and does this override existing customer-configured settings? (If it changes expected alert behavior for existing setups, it should move to the top under an Action required or Breaking changes heading.)
- **`5e62c03 add zip column to fleet report`**: What is the exact column label (and is it postal/ZIP codes across all regions or blank when missing)? Does it also appear in CSV or API exports where existing scripts or scheduled reports could be affected?
- **`3c81e0b fix chart export`**: What went wrong for users, and which chart types, export formats, or conditions triggered it?
- **`d703f19 draft webhook retry`**: Is this excluded from the release or behind a disabled feature flag? If it is going live tomorrow, what is the retry behavior and is any customer setup needed?
- **`1b94d77 upgrade deps`**: Do any dependency updates fix a security vulnerability (scope, CVE or log status, and whether customers need to act) or change supported versions or user-visible behavior? If not, it stays out of the notes.
- **`9a11b82 Revert "compact table view"`**: Was this added earlier in this same release (safe to leave out), or was it already live to customers in an earlier release so we need to note its removal?
