## [4.8.2] - [release date]

### Security

**Action required for self-hosted deployments.** Fixed a missing authorization check that allowed a signed-in workspace member to view archived comments from another project in the same workspace if they had the direct comment URL.

- **Self-hosted:** Upgrade to Bramblewiki `4.8.2` [upgrade guide link].
- **Cloud:** Already patched; no action required.
- **Status:** No CVE has been assigned yet. Log review is still in progress, so we do not yet know whether anyone accessed comments they should not have.

There are no other changes in this release.

---

**Questions for engineering before publishing**

- **Release date and upgrade link:** What exact date should replace `[release date]` (ISO `YYYY-MM-DD` for `CHANGELOG.md`, or spelled out for a web changelog), and what URL should replace `[upgrade guide link]`?
- **Affected versions:** Which prior versions contain this bug (for example, all releases before `4.8.2` or only specific versions), so self-hosted admins know whether they are affected?
- **Scope confirmation:** Was exposure strictly limited to viewing archived comments within the same workspace via direct URL (no edit/delete capability, no cross-workspace access, and no unauthenticated access)?
- **Log review and self-hosted guidance:** Which date range are you checking in logs, is there a place customers should watch for the follow-up result (and any future CVE or severity rating), and should self-hosted admins check their own logs for a specific event or timeframe?
- **CVE and contact channel:** Do you plan to request a CVE or publish a security advisory/contact address to link here once assigned?
