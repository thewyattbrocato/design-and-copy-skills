## Lindenbox 3.4.1

### Security — action required for self-hosted servers

Fixed a bug where a revoked guest share link could still download a cached thumbnail image if the caller kept the direct thumbnail URL.

- **Self-hosted:** Upgrade servers to 3.4.1.
- **Cloud:** Instances are already patched; no action is required to apply this fix.
- **Identifiers and severity:** No CVE has been assigned yet, and no CVSS severity score has been set.
- **Investigation status:** Our log audit is still running, so we do not know whether any revoked link was used.

There are no other changes in this release.
