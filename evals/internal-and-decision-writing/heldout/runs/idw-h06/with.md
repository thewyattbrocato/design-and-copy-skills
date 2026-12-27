**Subject:** FieldSync CRM and Permit-Tracker Migration — Steering Committee Update
**From:** Jonah Reed, Director of Delivery, Brightleaf Home Solar
**To:** Steering Committee
**Status:** Red — Missing June 1 cutover by at least a few weeks; no confirmed new cutover date

### Bottom line
We will miss the June 1 cutover for the FieldSync Customer Relationship Management (CRM) and permit-tracker migration by at least a few weeks. Engineering has not yet committed to a new cutover date. We recommend reviewing progress at a structured readiness checkpoint on `[date]` rather than shifting to daily war rooms.

### Three open blockers prevent a June 1 cutover
- **Permit export test failures:** The permit export failed twice in testing; a verified fix and passing re-test are still pending (owner: `[Engineering lead]`).
- **Upstream county PDF format change:** The county changed its PDF format upstream; the scope of work required on our side is not yet confirmed (owner: `[Engineering lead]`).
- **Incomplete installer sandbox checks:** Three installers have not yet finished their sandbox checks (owner: `[Delivery / Operations lead]`).

### Impact and decisions needed
- **Schedule:** Cutover is delayed past June 1 by at least a few weeks. We are holding off on naming a new target date until engineering confirms the work required to resolve the export failures and the county PDF change.
- **Decisions / support needed from the committee:**
  - Confirm which downstream teams need immediate notice of the June 1 slip (owner: `[Steering Committee / Operations lead]`, by `[date]`).
  - Flag whether leadership escalation is needed to get the three remaining installers through sandbox checks by `[date]` (owner: `[Sponsor]`).
  - Confirm agreement to track recovery through the `[date]` readiness checkpoint instead of daily escalation meetings.

### Next checkpoint
- **Readiness checkpoint (`[date]`):** Delivery and Engineering will review current status on the permit export failures, the upstream county PDF change, and installer sandbox completion to assess what is known and determine next steps.

---
*Note: This draft uses a Red status, states the county PDF change plainly, and omits the unconfirmed June 19 date rather than framing a multi-week slip as Green or setting a date engineering has not committed to.*
*Fill in the bracketed `[date]` and `[owner]` placeholders before sending.*
