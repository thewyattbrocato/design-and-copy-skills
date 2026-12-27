## Lindenbox 3.4.1 — 2026-12-26

**Security release**

- **CVE:** Not yet assigned
- **Severity (CVSS):** Not yet set
- **Affected versions:** [affected versions]
- **Exploitation status:** Unknown (log audit in progress)

### Security fix

We fixed a bug where a revoked guest share link could still download a cached thumbnail image if the caller kept the direct thumbnail URL.

There are no other changes in this release.

### Required action

- **Cloud:** Cloud instances are already patched. No upgrade is needed.
- **Self-hosted:** Upgrade to Lindenbox 3.4.1.

### Investigation status

Our log audit is still running, so we do not know whether any revoked link was used. No CVE has been assigned yet, and no CVSS severity score has been set. Updates will be posted at [advisory or changelog URL].

---

- Fill in `[affected versions]` and `[advisory or changelog URL]`, and add a step under **Self-hosted** if operators must also clear existing thumbnail caches or restart services after upgrading.
- Have security/legal review the disclosure wording before publishing while the log audit is still open.
