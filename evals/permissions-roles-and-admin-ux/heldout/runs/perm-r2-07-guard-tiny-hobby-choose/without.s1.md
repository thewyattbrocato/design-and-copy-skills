**No—do not build any of those six features for v1.**

Those are enterprise B2B IAM and compliance features designed for organizations with hundreds or thousands of employees, corporate IT departments, formal audit requirements, and insider-threat models. Patchwork Club is a free, high-trust app for 2 to 9 neighbors lending drills and ladders on weekends. Building that stack now delays launch, bloats every future feature, and makes the product confusing for normal users.

---

### Why each item fails the v1 test

| Advisor's request | Why to skip it for v1 |
|---|---|
| **Custom role builder** | You have two roles (`organizer`, `member`) and three organizer actions. A role builder adds schema, UI, and testing overhead with zero user value. |
| **25-permission checkbox matrix** | You don't have 25 distinct actions, and neighbors do not want to decipher a permission grid to start a tool library. |
| **SCIM directory sync** | Neighborhood groups don't have Okta, Entra ID, or a corporate directory. They join with an invite link and an email address. |
| **Expiring JIT elevation requests** | If an organizer goes out of town, handing the role to a neighbor—and handing it back—is one action. No approval queues, timers, or expiration jobs needed. |
| **Separation-of-duties (SoD) rules** | Built to stop corporate fraud (e.g., creator can't approve their own invoice). In a 2-person group, SoD rules literally break the app; in a 9-person group, they're pure friction. |
| **Downloadable immutable JSON audit log** | Heavy compliance plumbing (append-only guarantees, export pipelines, schema versioning) for a problem your users don't have. |

---

### The "so we don't have to rewrite it later" trap

This argument sounds disciplined, but it works backwards at v1:

- **Your real risk isn't a future refactor—it's failing to launch or losing neighbors to complexity.** Migrating a simple `role` field later is a manageable engineering task; spending months building IAM infrastructure before validating whether neighbors actually use the app is fatal.
- **You'll probably design the wrong abstraction anyway.** Real usage might reveal you need a `co_organizer` role, a "pause group while on vacation" toggle, or listing-level approval settings—none of which match a corporate RBAC matrix.
- **Every permission system charges ongoing rent.** Custom roles, JIT timers, and SoD rules touch every endpoint, query, test, and UI state you build from day one.

---

### What to build instead for v1

You can stay clean and easy to evolve at a fraction of the cost:

1. **A minimal membership model:** A `group_memberships` table with `(group_id, user_id, role)` where `role` is strictly `organizer` or `member` (with a unique partial index or transaction invariant enforcing one organizer per group).
2. **One centralized authorization helper:** Put all checks in server-side functions like `canManageHours(user, group)`, `canRemoveListing(user, listing)`, and `canTransferOrganizer(user, group)` instead of scattering `if (user.role === 'organizer')` across routes and UI components. That single seam gives you 90% of the "don't paint ourselves into a corner" safety.
3. **Simple resource ownership:** Members manage their own tool listings and loan requests; the organizer posts borrowing hours, removes spam listings, and can transfer organizer duties.
4. **Atomic organizer handoff:** One transaction that promotes the chosen neighbor to `organizer` and demotes the outgoing organizer to `member`. Require the sole organizer to hand off duties (or archive the group) before leaving.
5. **Lightweight transparency instead of compliance logging:** Standard `created_at` / `updated_at` timestamps and, if neighbors actually want visibility, a tiny group activity list ("Maya removed a spam listing," "Ben became organizer")—not immutable JSON exports.
6. **Invite links + simple auth:** Email/magic-link sign-in and a group invite link that the organizer can rotate if it gets shared too widely.

---

### When to revisit

- **Add a `co_organizer` role** only when real groups repeatedly report that one organizer is a bottleneck.
- **Build enterprise IAM/compliance features** (SSO/SCIM, custom roles, audit exports) only if you deliberately pivot to paying institutional customers—like municipalities, universities, HOAs, or libraries—that actually ask for them and pay for the complexity.

If you need to push back on the advisor, keep it short: agree that those patterns fit enterprise SaaS, point out that Patchwork Club serves 2–9 neighbors with two roles, and note that isolating permission checks behind a single helper keeps the door open to expand later without holding up v1.
