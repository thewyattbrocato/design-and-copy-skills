# Managed Postgres vs. self-hosted Postgres for a 15-to-30-engineer team

## Short answer

**For most 15-to-30-engineer B2B SaaS teams, managed Postgres should be the default for production.** The binding constraint at this size is rarely whether your engineers know how to install or tune PostgreSQL—it is whether you have redundant, ongoing on-call ownership for backups, failover, patching, and major-version upgrades without pulling product engineers off the roadmap.

Self-hosted Postgres earns its keep only when a concrete constraint blocks managed Postgres **and** at least two engineers can independently share database operations:

- You require a custom PostgreSQL build, patch, OS/kernel parameter, or extension your managed provider does not allow.
- Regulatory, data-residency, on-premises, air-gapped, or customer-hosted (BYOC) rules prevent using a managed cloud service in your target environment.
- Your own apples-to-apples total cost model—including HA standbys, backup storage, tooling, and engineering labor—shows sustained savings large enough to justify dedicated ownership.
- Your team already runs stateful production infrastructure with tested failover and on-call depth and has spare capacity to absorb Postgres.

*Scope note: This guide intentionally omits generic cost percentages and latency benchmarks. Those figures depend on your workload, cloud region, HA topology, and team structure; the worksheet and benchmark protocol below show how to measure them on your own environment.*

---

## At 15 to 30 engineers, on-call coverage binds before technical skill

A team with 15 to 30 engineers sits in an awkward middle ground. You are past the founding stage where losing a database is a small inconvenience, and enterprise buyers are likely starting to ask for uptime commitments, disaster-recovery evidence, and security compliance (such as SOC 2 or ISO 27001). Yet you probably do not have a dedicated database-reliability team—most organizations in this band have zero to a couple of general platform or infrastructure engineers covering CI/CD, networking, observability, security, and cloud costs all at once.

Setting up a self-hosted PostgreSQL cluster is straightforward. Keeping it healthy in year two—when the engineer who built it takes vacation, leaves the company, or is asleep during a failed failover—is what creates operational risk.

The real readiness bar is not total engineering headcount. It is the **two-person rule**: you need at least two engineers who have personally rehearsed point-in-time restores, forced failovers, disk expansion, and major-version upgrades on the exact stack you run in production. Without that redundancy, self-hosting creates a single point of human failure behind your primary source of truth.

---

## Where managed and self-hosted Postgres actually differ in daily operations

Neither option eliminates PostgreSQL work. On both managed and self-hosted Postgres, your team still owns schema design, indexing, query tuning, migrations, bloat awareness, and capacity planning. What changes is who owns the layers beneath SQL—and how much control you get in exchange.

| Dimension | Managed Postgres (cloud or specialist provider) | Self-hosted Postgres (VMs or Kubernetes) |
|---|---|---|
| **Backups & point-in-time recovery (PITR)** | Automated base backups, WAL archiving, and point-in-time restore flows built in. You still need to configure retention and periodically test restores. | Full control over backup tooling (such as pgBackRest or Barman), encryption, and cross-account/immutable object storage—but you build, monitor, and verify every job yourself. |
| **High availability & failover** | Standby provisioning, health checks, and automated failover are managed by the provider. | Requires a consensus-backed orchestrator (such as Patroni with etcd/Consul, or a mature Kubernetes operator like CloudNativePG) plus explicit fencing and rejoin testing to avoid split-brain. |
| **Patching & major-version upgrades** | Minor patches roll out automatically in maintenance windows; major-version upgrades are orchestrated with provider tooling (though still require pre-flight checks and app testing). | You choose exact release timing, minor versions, and upgrade method (`pg_upgrade` or logical replication cutover). Zero forced maintenance windows—and zero safety net if a runbook breaks. |
| **Connection pooling & read scaling** | Many providers offer built-in poolers and one-click read replicas. Options and pooling modes vary by provider. | Deploy and tune PgBouncer or an equivalent yourself (and account for transaction-pooling limits on prepared statements, advisory locks, and `LISTEN`/`NOTIFY`). Full freedom over replica topology and cascading replication. |
| **Extensions, custom builds & OS tuning** | Restricted to an allowlist of extensions, versions, and safe Postgres/OS flags. **Self-hosted wins here** when you need something blocked. | Unrestricted access to custom C extensions, patched builds, filesystem choices, kernel parameters, huge pages, and local NVMe layouts. |
| **Deployment boundaries & compliance** | Limited to regions, cloud accounts, and compliance attestations the provider supports. | Works anywhere you can run compute: on-premises, air-gapped networks, sovereign clouds, or customer-hosted VPCs. |
| **Cost structure** | You pay a bundle covering compute, storage, IOPS, backup retention, replicas, and provider margin. Simple billing; sometimes hits steep storage/IOPS pricing cliffs. | Lower raw unit rates for compute and disk are possible, **plus** hidden costs for standby nodes, cross-AZ traffic, backup storage, observability, tooling, and ongoing engineering labor. |
| **Lock-in & portability** | Standard Postgres wire protocol and data formats remain portable via `pg_dump` or logical replication, though provider-specific IAM auth, proprietary storage engines, and non-standard extensions add switching effort. | Maximum vendor independence across clouds and bare metal, though bespoke Terraform, Ansible, or operator configurations become internal maintenance lock-in. |
| **On-call & bus-factor risk** | Provider absorbs host hardware failure, OS crashes, storage-layer faults, and failover mechanics. Your team handles SQL, app saturation, locks, and schema incidents. | Your team carries both the database-internals burden and the infrastructure/OS/storage/failover burden on every rotation. |
| **Debugging visibility** | No root SSH or full OS telemetry; some low-level filesystem, page-cache, and kernel diagnostics are hidden behind provider dashboards. | Full access to OS metrics, `perf`/`strace`, filesystem internals, raw WAL segments, and unredacted logs. |

