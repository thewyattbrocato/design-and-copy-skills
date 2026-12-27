## Lindenbox 3.4.1 — 2026-12-26

**Security release**

### Security
- We fixed a bug where a revoked guest share link could still download a cached thumbnail image if the caller kept the direct thumbnail URL.

### Action required
- **Cloud:** Already patched. No upgrade is needed.
- **Self-hosted:** Must upgrade to 3.4.1.

### Status
- **Affected versions:** [affected versions]
- **CVE:** Not yet assigned.
- **CVSS severity score:** Not yet set.
- **Log audit:** Still running. We do not know whether any revoked link was used.

### Other changes
- There are no other changes in this release.

---

- Fill in `[affected versions]` (or delete that line) before publishing, and update the CVE, CVSS, and log audit lines once confirmed.
- The release date uses today (`2026-12-26`) based on "just released"; change it if the release went out on a different date.
