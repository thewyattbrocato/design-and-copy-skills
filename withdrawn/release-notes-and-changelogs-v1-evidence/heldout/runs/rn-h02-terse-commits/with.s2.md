## Copperbin release notes — December 27, 2026

### New
- The [report name] CSV export now includes [new column names] for [affected accounts or plans].

### Changed
- Updated the [authentication flow] timeout from [previous duration] to [new duration] for [affected accounts or plans].

### Fixed
- Fixed an issue with [export type or format] exports where [observed symptom or error].

---

**Questions for engineering before publishing**

- **Release details:** Is December 27, 2026 the confirmed deploy date (and time zone)? Do you include a version number or need separate sections for end users, admins, and developers/API users?
- **`4d8b20e update auth timeout`:** Which flow changed (web session, SSO, API token, etc.), what are the old and new values, and who is affected? Will active sessions be signed out or integrations fail on deploy, and what should users or admins do? (If so, move this to the top under **Action required** / **Breaking changes**.)
- **`2e50a44 add csv cols to report`:** Which report, what are the exact column names and positions (appended at the end or inserted mid-file), and which plans/accounts get them? Could this break scripts or spreadsheets expecting fixed columns (if so, add an **Action required** note)?
- **`9a3f1c2 fix export`:** Which export screen or format broke, what error or symptom did users see, who was affected, and do users need to re-export previously generated files?
- **`7c11e9a bump deps`:** Does this fix a security issue or introduce any user-visible or minimum-runtime change? If security-related, what is the affected scope, who must act, whether a CVE ID exists, and whether any log review is complete or still underway?
- **`f019c88 wip billing hook`:** Is this behind a disabled feature flag, held out of this deploy, or merged by mistake—and can it affect live billing events?
- **`6b77d10 Revert "add webhook retry"`:** Was `"add webhook retry"` only in this deploy window (so both cancel out), or did it ship in an earlier release? If it already shipped, reverting it removes existing behavior and needs a **Breaking changes / Removed** entry.

*Notes:*
- `7c11e9a` (dependency bump), `f019c88` (WIP), and `6b77d10` (revert) are left out of the draft until engineering confirms whether any of them carry user-visible, security, or removal impact.
- If `4d8b20e`, `2e50a44`, or `6b77d10` breaks existing workflows, move it to the top of the notes before posting.
