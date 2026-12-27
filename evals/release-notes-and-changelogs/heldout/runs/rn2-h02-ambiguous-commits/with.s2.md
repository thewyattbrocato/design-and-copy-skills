## Aldergrid release notes — December 27, 2026

- The fleet report now includes a zip column.
- For [affected alerts or accounts], the alert cooldown period changed from [previous duration] to [new duration].
- Fixed an issue where chart exports [describe the failure or symptom] when [affected chart type, export format, or condition].

---

### Questions for engineering before publishing

- **Alert cooldown (`8f20a14` — `change alert cooldown`):** What are the previous and new durations, which alerts or accounts are affected, and does this change existing alert rules or require customer action?
- **Compact table view (`9a11b82` — `Revert "compact table view"`):** Was this already live in a prior release, or only added earlier in this cycle? If customers already had it, reverting it removes a shipped feature and needs a top-level note (including whether any saved preferences are affected).
- **Dependency upgrade (`1b94d77` — `upgrade deps`):** Does this include a security fix, behavior change, or new minimum requirement? If it is a security fix, what is affected, who must act, and what is the CVE and log-review status?
- **Webhook retry (`d703f19` — `draft webhook retry`):** Is this behind a disabled flag or merged by mistake, or is it shipping tomorrow? If it is live, what is the retry behavior?
- **Chart export fix (`3c81e0b` — `fix chart export`):** What was failing, and which chart types, export formats, or conditions triggered it?
- **Fleet report column (`5e62c03` — `add zip column to fleet report`):** What is the exact UI column label, does it appear in exports too (and could that affect automated column parsers), and is it populated for existing records?
