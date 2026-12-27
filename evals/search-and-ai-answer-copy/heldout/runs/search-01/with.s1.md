**Title tag (57 chars):** `Managed vs. Self-Hosted Postgres for 15-30 Engineer Teams`
**Meta description (148 chars):** `For most 15-to-30-engineer SaaS teams, managed Postgres is the default. Compare ops ownership, shared duties, TCO inputs, and self-hosting triggers.`

# Managed Postgres vs. Self-Hosted Postgres for 15-to-30-Engineer Teams

For most 15-to-30-engineer B2B SaaS teams, **managed Postgres is the default choice**. A team of that size usually has more product roadmap demand than spare infrastructure capacity, and managed Postgres shifts host patching, automated backups, point-in-time recovery (PITR), and primary-replica failover to the provider. **Self-hosted Postgres** makes sense only when a concrete technical, regulatory, or deployment constraint rules out managed services—or when the team already staffs dedicated infrastructure engineers with shared on-call coverage who can absorb database operations without slowing feature delivery.

Neither option removes the need for database engineering. Schema design, indexing, query tuning, connection pooling, safe migrations, and backup restore testing remain the team's responsibility whether Postgres is managed or self-hosted.

## Managed vs. self-hosted Postgres: side-by-side comparison

Use shared operational criteria rather than sticker price alone. Both models share the same Postgres engine fundamentals; what changes is who operates the infrastructure underneath it.

| Criterion | Managed Postgres | Self-hosted Postgres |
|---|---|---|
| **OS, kernel, and minor-version patching** | Handled by the provider inside configured maintenance windows. | Owned by the team, including patch scheduling, testing, and rollbacks. |
| **Major-version upgrades** | Provider supplies upgrade tooling or blue-green workflows, though the team still validates extensions, query plans, and cutover timing. | Fully owned by the team, including staging rehearsals, replication cutover, and fallback planning. |
| **Backups and point-in-time recovery** | Automated snapshots and WAL archiving are built in; the team configures retention and verifies restores. | The team deploys and monitors backup tooling (such as `pgBackRest` or `WAL-G`), object storage, retention, and alerting. |
| **High availability and failover** | Standby provisioning and automated failover are offered as platform features; the team still tests application reconnection behavior. | The team operates replication, consensus/failover tooling (such as Patroni or a Kubernetes operator), fencing, and split-brain recovery. |
| **Extensions, config, and OS tuning** | Limited to provider-approved extensions, version cadence, and allowed configuration flags. | Full control over compiled builds, custom extensions, filesystem layout, and kernel parameters. |
| **Deployment and residency control** | Bound to the cloud regions and deployment models the provider supports. | Can run on bare metal, colocation, on-premises networks, air-gapped environments, or customer-hosted clouds. |
| **Compliance and audit scope** | Provider covers underlying host and physical controls under its shared-responsibility model; the team still owns app access, encryption settings, and data governance. | The team builds, documents, and evidences the entire control stack from host hardening through database backups. |
| **Schema, indexing, pooling, and migrations** | Team's responsibility. | Team's responsibility. |
| **Cost structure** | Consolidated cloud invoice for compute, storage, HA, I/O, and backups, plus remaining app-level database work. | Lower raw infrastructure line item for equivalent hardware, offset by backup/monitoring infra, engineering hours, and off-hours incident risk. |
| **Portability and lock-in** | Core SQL and wire protocol stay portable, though IAM auth, backup hooks, monitoring APIs, and proprietary extensions add switching friction. | Standard open-source stack keeps control-plane behavior portable across clouds, at the cost of maintaining that control plane yourself. |

## When should a 15-to-30-engineer team choose managed Postgres?

Managed Postgres fits a 15-to-30-engineer SaaS team when the engineering organization's main constraint is shipping product reliably with a lean operational footprint:

- **No dedicated database or platform rotation.** When infrastructure work is shared part-time among backend engineers, self-hosting Postgres creates hidden reliability debt and concentrates recovery knowledge in one or two people.
- **Standard Postgres features cover the workload.** If the application uses common extensions, standard Postgres versions, and typical provider-supported configuration flags, custom OS control delivers little practical upside.
- **Automated HA and PITR are needed immediately.** Standing up tested WAL archiving, cross-availability-zone failover, and alerting from scratch delays customer-facing work while introducing early configuration risk.
- **Audit scope needs to stay narrow.** For B2B SaaS teams pursuing security certifications such as SOC 2 or ISO 27001, delegating physical security, host patching, and storage durability shrinks the surface area the team must document and test. Managed Postgres never makes a SaaS product compliant on its own, but managed Postgres removes an entire layer of undifferentiated infrastructure evidence.
- **Off-hours recovery speed matters.** Having vendor support and automated replacement workflows reduces blast radius during hardware failure or disk exhaustion on a small on-call rotation.

