Two unquoted node labels break GitHub’s Mermaid parser, and the diagram is unreadable because it packs **18 nodes, 23 unlabeled edges, 4 cycles, and 6 different abstraction levels** into one flat vertical graph.

---

### 1. Syntax & GitHub Preview Breakers

| Line | Original | Issue | Minimal Fix |
| --- | --- | --- | --- |
| **2** | `A[Web Button (Click)]` | **Parse breaker.** Unquoted `(` and `)` inside `[...]` are interpreted as rounded/stadium shape delimiters (`PS` token error in strict Mermaid parsing). | `A["Web Button (Click)"]` |
| **20** | `P[MFA (SMS/TOTP)]` | **Parse breaker.** Unquoted `(` and `)` break the parser, and `/` is part of Mermaid’s parallelogram/trapezoid delimiters (`[/` / `/]`). | `P["MFA (SMS/TOTP)"]` |
| **3** | `C[us-east-1]` | **Quoting hygiene.** Hyphens normally parse inside `[...]`, but quoting avoids edge cases across Mermaid versions. | `C["us-east-1"]` |
| **5** | `E[orders.total_cents]` | **Quoting hygiene.** Dots/underscores usually parse, but quoting is safer across renderers. | `E["orders.total_cents"]` |
| **1** | `graph TD` | **Legacy keyword.** Still supported, but `flowchart TD` / `flowchart LR` is the modern syntax with better subgraph and shape support. | `flowchart LR` (or `TD`) |

> Quoting those four labels (especially lines 2 and 20) stops GitHub from crashing immediately, though the readability problems below remain.

---

### 2. Readability & Structural Problems

- **100% unlabeled edges (23/23):** Readers cannot distinguish sync HTTP calls, async queue messages, DB writes, cache reads/misses, callbacks, or emitted events.
- **Hub node (`D` / User Service):** Has **9 edges** (4 in: `C`, `K`, `M`, `N`; 5 out: `E`, `F`, `K`, `L`, `R`), pulling every layer into the center.
- **4 cycles creating spaghetti routing:**
  - `A -> B -> P -> Q -> A` (4-node auth loop routed from bottom back to top)
  - `D -> K -> D` (cache round-trip drawn as two crossing edges instead of bidirectional or labeled read/write)
  - `D -> L -> M -> D` (worker callback loop)
  - `D -> L -> M -> N -> D` (search callback loop)
- **Cross-layer long jumps:** `Q --> A` (cookie to top), `O --> I` (audit jumping into warehouse), and `R --> J` (metrics jumping straight to BI dashboard) force Mermaid’s layout engine to bend lines across unrelated flows.
- **Uniform shapes:** Services, queues, databases, an AWS region, a DB column, a UI click, and an HTTP cookie all render as identical rectangles.
- **Opaque node IDs (`A`–`R`):** Hard to read, review, and diff in PRs.
- **Vertical sprawl (`TD`):** Deep chains inside a narrow column shrink text in GitHub’s preview container; `LR` fits GitHub’s wide viewport better once split.
- **Theme fragility warning:** If you later add custom `classDef` fills, verify both light and dark contrast in GitHub preview—otherwise omit hardcoded colors and rely on shapes and subgraphs.

---

### 3. Semantic Errors & Ambiguities to Confirm

Six different concepts are modeled as peer boxes in one request graph:

1. **UI event** (`Web Button (Click)`)
2. **Auth/security flow & artifact** (`Auth`, `MFA (SMS/TOTP)`, `Session Cookie`)
3. **Infrastructure boundary** (`us-east-1` is a deployment region, not a network hop)
4. **Services & async compute** (`User Service`, `Payment`, `Email`, `Worker`, `Search`, `Audit`)
5. **Data/schema internals** (`orders.total_cents` is a single DB column, not a service; `Cache`, `Queue`, `Warehouse` are data/infra primitives)
6. **Observability vs. BI** (`Metrics` vs. `Analytics`)

Open architectural questions to verify with engineers before finalizing:

- **Potential MFA bypass depiction:** `B -> C -> D` and `B -> P -> Q -> A` both branch off `B[Auth]`, making it look like `Auth` forwards straight to `User Service` without waiting for MFA. Confirm whether MFA gates access before returning a cookie that `A` sends to `D`.
- **Cookie issuer:** `P[MFA] -> Q[Session Cookie] -> A` implies MFA itself mints a session cookie; typically `Auth` sets `Set-Cookie` after MFA verification.
- **Order ownership:** `D[User Service] -> E[orders.total_cents]` and `D -> F[Payment]` — is `User Service` a monolith/API backend that owns orders, or is an `Order Service` missing?
- **Search/Worker reverse edges:** `M[Worker] -> N[Search] -> D` and `M -> D` — are those webhooks/callbacks, index-sync reads, or inverted arrows?
- **Sync vs. async:** Are `F -> G[Email]`, `F -> H[Analytics]`, `D -> L[Queue]`, and `M -> O[Audit]` sync calls or emitted events?
- **Region scope:** `B -> C[us-east-1] -> D` leaves ambiguous whether `Payment`, `Cache`, `Queue`, `Worker`, etc. also run in `us-east-1`.
- **Metrics destination:** `D -> R[Metrics] -> J[BI Dashboard]` — do operational metrics really belong on the BI dashboard instead of an ops/APM dashboard (e.g., Grafana/Datadog)?

