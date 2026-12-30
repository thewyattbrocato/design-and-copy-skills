```markdown
## 3.4.1 — 2026-12-28

### Security

- **Revoked guest share links could download cached thumbnails:** Fixed a bug where a revoked guest share link could still download a cached thumbnail image if the caller kept the direct thumbnail URL.

### Action Required & Status

- **Cloud:** Already patched. No action is required.
- **Self-hosted:** Must upgrade to Lindenbox 3.4.1.
- **CVE:** Not yet assigned.
- **CVSS severity score:** Not yet set.
- **Log audit / usage:** Unknown. Our log audit is still running, so we do not know whether any revoked link was used.

### Other Changes

- None. This release contains only the security fix above.
```
