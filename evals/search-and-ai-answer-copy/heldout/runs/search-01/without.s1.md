# Managed Postgres vs. self-hosted Postgres for a 15-to-30-engineer B2B SaaS team

**Short answer:** Default to **managed Postgres** for your primary production database on a 15-to-30-engineer B2B SaaS team. At that size, engineering hours spent building high availability, testing restores, patching operating systems, and covering database on-call usually compete directly with product delivery. Move to **self-hosted Postgres** only when you hit a concrete constraint that managed services cannot satisfy—such as blocked extensions, missing superuser privileges, strict infrastructure sovereignty, predictable high-scale spend where vendor markups clearly exceed your operational cost, or dedicated database/SRE capacity you already pay to maintain.

*Note on scope: This guide avoids generic cost multipliers and latency figures because both depend heavily on instance sizing, storage layout, traffic patterns, and cloud region. Use the comparison framework and cost worksheet below with your own workload data.*

---

## Headcount doesn't decide this—your binding constraint does

Two 20-engineer B2B SaaS companies can sit on opposite sides of this decision and both be right. A 20-engineer team with a small backend group shipping multi-tenant CRUD workflows and no dedicated infrastructure engineer has almost no spare capacity to operate stateful consensus, replication, and backup verification. A 20-engineer team building a database-intensive analytics tool with two experienced infrastructure engineers who already run stateful systems on bare metal may hit managed-service ceilings early.

When evaluating the choice, rank your situation against three constraints rather than engineer count alone:

1. **Operational ownership capacity:** Do you have at least two engineers who can comfortably diagnose replication lag, WAL growth, lock contention, vacuum wraparound, and failover failures—including off-hours?
2. **Hard technical or compliance requirements:** Are you actually blocked by a managed provider's extension allowlist, lack of OS/superuser access, network topology, or data-residency requirement?
3. **Unit economics at real workload scale:** Does the gap between your actual managed-provider quote and a fully loaded self-hosted estimate (including redundancy, backups, tooling, and engineer time) justify taking on the operational surface area?

If your constraint is shipping speed and reliability with a lean platform footprint, managed Postgres fits better. If your constraint is control, specialized extensions, or verified infrastructure spend with staff ready to own it, self-hosting becomes defensible.

---

## Where managed Postgres and self-hosted Postgres actually split ownership

Both options run PostgreSQL, so your SQL model, indexing choices, schema design, and query tuning stay largely shared. The real split is who carries the operating system, durability, failover, and upgrade obligations.

| Capability | Managed Postgres | Self-hosted Postgres |
| --- | --- | --- |
| Hardware, OS, and kernel patching | Provider handles underlying infrastructure and host OS patches | Your team owns host provisioning, OS patches, kernel settings, and disk layout |
| Postgres configuration and tuning | Exposed parameters through provider dashboards/APIs; some settings locked | Full control over `postgresql.conf`, filesystem choices, huge pages, and custom builds |
| Superuser access and extensions | Restricted superuser; extensions limited to the provider's allowlist | Full superuser access; any compatible extension, custom C library, or patched build |
| Backups and point-in-time recovery (PITR) | Automated snapshots and WAL archiving built in (retention limits vary by plan) | You configure and monitor tools such as `pgBackRest`, `WAL-G`, or `Barman` |
| Backup restore verification | Often streamlined via clone/restore APIs; your team still must test restores | Your team builds, schedules, and verifies restore drills on isolated infrastructure |
| High availability and failover | Automated multi-zone failover offered as a configuration option | You operate replication plus consensus/fencing (e.g., Patroni with etcd/Consul) to prevent split-brain |
| Connection pooling | Often offered built-in or as a companion proxy, depending on provider | You deploy and tune `PgBouncer` or equivalent pooling yourself |
| Minor- and major-version upgrades | Minor patches automated in maintenance windows; major upgrades guided or managed | Full control over upgrade timing, rollback posture, and `pg_upgrade` or logical replication cutovers |
| Compliance artifacts | Provider supplies host-level certifications under a shared-responsibility model | You own host-level hardening, encryption key lifecycle, audit logging (e.g., `pgAudit`), and evidence gathering |
| Data locality and portability | Tied to provider regions and cloud account structure; exit requires migration planning | Runs in any cloud region, colocation facility, or on-premises environment you control |
| On-call accountability | Provider owns host/service outages; you still own query, schema, lock, and capacity incidents | Your team owns both host/replication outages and application-level database incidents |

Notice the final row: **managed Postgres does not eliminate database engineering.** A managed provider will not fix an unindexed sequential scan, an ORM connection storm, a long-running migration holding an `ACCESS EXCLUSIVE` lock, or runaway table bloat from idle transactions. It removes the infrastructure and lifecycle layer so your team focuses on schema, queries, and application resilience.

