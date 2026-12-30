## Lindenbox 3.4.1

### Security — action required for self-hosted servers

We fixed a bug where a revoked guest share link could still be used to download a cached thumbnail image if the caller kept the direct thumbnail URL.

- **Self-hosted:** Self-hosted servers must upgrade to Lindenbox 3.4.1.
- **Cloud:** Cloud instances are already patched; no action is required.
- **Identifiers and severity:** No CVE has been assigned yet, and no CVSS severity score has been set.
- **Investigation status:** Our log audit is still running, so we do not yet know whether any revoked link was used.

This release contains no other changes.
