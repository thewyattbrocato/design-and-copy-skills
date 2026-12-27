**Title tag** (57 characters): `Managed vs. Self-Hosted Postgres for 15-30 Engineer Teams`
**Meta description** (146 characters): `Compare ownership, recovery risk, extension control, and total cost so a 15-to-30-engineer B2B SaaS team can pick managed or self-hosted Postgres.`

---

# Managed Postgres vs. self-hosted Postgres: which should a 15-to-30-engineer team choose?

Most 15-to-30-engineer B2B SaaS teams should run **managed Postgres** in production and revisit self-hosting only after hitting a specific technical, compliance, or measured unit-economics limit. At that team size, engineering hours spent patching operating systems, operating failover, and validating backups usually compete directly with product delivery—and a single poorly handled outage or recovery gap can wipe out months of infrastructure savings. Self-hosted Postgres makes sense when your workload needs control a managed service cannot offer (such as unsupported extensions, custom runtime tuning, bare-metal or air-gapped hosting, or strict multi-cloud portability) *and* your team can staff primary plus backup on-call ownership for stateful infrastructure.

Managed Postgres does not eliminate database engineering. Schema design, lock-safe migrations, indexing, query tuning, connection management, and periodic restore testing stay your team's job in both setups.

## Who owns what? Operational responsibilities compared

A fair comparison separates infrastructure operations (which managed services absorb) from application database engineering (which stays internal). A third option—self-hosting on Kubernetes using a Postgres operator—sits in the middle by automating routine lifecycle steps while adding Kubernetes storage and control-plane maintenance.

| Operational task | Managed Postgres | Self-hosted on Kubernetes (with operator) | Self-hosted on VMs / bare metal |
|---|---|---|---|
| Compute and storage provisioning | Provider manages provisioning and hardware replacement | Team manages cluster nodes, storage classes, and persistent volumes; operator provisions pods | Team manages instances, disks, volume sizing, and hardware failure replacement |
| OS and kernel patching | Provider handles underlying host patching | Team upgrades cluster nodes, OS images, and Kubernetes versions | Team patches the OS, kernel, and security packages |
| Minor and major Postgres upgrades | Provider automates minor patching and offers orchestrated major upgrades; team schedules and validates | Operator automates rolling minor upgrades; team plans and tests major upgrades | Team plans, scripts, tests, and executes `pg_upgrade` or logical cutovers |
| High availability (HA) and failover | Provider runs standby replication and automated failover promotion | Operator coordinates replication and failover, relying on cluster quorum and storage health | Team configures streaming replication, failover tooling, health checks, and split-brain prevention |
| Backups and point-in-time recovery (PITR) | Provider automates snapshots and Write-Ahead Log (WAL) archiving; team must test restores | Operator configures WAL archiving and backups; team owns storage durability and restore drills | Team builds backup/WAL archiving pipelines, retention rules, encryption, and restore drills |
| Extensions and low-level parameters | Restricted to provider-approved extensions; superuser access is typically limited | Full control over extensions, container images, and `postgresql.conf` parameters | Full control over OS, filesystem, compile flags, extensions, and `postgresql.conf` parameters |
| Connection pooling | Built into some managed services; otherwise team runs a pooler | Team configures and operates a pooler (for example, PgBouncer) | Team configures and operates a pooler (for example, PgBouncer) |
| Schema, queries, indexes, and bloat monitoring | Team owns completely | Team owns completely | Team owns completely |
| Incident paging for database outages | Split: provider handles host/control-plane faults; team handles queries, locks, exhaustion, and app saturation | Team owns end-to-end paging across both Kubernetes and Postgres | Team owns end-to-end paging across host, storage, and Postgres |

## When should a 15-to-30-engineer team choose managed Postgres?

Managed Postgres is the stronger default when the database is critical infrastructure rather than your team's core product differentiation, and when any of the following conditions apply:

- **No dedicated platform or database reliability rotation exists.** A 15-to-30-engineer team rarely has spare capacity to keep both a primary owner and a backup on call for stateful failover, storage incidents, and kernel upgrades without slowing product shipping.
- **Required extensions and settings work within standard limits.** Most B2B SaaS OLTP workloads run on standard PostgreSQL features and widely supported extensions that managed services already ship.
- **Compliance audits rely on inherited controls.** Managed providers often supply documented platform-level security controls and certifications for the underlying database service, narrowing the infrastructure surface your team must document itself.
- **Recovery targets must hold without custom runbooks.** Built-in standby replication, automated WAL archiving, and point-in-time restore workflows reduce the risk of a fragile homegrown backup script failing during an actual incident.