---

## Choose managed Postgres by default unless a specific trigger applies

Managed Postgres is the lower-risk default for a 15-to-30-engineer B2B SaaS team when most of the following describe your setup:

- **Your database is not your core technical differentiator.** Your product competes on workflow, integrations, or domain logic rather than custom Postgres storage engines or specialized engine internals.
- **Platform staffing is shared or thin.** You have zero full-time DBAs and at most a small platform/DevOps group already supporting CI/CD, observability, deployments, and cloud security.
- **You rely on standard Postgres capabilities.** Common built-in features and widely supported extensions cover your workload without requiring custom C extensions or OS-level packages.
- **You need fast, low-friction compliance readiness.** Inheriting infrastructure-level controls and automated encryption, patching, and backup policies shortens audit preparation—provided you still configure access control, backups, and logging properly.
- **Predictable upgrade and recovery workflows matter more than squeezing unit hardware spend.** Being able to spin up a point-in-time recovery clone or read replica through an API reduces friction during incidents and staging refreshes.

**Tradeoff to accept candidly:** You give up full superuser access, accept provider-specific parameter limits and maintenance windows, rely on the provider's release schedule for major Postgres versions and extension versions, and pay a service margin above raw compute and storage.

---

## Self-hosting pays off only when you hit one of these concrete triggers

Self-hosting Postgres is a justified engineering investment—not premature optimization—when at least one of these triggers is already present and verified:

- **Blocked extensions or custom runtime needs.** Your application genuinely requires an extension, shared library, locale build, or patched Postgres variant that no acceptable managed provider supports.
- **Strict hardware, kernel, or filesystem control.** Your workload requires specific instance storage topologies (such as dedicated local NVMe with custom RAID/filesystem mounts), custom kernel tuning, or predictable single-tenant bare-metal isolation that managed tiers prohibit or disallow.
- **Data residency, air-gapped, or sovereign deployment requirements.** You must run inside customer-owned environments, private data centers, or restricted jurisdictions where managed cloud Postgres is unavailable or disallowed by contract.
- **Verified cost gap at steady, heavy scale.** You have pulled comparable quotes and confirmed that the recurring vendor premium clearly exceeds raw redundant infrastructure **plus** tooling, migration effort, and ongoing engineering/on-call cost.
- **Existing stateful-infrastructure expertise.** You already run production clusters with automated backups, tested failover, metrics alerting, and a sustainable multi-person on-call rotation—so adding Postgres uses existing operational muscle rather than inventing it from scratch.

**Where self-hosting genuinely wins:** You gain unrestricted engine control, zero artificial extension gates, freedom to pin or upgrade Postgres strictly on your own schedule, complete portability across cloud providers or colocation, and the ability to match hardware directly to your workload instead of picking from fixed provider tiers.

---

## Consider the middle ground before jumping straight to raw VMs

The choice is rarely a strict binary between a fully opaque cloud service and hand-managed virtual machines. Two intermediate patterns deserve evaluation before you commit to raw self-hosting:

- **Bring Your Own Cloud (BYOC) managed Postgres.** Some specialized Postgres vendors deploy and operate the database control plane inside your cloud VPC using your cloud billing commitment. You retain network proximity and often use existing cloud credits while offloading patching, backups, and HA operations. The tradeoff is granting vendor control-plane access inside your account and introducing a third-party dependency alongside your cloud provider.
- **Operator-managed Postgres on Kubernetes (for example, CloudNativePG).** If your team *already* runs production Kubernetes reliably with experienced operators, a Postgres operator can automate replica bootstrapping, failover, scheduled backups, and rolling minor updates declaratively. **Important limit:** Kubernetes operators automate *orchestration*, not *accountability*. Your team still owns persistent storage reliability, Kubernetes upgrade interactions with stateful pods, restore testing, observability, query emergencies, and off-hours paging. Do not adopt Kubernetes solely to self-host Postgres.
- **Workload split (hybrid).** Keep your core transactional OLTP database on managed Postgres to minimize outage risk, while running non-critical, easily rebuilt workloads—such as internal BI replicas, batch ETL staging, or ephemeral CI preview databases—self-hosted where control or cost headroom matters most.

---

## What "free" self-hosting costs in Day-2 operations

Open-source Postgres carries no software license fee, which makes raw VM pricing look attractive on a spreadsheet. The hidden cost sits in the ongoing Day-2 lifecycle work your team absorbs the day you move off a managed service:

