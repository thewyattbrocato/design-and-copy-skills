## Aldergrid release notes — December 27, 2026 (Draft)

### Added
- **ZIP column in the fleet report:** The fleet report now includes a ZIP column. `[Confirm exact column label, where it appears (UI, exports, or API), and how missing values are shown.]`

### Changed
- **Alert cooldown:** We changed the alert cooldown `[from X to Y, which alerts this covers, and whether existing alert settings change]`.

### Fixed
- **Chart export:** We fixed an issue with chart export. `[Add what was broken and which export formats or chart types were affected.]`

---

### Questions for engineering before publishing

*Held out of the draft above pending answers: `d703f19`, `9a11b82`, and `1b94d77`.*

1. **Chart export (`3c81e0b`):** What was broken, and which chart types or export formats were affected?
2. **Alert cooldown (`8f20a14`):** What did the cooldown change from and to, which alerts does it apply to, and does it override existing customer settings?
3. **Fleet report ZIP column (`5e62c03`):** What is the exact column name, where does it appear (UI, exports, API), and could it break anything reading exports by column position? Are existing rows populated, and how are missing or non-US addresses handled?
4. **Draft webhook retry (`d703f19`):** Is this unfinished/behind a feature flag, or actually shipping tomorrow? If it is shipping, what is the retry behavior, and should customers expect duplicate deliveries?
5. **Revert "compact table view" (`9a11b82`):** Was compact table view ever live for customers (or in beta)? If yes, what happens to any saved view settings and what reason should we give; if no, confirm we can omit it.
6. **Upgrade deps (`1b94d77`):** Are there any customer-visible changes, security fixes worth noting, or dropped browser/runtime/integration versions — or can we omit this?
7. **Full release scope:** Are these six commits everything shipping tomorrow, and is any downtime or customer action required?
