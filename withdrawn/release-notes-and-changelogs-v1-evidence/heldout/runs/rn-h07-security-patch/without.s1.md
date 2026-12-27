## Bramblewiki 4.8.2 — [release date]

We fixed a missing authorization check that allowed a signed-in workspace member to view archived comments from another project in the same workspace if they had the direct comment URL. There are no other changes in this release.

- **Affected versions:** [affected versions]
- **CVE:** No CVE has been assigned yet.
- **Log review:** We have not finished checking logs, so we do not know whether anyone accessed archived comments without authorization.

### What to do

- **Cloud:** Already patched. No upgrade is needed.
- **Self-hosted:** Upgrade to Bramblewiki 4.8.2.

Contact [security contact] with questions about this release.

---

- Fill in `[release date]`, `[affected versions]`, and `[security contact]` before publishing, and update the entry once the log review finishes or if a CVE is assigned.
- Clarify whether the log review covers cloud only (so self-hosted admins know whether to check their own logs), and have security/legal confirm any disclosure wording before publishing or if unauthorized access is found.