*Note: Exact extension lists, backup retention limits, and upgrade mechanics vary by managed provider and PostgreSQL version. Verify against your provider's current documentation before treating a missing feature as a blocker.*

---

## Choose managed by default; self-host only when a concrete trigger applies

### Stay on managed Postgres when these conditions hold

- PostgreSQL is supporting your core product, and shipping customer-facing work beats owning database infrastructure.
- Your team has fewer than two engineers who can share primary/backup on-call for stateful recovery, failover, and upgrades.
- Your required extensions and PostgreSQL version are supported by a mainstream managed provider.
- You have not yet exhausted optimization levers on your existing managed instance (query tuning, indexing, pooling, archiving cold data, or right-sizing storage tiers).
- You want clean audit evidence for backup automation, encryption, patching, and uptime controls without assembling it from custom scripts.

### Self-hosting is justified when at least one real trigger applies

1. **A hard extension or engine blocker.** Your product relies on a custom C extension, a specific extension version, or a modified PostgreSQL build that no viable managed provider offers.
2. **A deployment or sovereignty constraint.** You must deploy into customer-controlled VPCs, air-gapped environments, on-premises hardware, or regions without a compliant managed offering.
3. **Specialized storage or OS-level requirements.** Your workload genuinely requires direct control over local NVMe disks, non-standard replication topologies, or kernel/filesystem settings that managed platforms lock down—and you have verified the bottleneck in testing.
4. **Sustained spend above your labor break-even.** Your managed bill has grown large enough—*after* tuning queries and right-sizing—that moving to self-hosted clears the fully loaded cost of redundant HA infrastructure, tooling, and ongoing engineering maintenance with room to spare.
5. **Existing stateful operations maturity.** Your team already operates production stateful systems reliably, has at least two engineers sharing that rotation, and can add Postgres without starving product work.

### Common reasons teams self-host too early

Watch out for these three traps when the debate comes up internally:

- **"It looks much cheaper on the instance pricing page."** Comparing one bare VM against a Multi-AZ managed database ignores the standby node, backup storage, failover orchestration, and the engineering hours required to operate it.
- **"Our backend team already uses Docker and Kubernetes."** Running stateless web services in containers does not translate directly to managing WAL durability, quorum failover, split-brain recovery, or zero-data-loss storage expansion.
- **"We want to avoid cloud lock-in."** Stick to standard PostgreSQL features, avoid unnecessary proprietary extensions or storage hooks, and standard Postgres stays far more portable than proprietary databases. (Just account for real migration friction: logical replication has caveats around DDL changes, sequences, large objects, and extension parity, so test exit paths early if portability matters.)

---

## Build a real total-cost comparison instead of guessing benchmarks

Skip third-party "self-hosted saves X%" rules of thumb. Plug your own cloud quotes, retention rules, and engineering compensation estimates into a side-by-side worksheet so both options reflect **equivalent reliability** (same HA posture, same backup retention, same region, and same DR target).

