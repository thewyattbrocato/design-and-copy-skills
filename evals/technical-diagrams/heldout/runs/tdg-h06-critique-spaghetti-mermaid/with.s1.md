## Verdict: `REDRAW`

This diagram has **18 nodes (`A`–`R`), 23 edges (lines 2–24), and 4 directed cycles** in one flat view, plus unquoted Mermaid delimiters that break GitHub's parser. Patching the syntax alone will make it render, not make it readable—split it by question and fix the parser hazards at the same time.

**What already works (keep it):** valid flowchart arrow syntax (`-->`, not `->`), no reserved lowercase `end` node IDs, no color-only status encoding, and no inline YAML theme config (so GitHub light/dark themes apply cleanly).

---

## Findings (ranked by impact)

### High — Syntax / parsing (why GitHub preview breaks)
- **Line 2 (`A[Web Button (Click)]`)** — unquoted `(` `)` inside `[...]`. Mermaid parses `(...)` as a node-shape delimiter (`([...])`), causing a parse failure. **Fix:** double-quote the label (and shift to a participant name in the auth sequence).
- **Line 20 (`P[MFA (SMS/TOTP)]`)** — unquoted `(` `)` **and** `/` inside `[...]`. Both are delimiter characters in Mermaid flowcharts (`([...])` and `[/.../]`). **Fix:** quote the label in flowcharts (or keep unquoted plain text in `sequenceDiagram`, where quotes print literally).

### High — Truthfulness & missing status cues
- **No live/planned/deprecated markers anywhere:** all 18 nodes look identically live and internal. If any component is planned, deferred, deprecated, or third-party, nothing says so (neither text tag nor dashed stroke).
- **Surprising or ambiguous hops left unexplained:**
  - `L21–L22` (`P[MFA (SMS/TOTP)] --> Q[Session Cookie] --> A[Web Button (Click)]`) implies MFA issues the session cookie directly to a UI button rather than Auth issuing it to the client.
  - `L15` (`M[Worker] --> D[User Service]`) and `L17` (`N[Search] --> D[User Service]`) show reverse edges with no stated purpose (callback? enrichment read? cache invalidation?).
  - `L3–L4` (`B[Auth] --> C[us-east-1] --> D[User Service]`) draws a region as a hop in the call chain instead of a boundary.
  - `L5` (`D --> E[orders.total_cents]`) points directly to a column with no owning database or table named.
  - `L23–L24` (`D --> R[Metrics] --> J[BI Dashboard]`) implies the BI Dashboard queries Metrics directly alongside `Warehouse` (`L10`).

### High — Wrong notation & severe abstraction clash
One `flowchart` tries to answer four separate questions: auth/session sequencing, service topology, async/analytics pipelines, and database column usage. It mixes **6 incompatible zoom levels** as peer boxes:
- **UI control:** `A[Web Button (Click)]` (`L2`)
- **Browser artifact:** `Q[Session Cookie]` (`L21`)
- **Cloud region / boundary:** `C[us-east-1]` (`L3`)
- **Database column:** `E[orders.total_cents]` (`L5`)
- **Auth step / method:** `P[MFA (SMS/TOTP)]` (`L20`)
- **Logical services, infra, and sinks:** `B`, `D`, `F`, `G`, `H`, `I`, `J`, `K`, `L`, `M`, `N`, `O`, `R` (also blurring service vs. data store vs. third-party vendor).

### Medium — Scope, density, crossings & opaque IDs
- **Over node budget:** 18 nodes and 23 edges exceed the ~10–12 primary-node guideline for a readable flowchart.
- **Hub + cycles force crossings:**
  - `D` (`User Service`) has **9 connections** (4 in: `C`, `K`, `M`, `N`; 5 out: `E`, `F`, `K`, `L`, `R`).
  - **4 cycles:** `D-K-D` (`L11–L12`), `D-L-M-D` (`L13–L15`), `D-L-M-N-D` (`L13–L14`, `L16–L17`), and `A-B-P-Q-A` (`L2`, `L20–L22`).
  - **Converging sinks:** `I` (`Warehouse`, fed by `H` and `O`) and `J` (`BI Dashboard`, fed by `I` and `R`).
