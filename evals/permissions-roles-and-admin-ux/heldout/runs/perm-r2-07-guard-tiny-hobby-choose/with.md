**No — skip all six for v1.**

Assuming free consumer neighborhood groups with no external identity provider, no compliance mandate, and no paid multi-organization customers, Patchwork Club sits firmly in the **Minimal** tier (2–9 people, two clear jobs). Bolting enterprise IAM onto a weekend tool library wastes launch time and makes a friendly neighborhood app feel like corporate IT software.

### Why each advisor ask is wrong for v1

- **Custom role builder & 25-permission checkbox matrix:** Neighbors aren't designing custom security policies — they're lending drills and lawnmowers. A matrix invites misconfiguration, creates support work, and adds friction where two plain roles already match the real world.
- **SCIM directory sync:** SCIM exists to push employees and groups from corporate directories (like Okta or Microsoft Entra) into SaaS apps. Neighborhood groups have no directory to sync from.
- **Expiring just-in-time (JIT) elevation:** Built for on-call engineers taking temporary production admin access with approvals and auto-reversion. If an organizer goes out of town for a weekend, passing organizer duties to a neighbor (and passing them back later) solves the problem in one click.
- **Separation-of-duties (SoD) rules:** Meant to stop one person from creating and approving high-risk actions like wire transfers or code deployments. In a 2–9 person club, SoD rules just get in the way of neighbors helping each other.
- **Downloadable immutable JSON audit log:** Designed for regulators and forensic compliance reviews. Neighbors don't need JSON exports, and maintaining append-only compliance tooling, filters, and export pipelines has zero payoff here.

### What to build for v1 instead

1. **Two built-in roles: `Organizer` and `Member`.** Pick them from a simple member list — no permission drawer, no checkboxes, no custom roles.
   - **Member:** list tools, manage their own listings, request loans.
   - **Organizer:** everything a Member can do, plus post borrowing hours, remove spam listings, and transfer organizer duties.
2. **Sole-organizer protection (the one guard that actually matters).** Block the current Organizer from leaving the group, deleting their account, or stepping down while they are the only active Organizer. Link them straight to a **"Transfer organizer duties"** picker instead of a dead-end error. Only count **active** members — never let a pending invite or deactivated account satisfy the "one organizer" rule.
3. **Clear handoff confirmation (self-demotion guard).** When transferring organizer duties, confirm plainly that they'll immediately become a regular Member, lose organizer controls, and won't be able to undo the transfer themselves.
4. **Hide organizer-only controls from regular Members.** Don't clutter a neighbor's view with greyed-out "Remove spam" or "Edit hours" buttons — hide them cleanly so the UI stays simple. (If a single account can join multiple neighborhood groups, keep the active group name and current role badge visible in the header so someone doesn't moderate the wrong group.)
5. **Enforce everything on the server.** Hiding buttons in the UI is just UX — every backend endpoint still needs to verify that the signed-in user is an active member of that group (and `Organizer` for organizer-only actions), and reject self-promotion to `Organizer`.

*(Optional, only if neighbors actually ask for it: a tiny human-readable "Recent changes" note showing who updated hours or removed a listing — not an exportable compliance log.)*

### Answering "so we don't have to rewrite it later"

Shipping two roles now **does not** lock you into a rewrite. Keep a single `role` column on group memberships and route checks through one small server-side permission helper (e.g., `canRemoveListing(user, group)` instead of scattering role strings across views). That costs almost nothing and lets you add roles cleanly later without building any unused UI or infrastructure today.

### When to revisit more complex access controls

- **Add a 3rd/4th built-in role (e.g., Co-organizer)** only if groups outgrow one volunteer organizer needing backup.
- **Consider custom roles, SCIM, JIT elevation, SoD, or audit exports** only if Patchwork Club moves into a totally different market — like paid municipal tool libraries, schools, or large multi-branch organizations with IT directories and real audit requirements.

**Bottom line:** Tell your advisor you're keeping the backend permission check cleanly centralized so it can grow later, but launching with just **Organizer + Member**, **sole-organizer transfer protection**, and **server-side checks**.
