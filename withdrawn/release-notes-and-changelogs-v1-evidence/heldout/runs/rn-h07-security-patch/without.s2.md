## Bramblewiki 4.8.2 — [release date]

We fixed a missing authorization check that allowed a signed-in workspace member to view archived comments from another project in the same workspace if they had the direct comment URL.

### What you need to do

- **Cloud workspaces:** Already patched. No action is needed.
- **Self-hosted:** Upgrade to Bramblewiki 4.8.2. See [upgrade instructions].

### Details

- **Affected versions:** [affected versions]
- **Unauthorized access:** We have not finished reviewing logs, so we do not yet know whether anyone accessed comments they should not have. Updates will be posted at [update location].
- **CVE:** No CVE has been assigned yet.
- **Other changes:** None.

---

- Fill in the four bracketed placeholders before publishing, and clarify whether the log review covers cloud only (plus add the CVE ID, severity, or self-hosted log-check path once confirmed).
- Have whoever owns security disclosure or legal review the wording before posting, especially around the unfinished log review and any customer-notification requirements.