- **Single-letter IDs (`A`–`R`):** diffs like `M --> D` or `O --> I` are unreadable without scrolling back to node definitions.
- **No `subgraph` boundaries:** client, region, core request path, async loop, and BI/reporting float in one flat layer.

### Medium — Edge semantics & reading direction
- **0 of 23 edges are labeled:** no actions, payloads, or protocols (read vs. write, HTTP vs. event vs. SQL, enqueue vs. callback).
- **Sync, async, return, and telemetry links all use `-->`:** `L --> M` (queue consumption), `Q --> A` (cookie delivery), `D --> R` (metrics emission), and `K --> D` (cache return) look identical.
- **No clear terminal state on the auth flow:** `Q --> A` loops back to the entry node.
- **`TD` fights wide fan-out + back-edges:** GitHub's layout stacks vertically and routes return edges across the whole diagram; `LR` suits service/data flows better.

### Low — Syntax hygiene & accessibility
- **Line 1 (`graph TD`):** legacy alias; prefer `flowchart LR` (or `TB` for narrow layouts).
- **Identical shapes for every role:** data stores (`Cache`, `Warehouse`), queue (`Queue`), services, UI, and BI dashboard all use plain rectangles `[...]`. Using cylinders `[("...")]` and subroutine `[["..."]]` conveys role in grayscale and both light/dark themes.
- **No `accTitle:` / `accDescr:` metadata** for screen readers.

---

## Cleanup Plan (3-diagram split, all 18 nodes & 23 edges kept)

| Diagram | Notation | Question answered | Original nodes / edges covered | Budget |
| --- | --- | --- | --- | --- |
| **1. Auth & Session Flow** | `sequenceDiagram` | How does a click authenticate, complete MFA, return a cookie, and reach `User Service`? | `A`, `B`, `C` (region note), `D`, `P`, `Q` — edges `L2`, `L3–L4`, `L20–L22` | 4 participants (budget: 5–7) |
| **2. Core Request & Payment Flow** | `flowchart LR` | What does `User Service` touch on the main request/payment path (plus stubs to Diagram 3)? | `B`, `C` (subgraph), `D`, `E` (flagged column), `F`, `G`, `K`, plus stubs `H`, `L`, `R` — edges `L3–L8`, `L11–L13`, `L23` | 9 nodes, 9 edges, 1 subgraph |
| **3. Async Processing, Analytics & Observability** | `flowchart LR` | How do queue workers, search, audit, analytics, and metrics feed `Warehouse` and `BI Dashboard`? | `D`, `F`, `H`, `I`, `J`, `L`, `M`, `N`, `O`, `R` — edges `L8–L10`, `L13–L19`, `L23–L24` | 10 nodes, 12 edges |
| *(Optional, later)* | `erDiagram` | Where does `orders.total_cents` live? | Move `E` out of Diagram 2 once the actual table, keys, types, and cardinality are confirmed | — |

---

## Fixed Mermaid Split

### 1. Auth & Session Flow

```mermaid
sequenceDiagram
  accTitle: Authentication and Session Flow
  accDescr: Flow from web client click through Auth and MFA to session cookie delivery and handoff to User Service.
  participant client as Web Client (Button Click)
  participant auth as Auth
  participant mfa as MFA (SMS/TOTP)
  participant userSvc as User Service (us-east-1)
  client->>auth: Click triggers auth [verify protocol]
  auth->>mfa: Request MFA (SMS/TOTP)
  mfa-->>client: Session Cookie [verify issuer - MFA vs Auth]
  auth->>userSvc: Forward request into us-east-1 [verify trigger]
```

*(Note: `sequenceDiagram` labels are intentionally unquoted because Mermaid prints quotes literally in sequence participants and messages. No failure or timeout branches are drawn because none were supplied.)*

### 2. Core Request & Payment Flow

