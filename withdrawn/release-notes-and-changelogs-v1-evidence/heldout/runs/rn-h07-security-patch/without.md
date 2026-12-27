## Bramblewiki 4.8.2 — Security release

**Released:** [release date]

### Fixed
We fixed a missing authorization check that allowed a signed-in workspace member to view archived comments from another project in the same workspace if they had the direct comment URL.

### Action required
- **Cloud:** Already patched. You do not need to upgrade.
- **Self-hosted:** Upgrade to Bramblewiki 4.8.2.

### Exposure status
We have not finished checking logs yet, so we do not know whether anyone accessed archived comments they shouldn't have.

### Details
- **CVE:** None assigned yet.
- **Other changes:** None. This release contains only this fix.
- **Questions:** [security contact]

---

- Fill `[release date]` and `[security contact]` before publishing; add the affected version range, upgrade link, update schedule, or CVE ID once confirmed.
- Have security or legal review the exposure wording (and confirm whether self-hosted admins can check their own logs) before publishing.
