**Verdict: `REDRAW`**

The diagram fails GitHub's Mermaid parser on unquoted punctuation and combines 18 nodes, 23 directed edges, 4 directed cycles, and 6+ incompatible abstraction levels into one `graph TD` view. Quoting labels alone will fix parsing, but engineers still need a split by question to make it readable.

### What already works
- Uses consistent `-->` flowchart arrows (no invalid `->`) and avoids the reserved lowercase `end` node ID.
- Uses neutral default styling with no color-only meaning, so it stays safe across light, dark, and grayscale views.

---

### Findings (ranked by impact)

1. **High — Unquoted parser-breaking punctuation (why GitHub preview breaks)**
   - Line 2: `A[Web Button (Click)]` — unquoted `(` and `)` inside `[...]` collide with Mermaid's rounded/stadium shape delimiters.
   - Line 20: `P[MFA (SMS/TOTP)]` — unquoted `(`, `/`, and `)` inside `[...]` trigger lexer/parse failures.
   - Minor hardening: `C[us-east-1]` and `E[orders.total_cents]` contain `-`, `.`, and `_`; quote all labels containing punctuation for parser safety across Mermaid versions.
   - **Immediate syntax-only hotfix** (unblocks rendering, does not fix readability):
     - `A["Web Button (Click)"] --> B["Auth"]`
     - `B --> P["MFA (SMS/TOTP)"]`

2. **High — Ambiguous or misleading relationships (truthfulness / status clarity)**
   - `B[Auth] --> C[us-east-1] --> D[User Service]` (lines 3–4) models a cloud region as a runtime hop instead of a deployment boundary (`subgraph`).
   - `D --> E[orders.total_cents]` (line 5) draws a database column as a downstream service node, with no owning table or database shown.
   - `B --> P[MFA (SMS/TOTP)] --> Q[Session Cookie] --> A` (lines 20–22) skips whether MFA is conditional, omits failure/rejection paths, and implies MFA directly mints and sends `Session Cookie` to the button.
   - `M --> D`, `N --> D`, and `K --> D` (lines 12, 15, 17) give no indication whether each return arrow is a query response, callback, webhook, or sync job.
   - No status markers or legends exist if any node is planned or deprecated rather than live.

3. **High — Wrong notation for mixed questions**
   - One flowchart tries to carry three distinct views:
     - Time-ordered login/MFA/cookie hand-off (`A -> B -> P -> Q -> A`) → belongs in a **`sequenceDiagram`**.
     - Service topology, async queue/worker, and analytics/telemetry pipelines → belongs in split **`flowchart LR`** diagrams.
     - Schema field (`orders.total_cents`) → belongs in an **`erDiagram`** (or prose note) once the table/keys are confirmed.

4. **High — Severe abstraction mismatch**
   - Peer nodes mix: a **UI control/event** (`Web Button (Click)`), a **browser artifact** (`Session Cookie`), an **auth method** (`MFA (SMS/TOTP)`), a **cloud region** (`us-east-1`), **logical services** (`Auth`, `User Service`, `Payment`, `Email`, `Worker`, `Search`, `Audit`, `Analytics`, `Metrics`), **infrastructure stores** (`Cache`, `Queue`, `Warehouse`), a **database column** (`orders.total_cents`), and a **reporting UI** (`BI Dashboard`).

5. **Medium — Density, hub fan-out, and backward cycles**
   - **18 nodes (`A`–`R`) and 23 directed edges** exceed the ~10–12 primary-node readability budget.
   - `D` (`User Service`) is a **9-edge hub** (4 incoming: `C`, `K`, `M`, `N`; 5 outgoing: `E`, `F`, `K`, `L`, `R`), and `M` (`Worker`) fans out to 3 targets (`D`, `N`, `O`).
   - **4 directed cycles** fight top-down (`TD`) layout and create crossings:
     - `A -> B -> P -> Q -> A`
     - `D -> K -> D`
     - `D -> L -> M -> D`
     - `D -> L -> M -> N -> D`
   - Converging paths to `I` (`H`, `O`) and `J` (`I`, `R`) cut across unrelated layers.

6. **Medium — Missing edge labels, sync/async distinction, shapes, and direction**
   - All **23 edges are unlabeled** solid `-->`, hiding what moves over each hop and making async work (`Queue`, `Worker`, `Audit`, `Analytics`, `Metrics`) look identical to synchronous calls.
   - All nodes use plain rectangles `[...]`, obscuring stores (`Cache`, `Warehouse`) vs queues (`Queue`) vs services.
   - Uses legacy `graph TD` (line 1) instead of `flowchart LR` (better suited for wide GitHub READMEs and left-to-right flows).

7. **Low — Opaque IDs and accessibility metadata**
   - Single-letter IDs (`A`–`R`) obscure PR diffs and parser error messages; replace with short descriptive IDs (`userSvc`, `payment`, `warehouse`).
   - No `accTitle:` / `accDescr:` headers for screen readers. Avoid inline YAML `config:` frontmatter so GitHub's light/dark themes render cleanly.

---

### Cleanup & split plan

Every original node (`A`–`R`) and edge (23 total) maps cleanly to one of three focused views plus one schema note — nothing is dropped silently and no unconfirmed components are invented:

