## Lindenbox 3.4.1 — 2026-12-28

### Security

- **Cached thumbnail access via revoked guest share links:** Fixed a bug where a revoked guest share link could still download a cached thumbnail image if the caller kept the direct thumbnail URL.

### Advisory Details

- **CVE:** Not yet assigned
- **CVSS Severity:** Not yet set
- **Exploitation status:** Unknown. Our log audit is still running, so we do not yet know whether any revoked link was used.

### Required Action

- **Cloud:** Already patched. No upgrade is required.
- **Self-hosted:** Must upgrade to Lindenbox 3.4.1.

### Other Changes

There are no other changes in this release.
