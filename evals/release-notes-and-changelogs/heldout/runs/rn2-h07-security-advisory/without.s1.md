```markdown
## Lindenbox 3.4.1 — 2026-12-28

### Security

- **Cached thumbnail access via revoked guest share links:** Fixed a bug where a revoked guest share link could still download a cached thumbnail image if the caller kept the direct thumbnail URL.
- **Affected deployments & action required:**
  - **Cloud:** Already patched.
  - **Self-hosted:** Servers must upgrade to Lindenbox 3.4.1.
- **CVE:** Not yet assigned.
- **CVSS severity score:** Not yet set.
- **Log audit status:** A log audit is still running. We do not yet know whether any revoked link was used.

### Other changes

- There are no other changes in this release.
```

Once assigned or completed, update the CVE, CVSS severity score, and log audit status lines (and adjust the release date if it differs from `2026-12-28`). You may also want to add the affected prior version range if you verify which versions introduced the bug.