**Main caveat:** Managed Postgres still fails if treated as "set and forget." Exhausted connection slots, missing indexes, unmonitored replication lag, runaway autovacuum debt, and unverified backup restores cause outages on managed instances just as they do on self-hosted servers.

## When does self-hosted Postgres make sense?

Self-hosted Postgres earns its operational cost when a concrete constraint blocks managed hosting or when measured savings clearly outpace the engineering burden:

- **Unsupported extensions or kernel/runtime control are mandatory.** Workloads that require custom-compiled C extensions, full superuser access, specific filesystem tuning, or OS-level controls that managed providers restrict require self-hosting.
- **Data residency, air-gapping, or on-premise delivery is contractual.** SaaS teams shipping single-tenant deployments inside customer networks, sovereign infrastructure, or bare-metal environments often cannot rely on a public cloud managed database.
- **Multi-cloud or cloud-exit requirements rule out provider-specific dependencies.** Self-hosted Postgres gives identical runtime behavior across clouds and colocation facilities, though moving terabytes of live data still carries network and cutover effort.
- **Measured infrastructure markup exceeds full-time operating cost.** At sustained heavy throughput or large storage footprints, managed compute, provisioned IOPS, and standby pricing can grow steeply—but self-hosting only wins financially after subtracting the ongoing cost of engineering labor, tooling, and incident risk.
- **An experienced stateful-infrastructure team already exists.** Teams that already patch, monitor, and practice disaster recovery for stateful production workloads can absorb Postgres operations with far less incremental risk than a team building those habits from scratch.

## How do you compare total cost of ownership without guessing?

Skip sticker-price comparisons between raw virtual machine instances and managed database tiers. Compare **recurring monthly total cost** on the same workload shape, and include a one-time switching line item if migrating an existing production database.

### Total monthly cost formula

**Managed Postgres monthly total:**
- Primary and HA standby compute instances
- Allocated storage, provisioned IOPS/throughput, and read replicas
- Automated backup storage, WAL archive retention, and snapshots
- Cross-availability-zone (cross-AZ) replication and outbound egress charges
- External monitoring/alerting tools not bundled by the provider
- Ongoing internal engineering hours (query tuning, upgrades, restore tests, incident response) × blended fully loaded hourly engineering cost

**Self-hosted Postgres monthly total:**
- Primary, standby, and read-replica compute instances (or dedicated cluster node headroom)
- Persistent disk storage, filesystem/volume overhead, and provisioned IOPS
- Off-instance object storage for base backups, WAL archives, and long-term retention
- Cross-AZ replication and network egress charges
- Observability, secret management, automation, and paging tooling
- Ongoing internal engineering hours (OS/kernel patching, failover drills, major/minor upgrades, backup verification, capacity planning, and unplanned on-call incidents) × blended fully loaded hourly engineering cost

**If migrating an existing database, add one-time transition cost:**
- Parallel dual-run infrastructure during testing and cutover
- Engineering hours for replication setup, dry-run cutovers, rollback validation, and runbook writing

### Decision scorecard for your engineering review

Score each row using facts from your current production workload and team roadmap—not assumptions about future scale:

| Decision factor | Points toward Managed Postgres | Points toward Self-Hosted Postgres |
|---|---|---|
| On-call ownership | Product engineers share generalist on-call; losing a senior engineer creates a single point of failure | Dedicated infra owner plus trained backup with capacity for patching, upgrades, and failover incidents |
| Extensions and configuration | Workload runs cleanly on supported extensions and provider-exposed parameters | Workload strictly requires blocked extensions, superuser privileges, or custom OS/kernel tuning |
| Residency and deployment model | Standard public-cloud multi-tenant SaaS | Air-gapped, customer-VPC, bare-metal, or strict multi-cloud parity requirement |
| Cost delta after labor | Managed markup is smaller than, or roughly equal to, the labor and outage cost of self-hosting | Verified infra savings remain materially larger *after* pricing engineering hours and HA headroom |
| Failure tolerance | Outage during upgrade or failover carries high customer/revenue risk and recovery must stay simple | Team already executes tested failover and restore drills on stateful production services |

