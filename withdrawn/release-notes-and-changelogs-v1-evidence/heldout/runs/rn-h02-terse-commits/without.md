## Draft release notes

**Status:** Draft — do not publish until engineering confirms the items below and fills the bracketed placeholders.

### Copperbin release — December 27, 2026 `[deploy time and time zone; version if used]`

`[Optional: expected downtime or "no downtime expected," only after engineering confirms]`

**New**
- **New CSV columns in `[report name]`:** `[Report name]` CSV exports now include `[exact column names]`. `[Note whether columns are appended at the end or inserted, whether existing columns changed, and whether historical data is included.]` `[If applicable: update automated CSV imports or scripts that rely on fixed column positions.]`

**Fixed**
- **`[Export type]` export fix:** We fixed an issue where `[brief description of what failed or produced wrong output]`. `[If applicable: re-run exports created between <start> and <end>, or note any follow-up action.]`

**Changed**
- **Authentication timeout updated:** `[Which timeout — e.g., idle session, login, or API/OAuth token]` changed from `[old value]` to `[new value]`. `[State whether active sessions are logged out on deploy or unaffected, and whether admins can configure this.]`

**Include only if engineering confirms they affect users**
- **Webhook retries reverted (`6b77d10` — only if previously live):** Starting `[date/time and time zone]`, automatic webhook retries are removed `[high-level reason, if shareable]`. `[Explain what happens to failed deliveries or in-flight retries, and what users should do next.]`
- **Dependency updates (`7c11e9a` — only if user-visible):** `[Note any security fix, bug fix, or dropped browser/OS/API/runtime version. Otherwise omit.]`

*(Intentionally excluded: `f019c88 wip billing hook` — do not mention or ship unconfirmed work-in-progress billing code.)*

---

## Questions to ask engineering before publishing

### Release blockers — ask first
1. **`f019c88 wip billing hook`:** Is this actually included in tomorrow's deploy, or merged by mistake? If it ships, is it completely inactive / behind a flag with zero effect on invoices, charges, webhooks, or emails? If not, should it be reverted or held back?
2. **`6b77d10 Revert "add webhook retry"`:** Was `"add webhook retry"` ever deployed to production (or announced to users)?
   - **If no:** We can drop it from the release notes.
   - **If yes:** What exactly is being turned off, what can we share about why, what happens to any in-flight/queued retries, and how should users handle failed webhooks instead?

### Details needed to finish the draft
3. **`2e50a44 add csv cols to report`:**
   - Which report(s) changed, and what are the exact column names, formats/units, and meanings?
   - Are they appended at the end, or did any existing columns get renamed, reordered, or removed (breaking fixed-column parsers/macros)?
   - Are historical rows populated or only data after deploy? Is it live for everyone or gated by plan/flag?
4. **`9a3f1c2 fix export`:**
   - Which export was affected (CSV, PDF, report, API, full export)?
   - What symptom did users hit, who was affected, and does anyone need to re-run or re-download past exports?
5. **`4d8b20e update auth timeout`:**
   - Which timeout changed (idle session, max session, SSO/login, or API/OAuth token)?
   - Old value → new value (longer or shorter)?
   - Will current users be signed out on deploy, and is it fixed globally or configurable by admins?
6. **`7c11e9a bump deps`:**
   - Purely internal maintenance (omit from notes), or does anything affect users — security fix/CVE, behavior change, performance, or dropped browser/OS/API/runtime support?

### Deploy logistics
7. Is this the complete commit list since the last production deploy, and is there a version/release tag?
8. Exact deploy time and time zone, any downtime or maintenance window, and any required user action (hard refresh, sign in again)?
9. Where should users reach out if something breaks (support link/email) — and is there a status page or docs link to include?

---

Two quick things on our end before final copy: once you share the answers, let me know where you're posting these (in-app changelog, email, status page, public docs) so the length and tone fit that channel.
