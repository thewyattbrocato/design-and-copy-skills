## 4.8.2 - [release date]

### Security

**Action required for self-hosted deployments:** Fixed a missing authorization check that allowed a signed-in workspace member to view archived comments from another project in the same workspace if they had the direct comment URL.

- **Self-hosted:** Upgrade to Bramblewiki 4.8.2 ([upgrade guide link]).
- **Cloud:** Already patched; no upgrade required.
- **Investigation status:** Log review is still in progress. We do not yet know whether anyone accessed archived comments they should not have.
- **CVE:** No CVE has been assigned yet.

No other changes are included in this release.

---

**Questions for engineering before publishing**

- **Release date:** What exact date should replace `[release date]` (in ISO format for `CHANGELOG.md`, or spelled out if this is for a public web changelog)? If cloud workspaces were patched on a different date, should we list it separately?
- **Upgrade details:** What URL should replace `[upgrade guide link]`, and does upgrading to `4.8.2` require a minimum starting version or any post-upgrade step?
- **Affected scope:** Which prior self-hosted versions are affected, and can you confirm whether non-archived comments, other workspaces, or unauthenticated users were unaffected?
- **CVE and severity:** Is a CVE request pending, and will a severity rating be assigned?
- **Follow-up and self-hosted logs:** Where should customers check for updates once the log review finishes (and is there a security contact or advisory URL to include)? Should self-hosted admins be given guidance for checking their own logs?