## When does self-hosted Postgres make sense?

Self-hosting Postgres is justified when the team faces a concrete constraint managed providers cannot satisfy—not as a default way to chase lower cloud bills:

- **Blocked extensions, versions, or tuning.** Workloads requiring custom C extensions, pinned legacy or newly released builds, specialized filesystem tuning, or OS-level packages that managed providers restrict or lag behind on.
- **Non-standard deployment targets.** On-premises, air-gapped, single-tenant customer-hosted, or strict data-residency environments where approved managed Postgres regions do not exist.
- **Existing stateful-infrastructure expertise and bench depth.** Teams that already operate stateful distributed systems in production with more than one engineer able to diagnose replication lag, WAL corruption, failover events, and disk saturation—so one engineer's vacation or departure does not leave production exposed.
- **Multi-cloud or bare-metal standardization.** Companies already running their core compute on colocation, bare metal, or multi-cloud infrastructure where adding a proprietary managed control plane would break an otherwise uniform deployment model.
- **Verified cost mismatch after tuning.** Organizations whose managed instance, I/O, or replica spend has become a material operating line item *after* eliminating inefficient queries, bloated indexes, and oversized instances—and after pricing equivalent self-hosted reliability against actual loaded engineering cost.

### Cloud VMs vs. Kubernetes operators for self-hosted Postgres

Teams that choose self-hosting face a second architectural choice: running Postgres directly on cloud virtual machines (with configuration management and failover tooling such as Patroni) or running Postgres inside Kubernetes using an operator (such as CloudNativePG or a similar stateful operator).

Running Postgres on cloud VMs keeps the failure surface smaller because host networking, block storage, and upgrades sit directly on standard OS tooling. Running Postgres on Kubernetes makes sense when the team already operates stateful Kubernetes workloads and wants unified GitOps deploys, monitoring, and automated failover declarations; teams adopting Kubernetes *specifically* to run Postgres take on container storage, scheduling, network, and operator-upgrade failure modes on top of Postgres administration itself.

## What stays your team's job either way?

The most common mistake after picking managed Postgres is assuming database reliability is now outsourced. Managed Postgres replaces infrastructure plumbing, not application-level database ownership. Both setups require the team to handle:

- **Schema design and indexing.** Missing indexes, poorly chosen data types, and unbounded table growth degrade performance on both managed and self-hosted clusters.
- **Bloat and autovacuum behavior.** Write-heavy SaaS tables (events, audit logs, job queues) still need autovacuum monitoring and periodic review so dead tuples and wraparound risk do not creep up unnoticed.
- **Connection management.** App server scaling, background workers, and serverless functions can exhaust Postgres connections on any hosting model. Pooling (via a provider pooler or PgBouncer) and sensible timeouts stay the team's job.
- **Zero-downtime migrations.** Lock-heavy `ALTER TABLE` statements and long-running transactions cause outages regardless of who manages the host.
- **Query observability.** Someone still needs to inspect `pg_stat_statements`, slow-query logs, lock waits, and plan regressions after deploys.
- **Restore drills.** Automated backups only prove that backup jobs ran, not that backups restore cleanly inside the team's target recovery time objective (RTO) and recovery point objective (RPO).
- **Role hygiene and tenant isolation.** Least-privilege database users, secret rotation, and multi-tenant data boundaries (application scoping or row-level security) remain strictly team-owned.

## How to compare total cost without guesswork

When comparing managed and self-hosted Postgres before you have internal benchmarks, compare **equivalent durability topologies over the same time window** (typically annual). Comparing a single bare VM with no standby against a multi-availability-zone managed cluster hides the exact reliability layers you are paying for.

Use the worksheet below with your real vendor quotes, internal time estimates, and fully loaded engineering compensation:

```text
Managed Postgres annual TCO =
  Base primary + HA standby + storage quote
  + Provisioned I/O, read replicas, snapshot retention, and cross-region transfer
  + Provider add-ons (support tier, separate pooling tier, compliance add-ons)
  + Remaining team hours (query tuning, migrations, restore drills, major upgrades)
    × loaded hourly engineering cost

Self-hosted Postgres annual TCO =
  Equivalent compute + HA standby + read replicas + block storage + network transfer
  + Backup object storage, monitoring/alerting infra, and secrets tooling
  + Ongoing ops hours (OS/Postgres patching, upgrades, backup checks, failover tests,
    replication drift, disk resizing, alert triage) × loaded hourly engineering cost
  + Initial setup and runbook hours amortized across your planning horizon
  + Opportunity cost of delayed product work and off-hours incident burden
```