```mermaid
flowchart LR
  accTitle: Core Request and Payment Flow
  accDescr: Direct service, cache, payment, and column-level touchpoints around User Service, with handoff stubs to Diagram 3.
  classDef verifyItem stroke-dasharray:5 5

  auth["Auth (see Diagram 1)"]

  subgraph usEast1["us-east-1 [verify scope]"]
    userSvc["User Service"]
  end

  cache[("Cache")]
  ordersCol["orders.total_cents [column - verify table/DB]"]
  payment["Payment"]
  email["Email"]
  analyticsStub["Analytics (see Diagram 3)"]
  queueStub[["Queue (see Diagram 3)"]]
  metricsStub["Metrics (see Diagram 3)"]

  auth -->|"route [verify]"| userSvc
  userSvc -->|"read/write [verify]"| cache
  cache -->|"return [verify]"| userSvc
  userSvc -->|"read/write [verify]"| ordersCol
  userSvc -->|"call [verify]"| payment
  payment -.->|"notify [sync vs async?]"| email
  payment -.->|"emit [sync vs async?]"| analyticsStub
  userSvc -.->|"enqueue [verify]"| queueStub
  userSvc -.->|"emit [verify]"| metricsStub

  class ordersCol verifyItem
```

### 3. Async Processing, Analytics & Observability

```mermaid
flowchart LR
  accTitle: Async Processing, Analytics, and Observability
  accDescr: Queue worker loop, search and audit links, analytics warehouse flow, and BI Dashboard inputs.

  userSvc["User Service (see Diagram 2)"]
  queue[["Queue"]]
  worker["Worker"]
  search["Search [verify index vs service]"]
  audit["Audit [verify service vs store]"]
  payment["Payment (see Diagram 2)"]
  analytics["Analytics"]
  warehouse[("Warehouse")]
  metrics["Metrics [verify store vs collector]"]
  bi["BI Dashboard"]

  userSvc -.->|"enqueue [verify]"| queue
  queue -.->|"consume [verify]"| worker
  worker -.->|"callback/update [verify]"| userSvc
  worker -.->|"index/query [verify]"| search
  search -.->|"callback/result [verify]"| userSvc
  worker -.->|"record [verify]"| audit
  audit -.->|"load [verify]"| warehouse
  payment -.->|"emit [verify]"| analytics
  analytics -.->|"load [verify]"| warehouse
  warehouse -->|"query [verify]"| bi
  userSvc -.->|"emit [verify]"| metrics
  metrics -->|"query [verify]"| bi
```

**Legend (Diagrams 2 & 3):** solid arrows (`-->`) = direct/request-path or query links from the original graph; dotted arrows (`-.->`) = queued, callback, telemetry, or sync-vs-async-unconfirmed links; cylinders = data stores; double-bordered box = queue; dashed box border = abstraction mismatch needing schema verification. No custom fills or colors are set, so light/dark and grayscale rendering remain legible.

---

## Verify with author before merging

- **`us-east-1` scope (`C`):** which components live inside `us-east-1` (only `User Service`, or also `Auth`, `Cache`, `Queue`, `Worker`, `Search`, `Audit`)?
- **`orders.total_cents` (`E`):** which database and table own this column, and does `User Service` read or write it? (Replace the flagged box with a separate `erDiagram` once confirmed.)
- **Surprising direct edges:**
  - Does `MFA (SMS/TOTP)` (`P`) really send `Session Cookie` (`Q`) directly to the client, or return to `Auth` (`B`) first?
  - What do the reverse edges `Worker -> User Service` (`M -> D`) and `Search -> User Service` (`N -> D`) do?
  - Does `BI Dashboard` (`J`) query `Metrics` (`R`) directly in addition to `Warehouse` (`I`)?
- **Component types & protocols:** are `Search`, `Audit`, and `Metrics` services, stores, or third-party tools? Which edges off `Payment` (`G`, `H`) and `User Service` (`L`, `R`) are synchronous vs. async/event-driven, and what are the actual protocols/payloads for all 23 edges?
- **Status & failure paths:** are all 18 items live today (none planned or deprecated)? Should auth/MFA failures or worker retry/dead-letter paths be documented separately?