| Cost category | What to include | Managed Postgres (monthly) | Self-hosted Postgres (monthly) |
|---|---|---|---|
| **Primary + HA standby compute** | Production primary plus equivalent failover standby in a separate availability zone | `[quote]` | `[quote]` |
| **Read replicas & non-prod DBs** | Analytics/read replicas, staging, preview, and QA environments | `[quote]` | `[quote]` |
| **Storage, IOPS & growth buffer** | Allocated disk, provisioned IOPS/throughput, and headroom for bloat and WAL spikes | `[quote]` | `[quote]` |
| **Backups & PITR retention** | Base backups, continuous WAL archive storage, snapshots, and cross-region copies | `[quote]` | `[quote]` |
| **Networking & egress** | Cross-AZ replication traffic, app-to-DB cross-AZ traffic, backup transfers | `[quote]` | `[quote]` |
| **Tooling & observability** | Metrics/log retention, alerting, secrets management, backup/failover automation | `[quote]` | `[quote]` |
| **Routine engineering maintenance** | Ongoing patching, monitoring, cert rotation, restore drills, incident triage (at fully loaded hourly cost) | `[estimate]` | `[estimate]` |
| **Planned project & upgrade time** | Annualized monthly share of initial build, migration, and major-version upgrades | `[estimate]` | `[estimate]` |
| **Opportunity cost (qualitative or priced)** | Roadmap work delayed when engineers respond to DB incidents or platform upkeep | `[note / estimate]` | `[note / estimate]` |
| **Total comparable monthly cost** | **Sum of equivalent production-grade stack** | **`[sum]`** | **`[sum]`** |

