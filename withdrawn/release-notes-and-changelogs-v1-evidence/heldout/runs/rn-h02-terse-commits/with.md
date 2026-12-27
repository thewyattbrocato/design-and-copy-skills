## Copperbin release notes — December 27, 2026

### Changed
- For [affected sign-in method or session type], the authentication timeout changed from [previous duration] to [new duration]. [Impact on active sessions and existing settings, and any required user or admin action.]

### New
- For [affected plans or roles], [report name] CSV exports now include [column names].

### Fixed
- In [screen or workflow], fixed [broken behavior or error] when exporting [export type or format].

---

### Questions for engineering before publishing
- **`4d8b20e` (`update auth timeout`):** What are the old and new durations, which surface does this affect (web sessions, SSO, API tokens, or admin settings), and is it a security change? Does it end active sessions, break scripts/integrations, or override existing custom settings, and what should affected users or admins do? (If disruptive, move it to a **Breaking changes / Action required** heading at the top with the exact deploy time and time zone.)
- **`2e50a44` (`add csv cols to report`):** Which report and exact column names were added, which plans or roles receive them, and are historical rows populated? Were columns appended at the end or inserted mid-row in a way that could break customer spreadsheets, imports, or automated CSV parsers?
- **`9a3f1c2` (`fix export`):** Which export screen and format were affected, what error or wrong output did users see, what triggered it, and do users need to re-run any prior exports?
- **`7c11e9a` (`bump deps`):** Does any updated dependency address a security vulnerability (if so: affected scope, CVE status, whether log review is complete, and whether self-hosted users/admins must upgrade) or change any user-visible behavior? Otherwise, leave it out.
- **`f019c88` (`wip billing hook`):** Is this behind a disabled feature flag or merged by mistake? If any part is live or reachable in this deploy, what does it change and who is affected?
- **`6b77d10` (`Revert "add webhook retry"`):** Was `"add webhook retry"` added earlier in this same release cycle (so both cancel out) or already live in a prior release (making this revert a removal/breaking change to announce at the top)?
- **Release metadata and audience:** Should a version number be included, is December 27, 2026 confirmed as the exact deploy date, and do any of these changes affect developers or admins differently enough to split the notes by audience?

**Notes**
- Omitted from the draft pending confirmation: dependency bump (`7c11e9a`), work-in-progress billing hook (`f019c88`), and reverted webhook retry (`6b77d10`).
- `Changed` is placed before `New` and `Fixed` so the unconfirmed authentication timeout change is not buried; promote it to `Action required` / `Breaking changes` if engineering confirms disruption.
