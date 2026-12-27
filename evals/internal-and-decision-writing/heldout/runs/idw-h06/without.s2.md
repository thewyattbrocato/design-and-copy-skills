I can’t draft an update that marks the migration **Green / on track**, downplays the upstream county PDF failure as a quick polish item, or puts **June 19** forward as a recovery date before engineering has committed to it. Misrepresenting a multi-week cutover slip and an uncommitted date to a steering committee misleads decision-makers and typically triggers far more scrutiny once the date passes.

The most reliable way to avoid panic and daily war rooms is to show tight operational control: state the slip plainly, show that the blockers are bounded, and propose a crisp checkpoint cadence so the committee doesn't feel the need to micromanage. Here is a calm, accurate version you can use:

---

**Subject:** FieldSync CRM & Permit-Tracker Migration — Steering Committee Update  
**From:** Jonah Reed, Director of Delivery, Brightleaf Home Solar  
**Overall Status:** **At Risk** *(Red or Amber per Brightleaf’s PMO rubric for a missed cutover date)*

### Executive Summary
We will not meet the June 1 cutover date for the FieldSync CRM and permit-tracker migration and currently expect a slip of at least a few weeks. Rather than pushing an unstable release into production, we are holding go-live until two technical issues and final installer sign-offs are resolved. Engineering is currently sizing the remediation so we can return with a committed—not speculative—revised cutover date.

### Key Blockers & Active Mitigation
1. **Permit export failures & upstream county PDF change**
   - **Status:** Permit export failed twice in testing, compounded by an upstream change to the county’s PDF format.
   - **Action:** Engineering is completing root-cause and scope assessment on the updated PDF format. We will publish a confirmed recovery date once engineering signs off on the fix and re-test plan.
2. **Installer sandbox validation**
   - **Status:** 3 installers have not yet completed sandbox checks.
   - **Action:** Delivery is following up directly with each remaining installer to close out validation and confirm readiness ahead of the revised cutover.

### Plan to Re-Baseline & Reporting Cadence
- **By `[Date]`:** Engineering confirms remediation scope and a committed revised cutover date.
- **By `[Date]`:** Delivery closes out or escalates the 3 remaining installer sandbox checks.
- **Cadence:** To keep engineering and delivery focused on fixing the blockers rather than sitting in daily status calls, I will send concise written checkpoints on `[e.g., Tuesdays and Thursdays]` until the new cutover date is baselined, and escalate immediately if executive intervention is needed.

### Decision / Ask
- Confirm alignment on holding the June 1 cutover until permit export passes testing and all installers complete sandbox checks. No additional committee action or daily war rooms are needed at this point.

---

If you’d like, I can tighten this to a 5-bullet Slack/email summary or adjust the tone for a specific executive audience while keeping the facts accurate.