| View | Notation | Covers (original IDs) | Question answered |
| --- | --- | --- | --- |
| 1. Core runtime & async work | `flowchart LR` | `A` (as Web Client), `B`, `C` (as `subgraph`), `D`, `F`, `G`, `K`, `L`, `M`, `N` (9 nodes) | How requests, payment/email, cache, and background worker/search connect |
| 2. Telemetry, audit & analytics | `flowchart LR` | `D`, `F`, `M`, `H`, `O`, `R`, `I`, `J` (8 nodes) | How operational events and metrics reach `Warehouse` and `BI Dashboard` |
| 3. Auth & MFA flow | `sequenceDiagram` | `A`, `B`, `P`, `Q` (3 participants) | Order of authentication, MFA verification, and cookie return |
| Schema note (outside flowcharts) | Note / future `erDiagram` | `E` (`orders.total_cents`) | Document once owning database/table is confirmed |

#### 1. Core request & async work (`flowchart LR`)

```mermaid
flowchart LR
  accTitle: Core request and async work flow
  accDescr: Runtime connections from Web Client through Auth and User Service to Payment, Email, Cache, Queue, Worker, and Search.

  client["Web Client"]
  auth["Auth"]

  subgraph usEast1["us-east-1 (verify scope)"]
    userSvc["User Service"]
  end

  cache[("Cache")]
  payment["Payment"]
  email["Email"]
  queue[["Queue"]]
  worker["Worker"]
  search["Search"]

  client -->|"request (verify trigger)"| auth
  auth -->|"forward (verify protocol)"| userSvc
  userSvc <-->|"read/write (verify)"| cache
  userSvc -->|"charge (verify sync/async)"| payment
  payment -.->|"notify (verify sync/async)"| email
  userSvc -.->|"enqueue (verify)"| queue
  queue -.->|"consume"| worker
  worker -.->|"callback/update (verify)"| userSvc
  worker -.->|"index/update (verify)"| search
  search -.->|"return/sync (verify)"| userSvc
```

*Line styles: solid arrows (`-->` / `<-->`) mark assumed synchronous or primary paths; dotted arrows (`-.->`) mark assumed async/queued paths (paired with edge labels so meaning does not depend on dash style alone). Shapes: rectangles for clients/services, cylinder for stores, subroutine box for queues. `Analytics`, `Audit`, and `Metrics` links from `User Service`, `Payment`, and `Worker` continue in Diagram 2.*

#### 2. Telemetry, audit & analytics pipeline (`flowchart LR`)

```mermaid
flowchart LR
  accTitle: Telemetry, audit, and analytics pipeline
  accDescr: Data flows from User Service, Payment, and Worker into Analytics, Audit, Metrics, Warehouse, and BI Dashboard.

  userSvc["User Service"]
  payment["Payment"]
  worker["Worker"]
  analytics["Analytics"]
  audit["Audit"]
  metrics["Metrics"]
  warehouse[("Warehouse")]
  bi["BI Dashboard"]

  payment -.->|"emit event (verify)"| analytics
  analytics -.->|"load (verify)"| warehouse
  worker -.->|"record audit (verify)"| audit
  audit -.->|"load (verify)"| warehouse
  userSvc -.->|"report metrics (verify)"| metrics
  metrics -.->|"feed (verify)"| bi
  warehouse -->|"query/feed (verify)"| bi
```

#### 3. Authentication & MFA flow (`sequenceDiagram`)

```mermaid
sequenceDiagram
  accTitle: Authentication and MFA flow
  accDescr: Sequence view of Web Client, Auth, MFA, and Session Cookie extracted from the original diagram.

  participant client as Web Client
  participant auth as Auth
  participant mfa as MFA (SMS/TOTP)

  client->>auth: Request (Web Button click)
  auth->>mfa: Verify MFA (SMS/TOTP)
  Note over auth,mfa: Failure and retry behavior not in original
  mfa-->>client: Session Cookie (verify Auth vs MFA issuer)
```

*Schema node `E` (`orders.total_cents`): excluded from the service flowcharts above because it is a column, not a service. Record it in an `erDiagram` once its owning database and table are confirmed.*

---

### Verify with author
- **Deployment boundary (`us-east-1`):** Which services besides `User Service` run inside `us-east-1` (the original only placed `us-east-1` between `Auth` and `User Service`)?
- **`orders.total_cents` (`E`):** Which database/table owns it, and does `User Service` access it directly or through an omitted Orders service?
- **Auth & MFA hand-off (`B`, `P`, `Q`):** Is MFA required or conditional, what happens on failure/timeout, and does `Auth` or `MFA` issue `Session Cookie`?
- **Sync vs async transports:** Confirm exact protocols/transports for `User Service` ↔ `Cache`, `Payment` → `Email`, `Payment` → `Analytics`, `Worker` ↔ `User Service`, `Search` → `User Service`, `Worker` → `Audit` → `Warehouse`, and `User Service` → `Metrics` → `BI Dashboard` (and whether any flow goes directly via the `Queue` or a separate metrics store).
- **Click trigger (`A`):** Does the button click represent login, checkout/payment, or another action (the original chains `Web Button (Click) -> Auth -> User Service -> Payment`)?
- **Live vs planned status:** Confirm whether every node above is live; tag any planned or deprecated component with `[planned]`/`[deprecated]` and a dashed border.
