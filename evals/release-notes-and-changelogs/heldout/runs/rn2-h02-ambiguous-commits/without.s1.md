# Aldergrid Release Notes — December 27, 2026

## New
- **ZIP column in fleet report.** Added a ZIP column to the fleet report [specify: on-screen table, exports, or both].

## Changed
- **Alert cooldown.** Updated alert cooldown behavior [state old and new duration/rule, which alerts are affected, and whether existing settings change].

## Fixed
- **Chart export.** Fixed an issue with chart exports [describe what was failing and which charts or formats were affected].

---

## Questions for engineering before publishing

1. **Webhook retry (`d703f19` — `draft webhook retry`):** Is this actually shipping live tomorrow, dark-launched behind a flag, or unfinished work? *Default: leave out.* If live, share the retry schedule, max attempts, triggering status codes, and duplicate-delivery handling.
2. **Compact table view (`9a11b82` — `Revert "compact table view"`):** Was this already live for customers, or only added and reverted before release? *Default: omit if customers never saw it.* If it was live, share why it's being pulled, whether saved views/preferences are affected, and whether it's coming back so I can add a rollback note.
3. **Alert cooldown (`8f20a14` — `change alert cooldown`):** What changed (old → new rule or duration, longer or shorter), which alerts are affected, and does it change existing customer configurations or active alerts? *(Do not publish without this.)*
4. **Chart export (`3c81e0b` — `fix chart export`):** What broke, and which charts or export formats (e.g., PNG, SVG, CSV, PDF) are fixed?
5. **Fleet report ZIP column (`5e62c03` — `add zip column to fleet report`):** Confirm this is a postal/ZIP code column (not a `.zip` file link), whether it appears in the UI table, exports, or both, how missing values display, and whether adding a column could break customer export scripts.
6. **Dependency upgrade (`1b94d77` — `upgrade deps`):** Any security fixes, breaking changes, or customer-visible effects? *Default: omit unless yes.*
7. **Full scope:** Are these six commits everything going live tomorrow, or are there feature-flag flips, migrations, or config changes not listed here?
