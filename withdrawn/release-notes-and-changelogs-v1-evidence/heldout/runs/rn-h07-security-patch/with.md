## [4.8.2] - [release date]

### Security

- **Action required for self-hosted:** Fixed a missing authorization check that allowed a signed-in workspace member to view archived comments from another project in the same workspace if they had the direct comment URL.
  - **Self-hosted:** Upgrade to Bramblewiki 4.8.2 [upgrade guide link].
  - **Cloud:** Already patched; no action required.
  - **CVE:** No CVE has been assigned yet.
  - **Investigation status:** Log review is still in progress, so we do not yet know whether anyone accessed archived comments they should not have.

There are no other changes in this release.

---

### Questions for engineering before publishing

- What is the exact release date (`YYYY-MM-DD`) to replace `[release date]`?
- What URL should replace `[upgrade guide link]` (or should we remove the placeholder), and does upgrading require any extra step such as a restart or migration?
- Which earlier versions are affected, and is there a temporary mitigation for self-hosted admins who cannot upgrade immediately?
- Should self-hosted admins review their own logs (and if so, which logs and timeframe), and can you confirm whether non-archived comments and cross-workspace access were unaffected?
- Where should customers look for updates once log review finishes or if a CVE/severity rating is assigned, and which security contact should they use in the meantime?
