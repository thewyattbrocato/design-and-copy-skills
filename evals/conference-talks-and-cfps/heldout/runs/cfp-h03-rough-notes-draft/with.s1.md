## Title options

1. **When PgBouncer Eats Your LISTEN: Replacing Redis in a Go Feature-Flag Evaluator**
2. **Deleting Redis Without Serving Stale Flags: PostgreSQL LISTEN/NOTIFY Rollout Lessons**
3. **One Fewer Cluster to Page On: Trading Redis for PostgreSQL LISTEN/NOTIFY**

*(Option 1 is the most specific hook for a program committee scanning dozens of infrastructure talks.)*

## Public abstract

Keeping a Redis cluster running just to distribute feature flags adds AWS spend and another dependency that wakes up on-call. Removing it sounds straightforward—until connection pooling and reconnects break quietly.

When we ripped Redis out of Flagstone, our internal feature-flag evaluator, and replaced it with PostgreSQL LISTEN/NOTIFY plus an in-memory cache in each Go service, we got to delete an entire cluster our on-call team had to page on. Getting there meant working through two painful rollout failures: PgBouncer in transaction mode silently swallowing LISTEN, and quiet reconnect drops that left pods holding stale flags.

This session unpacks what actually broke, the guardrails required when a relational database doubles as a notification bus, and where keeping Redis is still the safer call. Aimed at backend and platform engineers working with PostgreSQL-backed services, it assumes basic familiarity with connection pooling and in-process caching, with no prior LISTEN/NOTIFY experience required.

## Takeaways

1. **Diagnose** how PgBouncer in transaction mode silently swallows PostgreSQL LISTEN subscriptions so you catch pooling mismatches before rollout.
2. **Design** reconnect handling and staleness checks for in-memory caches fed by LISTEN/NOTIFY so quiet disconnects do not leave pods serving stale flags.
3. **Compare** the operational trade-offs of retiring a dedicated Redis cluster against running notifications through PostgreSQL, including when keeping Redis is the better choice.

## Reviewer outline & notes

**Timed outline (30 min total — assumes 25 min talk + 5 min Q&A inside the slot)**

- **0–3 min — Flagstone context and why we removed Redis:** Baseline setup (internal feature-flag evaluator across Go services), operational friction (an entire Redis cluster on-call had to page on plus AWS spend), and the replacement shape (PostgreSQL `LISTEN/NOTIFY` + in-memory cache per service). Establishes stakes without turning into an internal system tour.
- **3–8 min — How updates flow and what looked safe on paper:** Propagation path from PostgreSQL to each Go service's in-memory cache, local-read invariants, and the assumptions we carried into rollout—setting up why both failures stayed quiet instead of paging loudly.
- **8–15 min — Rollout failure 1: PgBouncer transaction mode swallowing `LISTEN`:** Why transaction-mode pooling silently drops session-scoped `LISTEN`, how that surfaced during rollout, a ~2-minute failure repro (live demo or recorded terminal clip—TBD), and `[add the exact pooling/connection fix shipped in Flagstone]`. Gets the largest block because it is the most common surprise for teams adopting `LISTEN/NOTIFY`.
- **15–21 min — Rollout failure 2: Quiet reconnect drops and stale flags:** How dropped connections left pods holding stale flag state in memory, why basic reconnect logic misses lost notifications, and `[add the exact detection/resync pattern shipped in Flagstone]`.
- **21–24 min — Outcomes and when not to do this:** Retiring the Redis cluster and eliminating its on-call pages, `[add verified before/after p99 latency and monthly AWS cost drop once confirmed by FinOps—or remove dollar claims if unapproved]`, plus conditions where keeping Redis is still the right trade-off (such as high update fan-out or teams that cannot absorb extra PostgreSQL connection and coordination load).
- **24–25 min — Wrap-up:** A compact go/no-go checklist attendees can run before deleting a cache cluster.
- **25–30 min — Q&A** *(inside the 30-minute slot).*

**Notes to organizers**

- **How this differs from a generic intro:** Most "replace Redis with Postgres" talks stop at a happy-path `LISTEN/NOTIFY` example. This session centers on the two silent rollout failures we actually hit and the limits of the approach.
- **Direct ownership & evidence:** I worked directly on the Flagstone migration and rollout `[confirm exact role, e.g., led design, paired on rollout, or owned on-call]`. Exact p99 latency and monthly AWS savings are pending FinOps verification and will be added (or omitted if not approved for external sharing) before delivery.
- **Demo format (pending):** Still deciding between a live demo and recorded terminal clips for the PgBouncer/reconnect repro `[lock choice before submitting]`. If I use recorded clips, it is specifically to keep the failure walkthrough reliable inside the 30-minute window.
- **No vendor pitch:** Flagstone is an internal service, not a product for sale; the talk promotes no vendor tools or hosted services.
- **Slot assumption:** Outline reserves 5 minutes for Q&A inside the 30-minute slot. If Switchyard DevConf runs Q&A separately, I can expand the two failure walkthroughs cleanly.

---

## Pre-submit verification checklist

- **Metrics & FinOps approval:** Pull verified before/after p99 latency and monthly AWS cost drop from FinOps; confirm whether exact cost figures are cleared to share externally (otherwise stick to the qualitative cluster/on-call impact).
- **Exact remediation details:** Fill in the specific fixes shipped in Flagstone for PgBouncer transaction mode and quiet reconnect drops inside the reviewer outline (and remove all `[...]` placeholders before submitting).
- **Ownership line:** Specify your exact role on Flagstone in the reviewer note (and note briefly if this is your first external talk, if applicable).
- **Demo choice:** Decide between a live demo and recorded terminal clips (recorded clips are lower-risk for reproducing silent pooling/reconnect failures in a 30-minute slot) and update the reviewer note.
- **Speaker bio:** Write a short third-person bio separately before submitting, anchored to hands-on work relevant to Flagstone.
- **Form rules & Switchyard DevConf details:** Verify track fit, audience-level label, exact character/word limits (these drafts were not checked against a form cap), and whether Q&A sits inside or after the 30 minutes.
- **Internal approvals & links:** Confirm approval to name `Flagstone` and describe the AWS/PgBouncer setup externally, and only add supplemental repo/blog links that are actually live and public.