*[Placeholder: Replace the `[quote]` and `[estimate]` fields above with your team's real cloud estimates, instance specs, region, retention policy, and date once collected.]*

### Three mistakes that skew the spreadsheet

1. **Comparing single-node DIY to Multi-AZ managed.** Price both sides for the same failure domain and RPO/RTO requirement.
2. **Ignoring year-two tasks.** Initial provisioning is the smallest part of self-hosting. Price in monthly patching, certificate rotation, disk resizes, autovacuum/bloat emergencies, restore drills, and major-version upgrades.
3. **Treating salaried engineering time as free.** If an infrastructure engineer spends significant time maintaining Postgres, that capacity is no longer available for CI speed, cloud cost reduction, security, or developer productivity.

### How to run an honest latency test if performance drives the debate

If someone argues for self-hosting on latency or throughput, measure it before committing:

- Load a **production-like dataset size** and realistic hot-to-cold working-set ratio—not a tiny table that fits entirely in RAM.
- Match **network placement, TLS, connection pooling, and synchronous/asynchronous HA replication** across both setups.
- Replay realistic **concurrent read/write traffic**, including bursts that trigger checkpointing or autovacuum activity.
- Record **p50, p95, and p99 query latency** plus **failover recovery duration** when you forcibly kill the primary under load.

*[Placeholder: Drop in your measured staging results—workload description, dataset size, Postgres version, p50/p95/p99 latency, failover time, and test date—if you run this benchmark.]*

---

## Test the middle paths before moving production to raw VMs

The choice does not have to jump straight from a default cloud database to hand-managed VMs. Check these lower-risk steps first:

- **Fix database efficiency on your current managed instance.** Add or tune connection pooling, fix missing indexes and N+1 queries, partition or archive cold append-only tables, eliminate idle preview/staging databases, move off bursty storage tiers that throttle under load, and apply committed-use/reserved pricing where workload size is predictable. Bloat and bad queries cost money on self-hosted hardware too.
- **Evaluate a Kubernetes operator—only if you already run production Kubernetes well.** Tools like CloudNativePG automate failover, backups, rolling restarts, and TLS inside Kubernetes. Do **not** adopt Kubernetes solely to host Postgres; that trades one operational burden for two.
- **Consider bring-your-own-cloud (BYOC) or specialist Postgres platforms.** Some managed Postgres vendors run the data plane inside your own cloud VPC while managing the control plane, backups, and upgrades. That addresses certain residency or network-isolation constraints without making you build a DIY failover stack—though you still need to evaluate vendor stability, pricing, and exit paths.
- **Split non-critical workloads first.** Keep primary customer-facing OLTP data on managed Postgres while self-hosting ephemeral CI/test databases, internal staging environments, or disposable analytics scratch pads. You cut lower-value managed spend and prove whether your team actually wants to own Postgres operations before putting production revenue data on it.

---

## Go/no-go checklist before running self-hosted Postgres in production

If your team still plans to self-host production Postgres, treat every item below as a hard gate. Any unchecked box is a signal to stay managed or close the gap before migrating.

### People and ownership
- [ ] At least **two named engineers** can independently execute backup restores, manual failover, and major-version upgrades.
- [ ] On-call expectations, escalation paths, and incident postmortem ownership are written down and accepted by engineering leadership.

### Backups and recovery
- [ ] Automated base backups and continuous WAL archiving write to separate-account or immutable object storage outside the database hosts.
- [ ] You have completed a **full restore drill to a fresh cluster** and recorded actual recovery time (RTO) and data-loss window (RPO)—not just checked that backup cron jobs exited cleanly.

### High availability and connections
- [ ] Automated failover uses consensus-backed orchestration (such as Patroni + etcd/Consul or a vetted Kubernetes operator) and has been tested by terminating the primary under write load.
- [ ] Connection pooling (such as PgBouncer) is configured and tested against your app's use of prepared statements, transactions, advisory locks, and notifications.

### Upgrades, security, and compliance
- [ ] Minor-patch and major-version upgrade procedures (`pg_upgrade` or logical replication cutover) are rehearsed on a production-sized clone, with a clear rollback plan.
- [ ] Encryption in transit (TLS) and at rest, least-privilege roles, automated secret/certificate rotation, OS patching, and required audit logging are in place.

### Observability and operations
- [ ] Alerts cover replication lag, WAL archive lag/failures, disk utilization, transaction-ID wraparound (`age(datfrozenxid)`), lock waits, long-running `idle in transaction` sessions, and autovacuum/dead-tuple growth.
- [ ] Provisioning is reproducible via infrastructure-as-code, runbooks live in version control, and cross-region disaster recovery matches what you promise customers.

---

## Frequently asked questions

### Is self-hosted Postgres always cheaper than managed Postgres for a 15-to-30-engineer team?

No. Raw VM and disk prices are often lower than managed instance rates, but an apples-to-apples comparison must include HA standbys, read replicas, backup/WAL storage, cross-AZ traffic, tooling, and ongoing engineering labor. For many teams in this headcount range, the opportunity cost of maintaining failover, patching, and upgrades wipes out the raw cloud savings.

### When does a growing B2B SaaS team outgrow managed Postgres?

Headcount alone rarely forces a switch; specific constraints do. Teams typically move when they hit blocked extensions or custom build requirements, strict on-premises/air-gapped/BYOC deployment rules, specialized storage or OS tuning needs verified in testing, or sustained spend large enough to fund dedicated, redundant ops ownership.

### How many engineers do you need to safely self-host production Postgres?

Anchor on database-capable on-call depth rather than total company size. As a baseline continuity rule, have at least two engineers who can independently run restores, failovers, and major-version upgrades so one departure, illness, or vacation does not leave production without coverage.

### Should we run Postgres on Kubernetes if our app already runs on Kubernetes?

Only if your team already operates stateful Kubernetes workloads confidently and commits to a mature operator (such as CloudNativePG) with tested backup, restore, failover, and upgrade workflows. Running stateless web apps on Kubernetes does not automatically prepare a team for database durability and storage troubleshooting; dedicated VMs are often simpler to reason about when stateful Kubernetes experience is thin.

### How hard is it to migrate between managed and self-hosted Postgres later?

Standard PostgreSQL keeps your data portable in both directions using `pg_dump`/`pg_restore` or logical replication. Actual migration effort grows with database size, write throughput, downtime tolerance, and reliance on provider-specific features—so sticking to standard extensions and keeping auth/networking abstracted preserves your exit option. (Remember that logical replication has limits around DDL changes, sequences, large objects, and extension parity, so rehearse the cutover before scheduling it.)

### What should we measure before switching to self-hosted Postgres for latency?

Benchmark against a production-sized dataset and realistic hot/cold working-set ratio with matching TLS, connection pooling, cross-AZ placement, and HA replication enabled. Capture p50, p95, and p99 latency under concurrent writes—including checkpoint and autovacuum pressure—plus failover recovery time when the primary dies, rather than testing an empty single-node server.

---

*Publishing notes:*
- **SEO metadata:** Title tag (51 chars): `Managed vs Self-Hosted Postgres for 15–30 Engineers` · Meta description (151 chars): `Decision guide for 15-to-30-engineer SaaS teams weighing managed vs. self-hosted Postgres: tradeoffs, TCO worksheet, triggers, and readiness checklist.` · Suggested slug: `/managed-vs-self-hosted-postgres-15-30-engineers`
- **Optional placeholders:** Fill or remove the two italicized `[Placeholder: ...]` lines in the TCO and benchmark sections before publishing—no other data needs to be added for the post to ship as-is.
