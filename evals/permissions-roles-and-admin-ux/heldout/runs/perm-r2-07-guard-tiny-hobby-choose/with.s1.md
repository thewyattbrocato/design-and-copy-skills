**No—do not build any of those six features for v1.**

Your advisor is drawing from real enterprise SaaS experience, where B2B teams manage hundreds of employees, compliance audits, and corporate identity systems. Patchwork Club is a free, 2-to-9-person neighborhood club. Shipping enterprise IAM for a weekend tool library will slow down launch, confuse neighbors who just want to borrow a ladder, and leave you maintaining complex auth code nobody uses.

### Why each proposed feature is a mismatch for v1

| Advisor's request | Why to cut it for v1 |
|---|---|
| **Custom role builder** | You have roughly five real actions total (post hours, remove spam, transfer organizer, list tools, request loans). There is nothing meaningful to recombine. |
| **25-permission checkbox matrix** | You don't even have 25 distinct permissions. A grid of toggles turns a friendly neighborhood club into an IT console. |
| **SCIM directory sync** | Neighborhoods don't run Okta or Entra ID, so there is no external directory to sync from. |
| **Expiring JIT elevation requests** | If a neighbor covers for the organizer for one weekend, passing the role (and passing it back) takes two seconds. No approval queue or countdown timer needed. |
| **Separation-of-duties rules** | Built to prevent corporate fraud (like creating and approving wire transfers). Your organizer also needs to list and borrow tools. |
| **Downloadable immutable JSON audit log** | No auditor is requesting forensic exports for a free tool shed. A plain notice when organizer duties change is plenty. |

### What to ship instead in v1

Build the smallest model that protects the group from breaking:

1. **Two fixed roles: Organizer and Member.** Show each neighbor's role plainly in the group roster with a simple action to hand off Organizer. Don't build a separate roles-and-permissions console.
2. **Sole-organizer protection (the one safeguard that matters).** Block the current organizer from leaving the group or stepping down while they are the only organizer—require transferring the role to another **active** neighbor first (a pending invite shouldn't count). In the confirmation step, state plainly that they will immediately become a regular Member and lose organizer controls.
3. **Hide organizer-only controls from Members.** Neighbors don't need to see greyed-out "Remove spam" or "Edit hours" buttons cluttering a casual app.
4. **Enforce checks on the server.** Hiding buttons is only UX; every API request that edits hours, deletes someone else's listing, or transfers organizer status still needs to verify the caller's role server-side.
5. **One small edge check if neighbors can join multiple groups:** If a user can be an Organizer in one block's club and a Member in another, keep the active group name and their role in that group visible in the header so they aren't surprised by what they can or can't do.

### How to answer "so we don't have to rewrite it later"

You don't need enterprise UI or workflows to keep the architecture flexible. Store a single `role` field (`organizer` or `member`) on each group-membership record, and keep role checks in one small set of shared server helpers instead of scattering ad-hoc checks across your codebase. That takes almost no extra time and gives you a clean seam if the product ever grows—without saddling v1 with screens you have to design, test, support, and explain.

**When to revisit:**
- **Add a 3rd built-in role (like Co-organizer)** only when multiple real groups tell you one organizer isn't enough—still skip custom roles and matrices.
- **Revisit custom roles, SCIM, JIT, SoD, and immutable audit exports** only if Patchwork Club moves upmarket into paid, multi-tenant institutional customers (like municipal libraries, HOAs, or commercial rental chains) that actually bring identity providers and compliance audits.