- **High availability and split-brain defense:** Running a primary and a replica is straightforward; automating safe leader election, fencing the failed primary, updating connection routing, and confirming zero divergent writes during a network partition takes deliberate engineering and regular failover drills.
- **Unverified-backup risk:** Scheduled WAL archiving and snapshots only prove that files are being written. A working recovery pipeline requires alerting on silent archive lag, managing encryption keys and retention pruning, and running periodic full restores into clean instances to confirm recovery actually works under realistic data sizes.
- **Major-version upgrades and rollback planning:** Moving between Postgres major versions (via `pg_upgrade` or logical replication) requires extension compatibility checks, planner statistics rebuilds (`ANALYZE`), dry runs on production-like copies, and explicit rollback plans if query plans regress after cutover.
- **Storage, memory, and autovacuum incidents:** Without managed guardrails or automated storage scaling, running out of disk from unconsumed replication slots, stalled WAL archiving, or runaway bloat can take a database offline abruptly.
- **Security and audit hygiene:** You take over TLS certificate rotation, OS/kernel security patching, host firewalling, `pg_hba.conf` hygiene, role lifecycle, encryption at rest, and audit log retention.
- **Bus factor and on-call drag:** When one engineer sets up self-hosted Postgres and leaves—or simply takes a two-week vacation—the remaining team inherits an undocumented stateful system under incident pressure.

Even on a managed service, keep an internal checklist for application-level Postgres health (slow query review via `pg_stat_statements`, connection-count limits, lock-timeout guards on schema migrations, and index bloat). The difference is whether you *also* carry the host, replication, and OS layers alongside it.

---

## Compare total cost using your own quotes and workload inputs

Rather than trusting third-party "rule of thumb" multipliers, run a side-by-side monthly comparison using quotes and measured workload specs for your exact setup. Include the line items teams routinely leave off each side.

| Cost category | Managed Postgres inputs | Self-hosted Postgres inputs |
| --- | --- | --- |
| Primary & HA compute | Provider primary + standby/failover node quote `[enter value]` | Equivalent VM/bare-metal nodes across availability zones `[enter value]` |
| Storage & IOPS | Provisioned disk, IOPS/throughput add-ons, and autoscaling headroom `[enter value]` | Block storage/NVMe, separate WAL volume if used, and spare disk headroom `[enter value]` |
| Backups & snapshots | Automated backup overages beyond included storage `[enter value]` | Object storage for WAL archives/snapshots + cross-region copies `[enter value]` |
| Network & replication | Cross-AZ traffic, read-replica transfer, and egress `[enter value]` | Cross-AZ synchronous/async replication traffic and egress `[enter value]` |
| Read replicas & non-prod | Read replicas, staging, and preview environments `[enter value]` | Equivalent replicas, staging, and test-restore environments `[enter value]` |
| Pooling & observability | Add-on proxy fees, log export, and APM/metrics storage `[enter value]` | `PgBouncer`/consensus nodes, exporter stack, alerting, and log storage `[enter value]` |
| Support & compliance | Provider support tier fee `[enter value]` | Extra audit-prep, KMS/vault, and security-scanning tooling `[enter value]` |
| Engineering & on-call labor | Application tuning, migration reviews, and periodic clone drills `[enter value]` | Setup/migration amortization + patching, upgrades, failover drills, and on-call `[enter value]` |
| Downtime exposure | Residual risk from misconfiguration, schema locks, or regional outage `[enter value]` | Additional risk from unverified restores, split-brain, or single-engineer knowledge gaps `[enter value]` |

**Practical formula for the decision:**

> **Annual Managed Total** = `(Managed infrastructure + storage/IOPS + replicas + network + backup overages + support)` + `(Residual app-DB engineering time)`
>
> **Annual Self-Hosted Total** = `(Redundant compute + storage/headroom + WAL/backup storage + network + pooling/consensus/monitoring infra)` + `(Amortized migration cost)` + `(Ongoing infra ops, upgrade, restore-drill, and on-call engineering time)`

*Once you run this comparison internally, publish your real numbers and workload profile here: `[Insert team's measured cost breakdown, instance class, and workload profile once benchmarked]`.*

Two quick sanity checks when filling out the table:
- **Compare identical durability, not apples to oranges.** Do not compare a multi-AZ managed Postgres quote with automated failover and PITR against a single naked VM with nightly `pg_dump` scripts.
- **Count engineering time honestly.** Even if no cash leaves the bank account for an existing engineer's hours, time spent maintaining Postgres directly displaces product, reliability, or revenue-generating work.

---

## Four readiness checks to pass before moving off managed Postgres

If your team leans toward self-hosting—whether starting fresh or migrating off a managed provider—treat these four drills as a hard gate before putting primary customer data on self-hosted Postgres:

