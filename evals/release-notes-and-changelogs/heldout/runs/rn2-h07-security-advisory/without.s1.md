## Lindenbox 3.4.1 — Security release

**Release date:** [release date]
**Affected versions:** [affected versions]
**CVE:** Not yet assigned
**CVSS severity score:** Not yet set

### Fixed

- **Cached thumbnail access after guest share link revocation:** Previously, a revoked guest share link could still download a cached thumbnail image if the caller kept the direct thumbnail URL. Lindenbox 3.4.1 fixes this bug.

### Action required

- **Cloud instances:** Already patched. No upgrade action is required.
- **Self-hosted servers:** You must upgrade to Lindenbox 3.4.1. See [upgrade instructions].

### Status

- **Log audit:** Still running. We do not know whether any revoked guest share link was used.
- **Updates:** We will update this entry when the log audit completes and if a CVE or CVSS severity score is assigned.

### Other changes

- None. Lindenbox 3.4.1 contains no other changes.

---

- Fill in `[release date]`, `[affected versions]`, and `[upgrade instructions]` before publishing, and confirm that you plan to update this entry once the audit completes.
- Have this security notice checked before publishing, and state whether full-file downloads or other endpoints were affected only if you confirm it.
