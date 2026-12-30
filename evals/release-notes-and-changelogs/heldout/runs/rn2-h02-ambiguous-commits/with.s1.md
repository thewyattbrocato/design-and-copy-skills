## Aldergrid — December 29, 2026

- Added a ZIP column to the fleet report.
- Changed the alert cooldown from [previous duration] to [new duration] for [affected alerts].
- Fixed an issue in chart export where [symptom or failure] occurred when exporting [affected chart type or format].

---

## Questions for engineering before publishing

1. **Chart export (`3c81e0b`):** What broke, which chart types or export formats were affected, and under what conditions did it happen?
2. **Alert cooldown (`8f20a14`):** What are the previous and new cooldown durations, which alerts are affected, and does this change existing customer rules or require any action (which would move it to the top as a breaking change)?
3. **Fleet report (`5e62c03`):** Is the exact column label `ZIP`, is it limited to specific plans or regions, and does it change exported files (such as CSV) that customer scripts might parse?
4. **Dependencies (`1b94d77`):** Kept out of the draft—does this include a security fix or any user-visible change? If it patches a vulnerability, what is the affected scope, who must act, and is there a CVE or log-review status to include?
5. **Webhook retry (`d703f19`):** Held out of the draft—is this behind a disabled flag or excluded from tomorrow's release, or is it shipping enabled and needing a note?
6. **Compact table view (`9a11b82`):** Kept out of the draft—was this added and reverted in the same unreleased cycle (never live to customers), or was it already live in a prior release and needs a removal notice?
