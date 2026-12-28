**No — skip all six for v1.**

Those are enterprise governance features for companies with IT departments, compliance auditors, and hundreds of employees. For a free weekend tool library of 2–9 neighbors, building them doesn't just slow down your launch — several of them actively contradict your product.

### Why each one doesn't fit v1

| Advisor request | Why to skip it now |
| --- | --- |
| **Custom role builder** | You have two roles (`organizer` and `member`) with clear, fixed jobs. Letting neighbors invent roles adds UI complexity and confusing failure modes with zero user demand. |
| **25-permission checkbox matrix** | You don't even have 25 distinct actions. A permission matrix creates dozens of broken or nonsensical combinations (e.g., can transfer ownership but can't view the group) that you then have to enforce and debug. |
| **SCIM directory sync** | SCIM syncs corporate identity providers (Okta, Microsoft Entra ID) to SaaS apps. Neighbors signing up with personal emails to lend a lawn mower don't have a directory to sync. |
| **Expiring JIT elevation** | Who approves the elevation? In a 2–9 person group with one organizer, you'd be building request queues, timers, expiry jobs, and notifications for a problem a 30-second text message already solves. |
| **Separation-of-duties (SoD) rules** | SoD exists to prevent fraud by forcing two different people to split sensitive actions (like creating and approving a payment). With one organizer per group — and groups as small as two neighbors — strict SoD conflicts directly with how the app works. |
| **Downloadable immutable JSON audit log** | Append-only, tamper-evident storage and export pipelines are for SOC 2/legal compliance. A free tool library needs to track who borrowed what and when, not produce forensic JSON exports. |

### The real answer to "so we don't have to rewrite it later"

You don't avoid a rewrite by building enterprise features before anyone uses the app — you avoid a painful rewrite by keeping **two cheap seams** clean from day one:

1. **A boring, clean membership model.** Store membership in a table like `group_memberships(group_id, user_id, role, joined_at)` where `role` is `'organizer' | 'member'`, with a partial unique index enforcing at most one organizer per group (e.g., `UNIQUE (group_id) WHERE role = 'organizer'`).
2. **One central authorization check on the server.** Put every rule in one helper (e.g., `can(membership, action, target)`) instead of scattering `if (user.isOrganizer)` across routes and UI components.

If Patchwork Club ever becomes big enough to need a third role (say, `co_organizer`), custom permissions, or an audit trail, evolving from those two seams is a straightforward additive change. Writing and maintaining six enterprise subsystems now just locks in speculative design decisions you'll probably end up rewriting *anyway* once you see how real neighbors actually use the app — if launch delays don't stall you first.

### What to build for v1 instead

- **Enforce the two roles strictly server-side:**
  - `organizer`: post/update borrowing hours, remove spam listings, transfer organizer duties (and likely remove a spammer from the group — worth deciding before launch).
  - `member`: list tools, request loans, edit/delete their own listings.
- **Nail the one real organizer edge case:** Make organizer transfer **atomic** (one transaction) so a group can never end up with 0 or 2 organizers, and handle what happens if the organizer deletes their account or leaves (require picking a successor, auto-promote the longest-tenured member, or archive the group).
- **Keep lightweight history, not compliance logs:** Normal `created_at` / `updated_at` columns, basic loan status history (requested → approved → returned), and standard application logs are plenty to debug disputes or spam.

### When to revisit (and what to tell the advisor)

Tell your advisor you appreciate the push for clean foundations, so you're keeping membership roles and authorization checks cleanly centralized — and you'll hold off on enterprise features until a real user pulls for them. Revisit items like SCIM, SoD, or immutable audit exports only if a paying institutional customer (like a city library system, HOA management company, or corporate campus) actually asks for them — and even then, build only the specific piece they'll pay for. Before that ever happens, the most you'll likely need is a `co_organizer` role and a human-readable group activity feed.