---

### 4. Cleanup Plan

1. **Unblock GitHub preview now:** Quote labels with punctuation (especially `(` `)` `/` `.` `-`) and switch `graph TD` to `flowchart LR`.
2. **Split by audience and abstraction level** into 3 focused diagrams (keep each under ~12 nodes):
   - **Auth & session protocol** → `sequenceDiagram` (time-ordered flow handles request/response and cookies cleanly).
   - **Core request & async architecture** → `flowchart LR` (services, queue/worker, DB/cache, with `us-east-1` as a `subgraph`).
   - **Data, audit & metrics pipelines** → `flowchart LR` (keeps Warehouse/BI/Metrics edges out of the hot path).
3. **Standardize Mermaid conventions in the repo:**
   - Semantic IDs (`user_svc`, `orders_db`, `job_queue`) instead of `A`–`R`; never use Mermaid reserved words (`end`, `graph`, `default`, `style`, etc.).
   - Always double-quote labels inside shapes and edge pipes (`-->|"label"|`).
   - Use shapes to encode type: `(["..."])` client/entry, `["..."]` service, `[("...")]` DB/cache/warehouse, `[["..."]]` queue/broker.
   - Solid arrows (`-->`) for sync calls, dotted arrows (`-.->`) for async/events/telemetry, `<-->` for read/write stores.
   - Label every edge with verb/protocol (or `verify` until confirmed).
4. **Prevent regressions in CI:** Validate fenced Mermaid blocks with `mermaid-cli` (`mmdc`) or preview PR changes in GitHub before merging.

---

### 5. Fixed Mermaid Split

All 18 original nodes and 23 relationships are preserved across these three diagrams. Unconfirmed edges from the original are marked `verify`.

#### Diagram 1: Auth & Session Flow (`A`, `B`, `P`, `Q` → `D`)

```mermaid
sequenceDiagram
    actor User
    participant Web as Web App (Button Click)
    participant Auth as Auth Service
    participant MFA as MFA (SMS or TOTP)
    participant API as User Service (us-east-1)

    User->>Web: Click button
    Web->>Auth: Sign-in or protected request
    Auth->>MFA: Verify factor (SMS or TOTP)
    MFA-->>Auth: Factor verified
    Auth-->>Web: Set-Cookie (Session Cookie)
    Note over Web,API: Verify - original diagram branched Auth straight to User Service alongside MFA
    Web->>API: Authenticated request (with Session Cookie)
```

#### Diagram 2: Core Service & Async Architecture (`C`–`G`, `K`–`O`)

> Provisional placement: `us-east-1` wraps the backend nodes below—move out any services that are external/global. Cross-domain outputs (`Payment` → Analytics, `Audit` → Warehouse, `User Service` → Metrics) live in Diagram 3.

```mermaid
flowchart LR
    client(["Web App"])
    auth["Auth Service"]

    subgraph us_east_1["Region: us-east-1"]
        user_svc["User Service"]
        orders_db[("Orders DB: orders.total_cents")]
        cache[("Cache")]
        payment_svc["Payment"]
        email_svc["Email"]
        job_queue[["Queue"]]
        worker["Worker"]
        search_svc["Search"]
        audit_svc["Audit"]
    end

    client -->|"authenticated call (verify)"| auth
    auth -->|"forward"| user_svc

    user_svc <-->|"read / write"| cache
    user_svc -->|"reads/writes (verify owner)"| orders_db
    user_svc -->|"charge"| payment_svc
    payment_svc -.->|"trigger"| email_svc

    user_svc -.->|"enqueue"| job_queue
    job_queue -.->|"consume"| worker
    worker -->|"index"| search_svc
    worker -.->|"log"| audit_svc

    worker -.->|"callback (verify)"| user_svc
    search_svc -.->|"callback / sync (verify)"| user_svc
```

#### Diagram 3: Analytics, Audit & Metrics Pipelines (`F`/`O`/`D` → `H`, `I`, `J`, `R`)

```mermaid
flowchart LR
    payment_svc["Payment"]
    audit_svc["Audit"]
    user_svc["User Service"]

    subgraph data_pipe["Analytics and Audit"]
        analytics["Analytics"]
        warehouse[("Warehouse")]
        bi_dash["BI Dashboard"]
    end

    subgraph obs["Observability"]
        metrics["Metrics"]
    end

    payment_svc -.->|"events (verify)"| analytics
    analytics -->|"load"| warehouse
    audit_svc -.->|"audit records"| warehouse
    warehouse -->|"query / report"| bi_dash

    user_svc -.->|"telemetry"| metrics
    metrics -.->|"verify: BI vs Ops dashboard"| bi_dash
```