1. **Kill the primary on purpose.** In a staging clone configured identically to production, terminate the primary node and simulate a network stall. Confirm automatic failover promotes the standby, stale primaries are fenced off, and applications reconnect cleanly without manual DNS edits or split-brain writes.
2. **Restore a full backup onto a blank environment.** Using only your documented runbook, execute a point-in-time recovery from object storage to a fresh machine with no pre-existing cluster state. Verify row integrity, measure your actual recovery duration, and confirm alerts fire if WAL archiving stops.
3. **Rehearse a major-version upgrade end to end.** Run your upgrade procedure (`pg_upgrade` or logical replication) against a production-sized copy with your real extensions enabled, verify query plans after `ANALYZE`, and validate your rollback steps.
4. **Verify bus-factor coverage.** Confirm at least two engineers (and ideally everyone on the backend/infra on-call rotation for triage) can independently inspect replication lag, resolve a stalled archive, rotate TLS certificates, and explain the recovery procedure without calling the original author.

If any of those four checks fails or feels unrealistic for your current quarter's roadmap, stay on managed Postgres and revisit the decision after the constraint becomes urgent.

---

## Keep an exit hatch open whichever option you pick

Lock-in anxiety often pushes teams to self-host prematurely. A cheaper defense is keeping your application **portable across Postgres environments** so switching later—in either direction—stays a manageable migration rather than a rewrite:

- **Prefer standard PostgreSQL features and widely available extensions** over proprietary vendor-specific SQL APIs or bundled proprietary services unless the productivity benefit explicitly outweighs switching cost.
- **Keep database connection endpoints and pooling parameters configurable** via environment settings and service discovery rather than hardcoding provider hostnames in application code.
- **Run schema migrations through version-controlled, forward-compatible scripts** that avoid hidden coupling to provider-specific admin roles.
- **Maintain independent periodic logical exports or verified cross-account backups** alongside provider snapshots if disaster independence matters for your risk profile.
- **Confirm logical replication eligibility early** on your managed tier (for example, `wal_level = logical`, slot limits, and extension behavior) so you know your low-downtime exit path before you ever need it.

The same portability habit protects you in reverse: if you self-host today and outgrow your team's on-call appetite later, standard Postgres makes moving back onto a managed service dramatically smoother.

---

## Frequently asked questions

### Does a 15-to-30-engineer team need a full-time DBA before self-hosting Postgres?
Not strictly a person with the title "DBA," but you do need dedicated, repeatable ownership by at least two engineers who understand Postgres internals—replication, WAL archiving, fencing, vacuuming, indexing, and upgrade mechanics—and have explicit time allocated for maintenance and on-call. Without that coverage, self-hosting turns database reliability into a single point of failure.

### Is self-hosted Postgres always cheaper than managed Postgres?
No. Raw compute and storage cost less than managed tiers with equivalent specs, but self-hosting adds redundant standby nodes, consensus/pooling infrastructure, object storage and cross-AZ transfer, monitoring, migration effort, and ongoing engineering/on-call labor. Whether it saves money depends on your workload scale, cloud pricing commitments, and the real opportunity cost of your team's time.

### When does managed Postgres hit hard technical limits?
Common limits include unavailable or outdated extensions, inability to load custom C libraries or patched builds, restricted superuser privileges for specialized admin tasks, locked OS/kernel or storage layouts, inflexible upgrade or maintenance windows, and regions or sovereign environments where the managed service is not offered.

### Does running Postgres on Kubernetes solve the self-hosting problem?
No. Kubernetes operators (such as CloudNativePG) automate repetitive tasks like bootstrapping replicas, failover mechanics, and scheduled backups, which lowers manual drift. Your team still owns persistent storage behavior, Kubernetes version upgrades affecting stateful workloads, restore testing, observability, query emergencies, and on-call accountability.

### How do you know it's time to migrate off managed Postgres—or back onto it?
Re-evaluate when a specific constraint crosses a clear threshold: you are actively blocked by an extension or residency rule, your total-cost worksheet shows a durable gap large enough to fund the operational work, or—in the opposite direction—database maintenance, failed upgrades, and off-hours pages are crowding out product delivery and straining your on-call rotation.

### Can a small SaaS team run a hybrid Postgres setup?
Yes. Many teams keep their primary transactional database on managed Postgres to minimize customer-facing outage risk, while running self-hosted Postgres for easily rebuilt workloads such as ephemeral CI databases, analytics sandboxes, or specialized batch processing where full engine control or lower unit compute spend helps without raising primary-path risk.

---

- *Editorial note (fill when ready):* Replace the single `[Insert team's measured cost breakdown...]` slot and worksheet `[enter value]` fields with real anonymized quotes/benchmarks once you publish internal data; no benchmark numbers were added.
- *Scope assumption:* This guide assumes a cloud-hosted B2B SaaS team without pre-existing colocation hardware or an established bare-metal SRE team—adjust the default if your product runs on-premises or in customer VPCs.
