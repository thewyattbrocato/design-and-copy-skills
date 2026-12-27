# Notation and syntax guide

Load when writing Mermaid or Graphviz DOT, picking exact arrow or cardinality symbols, or checking parser hazards. Rules reflect standard Mermaid and DOT parsers; verify against the repository's pinned renderer version when using newer syntax.

## Flowchart and architecture views (Mermaid)

- Prefer `flowchart LR` (wide screens, docs) or `flowchart TB` (narrow columns, layered stacks) over the legacy `graph` alias.
- Use short, meaningful alphanumeric IDs (`client`, `api`, `catalogDb`) rather than single letters (`A`, `B`, `C`) so diffs remain readable.
- **Quote any label containing punctuation**, spaces with symbols, parentheses, brackets, braces, slashes, colons, or quotes:
  - Bad: `api[Gateway (Public)]` or `mfa[Verify (SMS/Email)]`
  - Good: `api["Gateway (Public)"]` or `mfa["Verify (SMS/Email)"]`
- Never use lowercase `end` as a node ID (it collides with the `subgraph ... end` keyword). Use `done`, `endNode`, or `END`.
- Flowchart arrows use `-->` (solid), `-.->` (dotted/async/optional), or `==>` (emphasized), not `->`. Always quote edge labels with special characters: `-->|"POST /v1/jobs"|`.
- Use shapes consistently for meaning:
  - Rectangle `["Service"]` for apps, APIs, workers, and external systems.
  - Cylinder `[("Store")]` for databases, buckets, or persistent stores.
  - Subroutine `[["Queue"]]` or plain labeled box for queues/buses (be consistent).
  - Diamond `{"Decision"}` for branching conditions, with the condition on each outgoing arrow.
- Group related layers with `subgraph` blocks (for example Client, Core Services, Data, External), giving each an explicit readable title and its own `direction` only if it improves alignment without tangling external edges. Limit nesting to 1 to 2 levels.
- Add `accTitle:` and `accDescr:` directly beneath the diagram header when accessibility metadata is helpful or the renderer supports it.
- Separate planned or deprecated nodes with explicit dashed borders and text tags:
  ```mermaid
  flowchart LR
    classDef planned fill:#f8fafc,stroke:#475569,stroke-width:1.5px,stroke-dasharray:5 5,color:#0f172a
    gw["API Gateway"] -->|"HTTPS"| svc["Catalog Service"]
    svc -->|"SQL"| db[("Catalog DB")]
    svc -.->|"emit event"| bus["Event Bus [planned]"]
    class bus planned
  ```
  Note: inline `classDef` fills must stay high contrast across the target background, or rely on neutral strokes and text tags so dark-mode renderers remain legible.

## Sequence diagrams (Mermaid)

- Declare participants explicitly along the top row (caller on the left, downstream dependencies rightward, async sinks far right). **Time runs strictly top to bottom**, never left to right. Keep participant count around 5 to 7 for readability; split sub-flows past that.
- Distinguish arrow types consistently:
  - `->>` synchronous call or request
  - `-->>` synchronous reply or return value
  - `-)` or `-->)` asynchronous fire-and-forget emission (state in a note or label if a viewer renders it subtly)
  - `-x` or `--x` explicit failed/rejected call when a failure response exists
- Wrap conditional and failure paths in `alt` / `else` / `end` blocks (or `opt` / `loop` when appropriate). Make negative guarantees explicit (for example, that a database write does not execute on the error branch).
- For a **timeout** (where no reply arrives), do not draw a fake response arrow returning from the timed-out participant; represent the caller-side timeout with a `Note` inside the `alt` branch instead.
- Use `activate` / `deactivate` (or `+`/`-` suffixes) only when execution lifetime clarifies concurrency or blocking; omit if it adds clutter.
- Include only supplied payloads, status codes, headers, or event names in message labels. Do not fabricate timeouts, retry counts, or auth schemes.

## State machines (Mermaid)

- Use `stateDiagram-v2`.
- Include an explicit initial transition `[*] --> FirstState` and explicit terminal transitions `FinalState --> [*]` (or clearly mark terminal states so readers distinguish dead ends from missing edges).
- Label every transition with the concrete event or guard condition (`StateA --> StateB : trigger`).
- Avoid hiding multiple independent lifecycles in one diagram; split them or use clearly separated composite states only when genuinely nested.
- Do not mix system components (like a database name) into a state diagram unless as a brief transition note.

## Entity-relationship diagrams (Mermaid)

- Use `erDiagram` and match both relationship line style and crow's-foot cardinality:
  - **Line style**: `--` (solid, identifying) when the child's primary key includes the parent's key; `..` (dotted, non-identifying) when the child has its own independent primary key referencing the parent via a foreign key (default for most surrogate-key schemas).
  - **Cardinality** (replace `--` with `..` for non-identifying relationships):
    - `||--||` or `||..||` exactly one to exactly one
    - `||--o{` or `||..o{` exactly one to zero or many
    - `||--|{` or `||..|{` exactly one to one or many
    - `|o--o{` or `|o..o{` zero or one (optional/nullable FK) to zero or many
    - `}o--o{` or `}o..o{` zero or many to zero or many
- Include only supplied tables, column names, types, and constraints (`PK`, `FK`, `UK`). Never invent audit columns (`created_at`, `updated_at`), join tables, indexes, or enums. Note plainly that Mermaid `erDiagram` does not enforce or visually link specific FK columns to their referenced PK column, or model schema ownership natively — put concise inline comments or a 1-line note directly beneath the diagram if readers need that mapping.
- Keep relationship labels short verb phrases (`"owns"`, `"attaches to"`, `"records"`).
- When a foreign key is nullable or creates a dual path (for example a child pointing both to a parent and optionally to an intermediate record), call out that rule in one short line beneath the diagram.

## Graphviz DOT

- Set `rankdir=LR` (wide) or `rankdir=TB` (tall) explicitly; never leave direction to chance.
- Apply clean defaults for `node [shape=box, style=rounded, fontname="sans-serif"]` and `edge [fontsize=10]` so rendered graphs stay legible.
- Use `cluster_` prefix on `subgraph` names so Graphviz actually draws a grouped boundary box.
- Always quote IDs or labels with punctuation, spaces, hyphens, or parentheses.
- Pair any color attribute (`color=...`) with `style=dashed` or `style=dotted` and a text tag (`[planned]`, `[deprecated]`) in the label so grayscale and color-blind readers never lose meaning.
- Avoid putting raw `color=red` or `color=green` on edges with no label or style difference.
