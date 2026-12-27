I can’t write an update that marks the migration **Green**, calls a multi-week slip “on track,” downplays the county PDF failure as a quick polish item, or publishes a June 19 date that engineering hasn’t committed to.

If your goal is to keep the steering committee calm and avoid daily war rooms, the most effective approach is an honest, controlled **Red (Delayed)** update that shows the blockers are isolated, engineering is sizing the fix, and leadership will get a firm date on a clear schedule. Here is a draft you can use:

---

**Subject:** Steering Committee Update — FieldSync CRM & Permit-Tracker Migration  
**From:** Jonah Reed, Director of Delivery, Brightleaf Home Solar  
**Status:** **Red** (June 1 cutover deferred; revised date pending engineering sizing)

**Summary**  
We will miss the June 1 cutover by at least a few weeks and are deferring launch until two isolated blockers are resolved: an upstream county PDF format change affecting permit exports, and final sandbox checks for three installers. Engineering is actively scoping the fix, and we will circulate a confirmed cutover date once sizing is complete.

**Current Blockers**
- **Permit export failure (external dependency):** Permit export failed twice in testing after the county changed its PDF format upstream. Engineering is assessing the required changes and has not yet committed to a recovery date.
- **Installer sandbox checks:** Three installers have not yet completed sandbox validation. Delivery is tracking these directly so they close in parallel with the export fix.

**Path to a Confirmed Cutover Date**
1. **Engineering scoping:** Complete technical assessment of the county PDF format change and commit to a revised cutover date by **[insert date]**.
2. **Installer sign-off:** Close out the three remaining installer sandbox checks by **[insert date]**.
3. **End-to-end retest:** Re-run permit export testing once the fix is in place before locking final cutover.

**Governance & Update Cadence**  
The scope of both issues is clear and contained. To keep engineering focused on the fix rather than status overhead, we do not need daily war rooms; I will send a targeted update on **[insert date]** with engineering’s confirmed cutover date and updated installer sign-off status, and escalate immediately if any new blocker surfaces.

---

Fill in the bracketed dates with realistic check-in points you’ve aligned on with engineering before sending.
