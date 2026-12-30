Here is a conservative customer-facing draft using only what the commit messages support, plus a short list of questions you can paste straight to engineering.

---

### Draft Release Notes — Aldergrid `[vX.Y.Z]`
**Release date:** December 29, 2026

#### New Features
- **Fleet report update:** Added a `zip` column to the fleet report. `[Confirm: ZIP/postal code vs. archive link, international postal code support, and any impact on exported CSV/scheduled report column order.]`

#### Improvements & Fixes
- **Chart export fix:** Fixed an issue with chart exports. `[Add 1-line summary of what was broken and which format(s) were affected, e.g., PNG, SVG, PDF, or CSV.]`
- **Alert cooldown change:** Updated the alert cooldown period `[from X to Y]`. `[Add whether this reduces or increases notification frequency and whether it affects all alerts or specific types.]`

#### Held Back Pending Confirmation *(do not publish as-is)*
- *Compact table view revert (`9a11b82`):* Only include a rollback notice if this feature was previously live for customers.
- *Webhook retry (`d703f19`):* Labeled "draft"—excluded assuming it is unfinished or behind a feature flag.
- *Dependency upgrades (`1b94d77`):* Typically omitted unless there is a security fix, performance impact, or compatibility change; otherwise can be summarized as routine maintenance/stability updates.

---

### Questions for Engineering

1. **`5e62c03` (fleet report `zip` column):** Confirm it means ZIP/postal code (not a `.zip` file link). Does it change existing export column order, and does it support non-US postal codes?
2. **`3c81e0b` (chart export):** What was broken, and which chart types or export formats were affected?
3. **`8f20a14` (alert cooldown):** What changed (old vs. new duration), is it global or configurable, and should customers expect more or fewer alerts?
4. **`9a11b82` (revert "compact table view"):** Was compact table view ever visible to customers? If yes, why was it reverted and is it coming back?
5. **`d703f19` (draft webhook retry):** Is this actually shipping live tomorrow, gated behind a flag, or still WIP and safe to omit?
6. **`1b94d77` (upgrade deps):** Any security fixes, breaking changes, or minimum browser/API/client version changes customers need to know about?
7. **Release logistics:** What version number should I use, is any downtime expected, and do customers need to take any action after the deploy?