If your team cannot fill in the engineering-hours row with confidence, run a time-boxed inventory of real database maintenance tasks before committing to a migration.

## What stays the same in either setup?

Teams sometimes self-host expecting better reliability or move to managed Postgres expecting zero database work. Six disciplines remain your team's responsibility in both environments:

1. **Connection pooling:** Web and serverless workloads open connections faster than Postgres worker processes scale cleanly; pooling limits concurrency pressure and memory spikes.
2. **Lock-safe schema migrations:** Adding indexes concurrently, avoiding long-running `ACCESS EXCLUSIVE` locks, and deploying multi-step column changes prevent production stalls on any host.
3. **Query planning and indexing:** Missing indexes, sequential scans on growing tables, and bad ORM queries degrade managed and self-hosted clusters alike.
4. **Autovacuum and bloat hygiene:** Heavy update/delete workloads require monitoring dead tuples, transaction ID wraparound headroom, and long-lived idle transactions.
5. **Restore testing:** Automated backups are unproven until restored into an isolated instance and verified against your recovery time objective (RTO, how fast the database must come back) and recovery point objective (RPO, how much recent data loss the business accepts).
6. **Least-privilege access and secret rotation:** Role design, network isolation, TLS enforcement, and credential rotation belong to application and security engineering regardless of hosting model.

## Should you mix managed and self-hosted Postgres?

A hybrid split often captures most of the cost relief without exposing production customer data to self-hosted operational risk:

- **Managed production + containerized non-production:** Run local development, CI test suites, and ephemeral pull-request preview databases in self-hosted containers, while keeping production (and a production-like staging database for upgrade rehearsals) managed.
- **Managed primary + isolated analytical/experimental replicas:** If an internal reporting workflow or experimental extension demands unsupported plugins or heavy batch reads, isolate that workload on a separate replica or downstream store fed by logical replication instead of self-hosting the core transactional primary.

## Frequently asked questions

### Does self-hosted Postgres automatically give lower query latency than managed Postgres?

No. Query latency is driven primarily by network placement (whether the application and database sit in the same VPC and availability zone), connection pooling overhead, memory cache hit rate, storage IOPS consistency, noisy-neighbor contention, and query plans—not by whether the Postgres binary is self-hosted or managed. Self-hosting gives you more knobs to tune OS caching, huge pages, and dedicated local NVMe storage, but poorly tuned self-hosted instances can easily perform worse than a properly sized managed cluster placed close to your application servers.

### Is self-hosted Postgres on Kubernetes easier than running it on virtual machines?

Only if your team already operates production Kubernetes reliably. A mature Postgres operator automates tasks such as cluster initialization, streaming replication, backup scheduling, and failover—reducing manual toil compared with bare virtual machines. However, Kubernetes adds a second stateful layer (persistent volume drivers, node upgrades, storage class limits, pod eviction rules, and operator version upgrades) to debug during a database outage. A team without strong Kubernetes storage experience usually creates more failure modes by adopting both at once.

### How do we avoid getting locked into a managed Postgres vendor?

Stick to upstream PostgreSQL versions, standard SQL, and widely portable extensions, and avoid coupling application code to proprietary storage engines or closed query APIs unless you accept the migration cost explicitly. Manage schemas, roles, and infrastructure settings through version-controlled migrations and Infrastructure as Code, and confirm early that standard `pg_dump` exports and logical replication slots work cleanly under your provider's permission model. Those habits keep a future exit to another managed provider—or to self-hosted Postgres—technically viable.

### What should we measure before switching from managed to self-hosted Postgres?

Collect five internal inputs first: (1) your current monthly managed bill broken out into compute, storage, IOPS, replicas, backups, and cross-AZ/egress charges; (2) logged engineering hours spent on database incidents, upgrades, and maintenance over a representative operating window; (3) the exact extensions, PostgreSQL versions, or parameters your application requires; (4) your target RPO and RTO validated against a recent test restore; and (5) the named primary and backup engineers who will absorb database paging and patching on-call. Without those five inputs, a migration decision rests on guesswork rather than engineering math.

---

*Editorial note — once available, replace the TCO formula's qualitative inputs with your actual monthly database bills, logged maintenance/on-call hours, and same-VPC query latency checks.*
*Before publishing, verify any specific provider SLA, extension support, or compliance terms against current vendor documentation.*