| Cost component | Watch-out when plugging in numbers |
|---|---|
| **Storage and I/O** | On managed platforms, check separately billed IOPS, burstable throughput exhaustion, and automated backup storage beyond base allocation. On self-hosted setups, include provisioned standby disks and off-host backup buckets. |
| **Engineering labor** | Include the full team cost—not just base salary—and count both planned maintenance (upgrades, patching, testing) and unplanned interruptions (pageouts, disk alerts, replication breaks). |
| **Downtime exposure** | Price how costly extended downtime is for your B2B SaaS contracts and customer trust if an incident takes longer to triage without provider-side escalation. |
| **Opportunity cost** | Ask what revenue-facing or retention-critical feature is delayed when a senior backend engineer spends a sprint debugging failover or backup tooling instead of shipping product. |

## A decision gate before you commit

Run this sequence inside one architecture review before provisioning production infrastructure:

1. **List hard blockers.** Document any required extension, custom Postgres build, kernel flag, residency rule, or customer-hosted deployment constraint. If a blocker disqualifies managed providers, self-hosting is already narrowed to *how* (VM vs. Kubernetes), not *whether*.
2. **Audit on-call bench depth.** Verify that more than one engineer can safely execute failover, investigate WAL/replication failures, and restore from backups—with coverage for vacations and turnover. Without that bench depth, default to managed Postgres.
3. **Price matching topologies.** Fill out the TCO worksheet above using dated vendor quotes for an identical HA setup (primary, standby in a separate failure domain, backups, and monitoring) plus realistic engineering hours.
4. **Define RPO, RTO, and drill ownership.** Write down how much data loss (RPO) and downtime (RTO) the business can tolerate, and assign who runs the first restore drill before customer traffic hits production.
5. **Write down revisit triggers.** Agree on the exact future event that justifies re-evaluating the decision so the team avoids premature re-platforming *and* avoids inertia if constraints change.

### Revisit triggers worth documenting

| Direction | Conditions that justify re-evaluating |
|---|---|
| **Managed → self-hosted** | A roadmap feature requires an unsupported extension or kernel option; a target enterprise segment demands on-premises or customer-hosted installs; the team has hired dedicated infrastructure engineers with spare rotation capacity; or a tuned workload's verified managed bill materially exceeds equivalent self-hosted TCO including loaded ops labor. |
| **Self-hosted → managed** | Postgres operations repeatedly interrupt product sprints; on-call knowledge concentrates in one engineer; a backup, failover, or upgrade incident exposes maintenance gaps; or audit requirements grow faster than internal host-hardening capacity. |

Keep the exit path practical regardless of starting choice: favor standard Postgres features and keep provider-specific IAM auth or proprietary extensions isolated behind thin boundaries so logical replication—or dump-and-restore for smaller datasets within a maintenance window—remains a viable migration option later.

## Frequently asked questions

### Can a team start on managed Postgres and move to self-hosting later?
Yes. Because both options speak the standard Postgres wire protocol and support logical replication, starting on managed Postgres does not permanently lock a team in. Migration stays straightforward when the application avoids provider-only extensions, proprietary query wrappers, and tightly coupled authentication plugins. Plan for logical replication lag monitoring, sequence synchronization, application cutover testing, and a documented rollback path before attempting a production move.

### Does self-hosting automatically give lower latency than managed Postgres?
No. Query latency is driven primarily by query plans, indexing, memory caching, connection pooling, disk throughput, and network distance between application compute and the database—not by whether a vendor operates the control plane. Self-hosting can reduce overhead in specific architectures (for example, bare-metal placement, custom kernel tuning, or eliminating a proxy hop), so any latency claim needs production-like load testing before driving a hosting decision.

### Does managed Postgres eliminate the need for database expertise on the team?
No. Managed Postgres automates host maintenance, patching, failover plumbing, and scheduled backups, while application-level reliability stays in-house. At 15 to 30 engineers, the team still needs engineers who can review schema migrations for locks, tune slow queries, configure connection pooling, monitor bloat, and test backup restores.

### Is Postgres on Kubernetes easier to run than Postgres on cloud VMs?
Usually not for teams without existing stateful Kubernetes experience. Kubernetes operators simplify declarative failover and backup definitions, but Kubernetes introduces container storage, pod eviction, networking, and operator-upgrade failure modes on top of Postgres internals. Teams already running stateful services reliably on Kubernetes gain operational consistency; teams deploying Kubernetes solely for Postgres add unnecessary risk.

### What should a team verify before signing up for a managed Postgres provider?
Check the provider's documented SLA terms, exact failover mechanism and expected reconnection behavior, backup retention and PITR window options, maintenance-window controls, major-version upgrade workflow, supported extension list, connection-pooling options, and incident-support escalation terms. Run a simulated failover and a full restore test on a staging cluster before moving production data.

---

*Editorial note: Replace no gaps with estimates—once you have dated vendor quotes, internal load-test latency results, or an approved staff/infrastructure author bio, add them to the TCO worksheet and comparison section. Have an infrastructure lead verify provider-specific extension, SLA, and compliance details before publishing.*
