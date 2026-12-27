## Verdict Summary

| Proposal | Decision | Keep | Drop / Change |
| :--- | :--- | :--- | :--- |
| **1. Unique `Alt+<Key>` / `Ctrl+Shift+<Key>` for all 55 commands** | **Drop & replace** | Universal keyboard reachability (via `Ctrl+K`) and OS-aware modifier labeling (`Ctrl` / `⌘`). | **Drop** 1:1 global chords and ban custom `Alt+` / `Ctrl+Shift+` bindings. **Change** to a tiered grammar: ~6 global chords, two-key `G`/`C` sequences, contextual list keys, and palette-only for the rest. |
| **2. Flat alphabetical list of 55 commands incl. variants** | **Drop & replace** | Single unified `Ctrl+K` entry point; direct typed access to parameterized variants; alphabetical order *only* as a tie-breaker. | **Drop** flat alphabetical sorting and top-level variant sprawl. **Change** to a context-first, domain-grouped, two-level palette (`Set status…` → sub-view) with compound-query bypass. |
| **3. Blank dropdown until ≥ 2 chars typed** | **Drop** | Minimum 2-character gate *only* on the remote purchase-order (PO) search API. | **Drop** the blank state and local character gate. Render browse groups immediately at 0 chars and filter local commands instantaneously at 1 char. |
| **4. Hold all results for ~750 ms remote PO API** | **Drop & replace** | The goal that rows never shift or hijack selection when remote results arrive. | **Drop** blocking local results on the network. **Change** to instant local-first rendering (`<16 ms`) with a fixed, reserved remote PO slot below commands and ID-locked focus. |

---

## 1. Decisions & Rationale

### Part 1: Drop 55 unique `Alt+<Key>` / `Ctrl+Shift+<Key>` shortcuts
- **Why it breaks on desktop web:** `Ctrl+Shift+<Key>` collides with reserved browser shortcuts (`T`, `N`, `W`, `I`, `J`, `C`, `B`, `R`, `P`, `Tab`, `A`, `O`, `D`, etc.). `Alt+<Key>` collides with Windows menu accelerators (`Alt+F`, `E`, `V`, `D`, `H`), breaks macOS (where `Option` emits diacritics/special characters), and collides with `AltGr` on European keyboards. Even without collisions, 55 arbitrary letters are unmemorable and create high fat-finger risk for destructive PO/admin actions.
- **Keep:** Every command remains keyboard-reachable (through `Ctrl+K`), and UI hints render the user's native modifier (`Ctrl` on Windows/Linux, `⌘` on macOS).
- **Warehouse guardrail:** Barcode scanners act as HID keyboards emitting rapid keystrokes. All sequence and single-key shortcuts **must be suppressed** inside editable controls and active scan fields, and exposed behind a single toggle for scanner-heavy workstations (also required for WCAG 2.1 SC 2.1.4).

### Part 2: Drop flat alphabetical list with top-level variants
- **Why it breaks:** Alphabetical order breaks domain mental models (`Approve`, `Close`, `Create`, and `Set status` scatter from A to S). Promoting every parameterized variant (`Set status: Draft / Sent / Partially received / Closed`, export formats, label sizes) as a top-level row floods the list with repetitive noise, pushes real workflows off screen, and exposes no-op commands when no record is selected.
- **Keep:** One unified `Ctrl+K` launcher (don't split commands and search in v1), alphabetical order *only* to break relevance ties within a group, and **direct typed matching** on variant keywords (e.g., typing `"closed"` or `"status closed"` surfaces `Purchase Orders · Set status › Closed` as a deep-jump result without cluttering the default browse view).
- **Change:** Collapse parameterized families into parent commands suffixed with `…` that drill into a second step showing only valid options (e.g., valid status transitions from the record's current state).

### Part 3: Drop blank state and 2-char local gate
- **Why it breaks:** A blank palette looks broken, eliminates shortcut/feature discovery, and delays single-letter filtering even though all 55 commands live in client memory (~a few KB, zero backend cost).
- **Keep:** Keep the `≥ 2` trimmed-character threshold **strictly for firing the remote PO search API** to protect the backend from broad wildcard queries.
- **Change:**
  - `0` chars → instant curated browse view (context, recent, quick actions, grouped domains).
  - `1` char → instant local command filter (`<16 ms`) + subtle muted prompt in the remote slot: `Type 1 more character to search purchase orders…`
  - `2+` chars → instant local command filter + debounced remote PO search.

### Part 4: Drop blocking all results on the 750 ms PO API
- **Why it breaks:** 750 ms (easily 1.5–3 s on warehouse Wi-Fi) feels stalled and punishes the majority case where the user only wants a local command (`New stock transfer`, `Export…`, `Cycle counts`).
- **Keep:** Engineering's underlying concern is right—**rows must never jump under the cursor or trigger an accidental mis-click when remote results arrive.**
- **Change:** Render local commands synchronously on frame 1 and solve layout shift structurally with the non-shifting contract defined in Section 3 below.

---

## 2. Committed Shortcut Grammar

Use `Mod` internally (`Ctrl` on Windows/Linux, `⌘` on macOS). **Policy: zero custom `Alt+<Key>` or `Ctrl+Shift+<Key>` command bindings in v1.**

### Tier 1 — Global modifier & chrome chords (active everywhere except Scan Lock)
| Binding | Action | Guard / Rule |
| :--- | :--- | :--- |
| `Mod+K` | Open Command Palette | Works even from inside text inputs so users can always jump out. |
| `Mod+Enter` | Submit / primary confirm | Only inside open forms, drawers, or modals. |
| `Mod+S` | Save draft / persist form | Calls `preventDefault()` *only* when a dirty editable form is open. |
| `Mod+Z` | Undo last reversible toast action | Active *only* when no text input has focus (never hijacks native text undo). |
| `Esc` | Layered dismiss | One layer per press: clear query → pop palette sub-view → close overlay/drawer → clear row selection. |

### Tier 2 — Two-key sequences (1,000 ms timeout; disabled in editable/scan inputs)
Pressing `G` or `C` enters a `pendingPrefix` state for 1,000 ms (displaying a compact bottom-left hint strip of valid follow-up keys) so follow-up letters never collide with Tier 3 single keys.

- **`G` then `<key>` — Go to (all 7 domains + home)**
  - `G` `D` — Dashboard / Home
  - `G` `P` — Purchase Orders
  - `G` `T` — Stock Transfers
  - `G` `S` — Suppliers
  - `G` `C` — Cycle Counts
  - `G` `B` — Barcodes / Scan Station
  - `G` `E` — Exports
  - `G` `A` — Admin Settings *(hidden if user lacks permission)*
- **`C` then `<key>` — Create new (opens creation form/drawer; never silently commits)**
  - `C` `P` — New purchase order
  - `C` `T` — New stock transfer
  - `C` `S` — New supplier
  - `C` `C` — New cycle count
  - `C` `B` — Create / print barcode label

*(Exports and Admin Settings intentionally have no `C` binding—exports are parameterized actions and admin changes are low-frequency.)*

### Tier 3 — Contextual list & utility keys (disabled in editable/scan inputs)
| Binding | Scope | Action |
| :--- | :--- | :--- |
| `/` | Current list view | Focus view filter/search input |
| `?` | Global (non-input) | Open keyboard shortcuts reference sheet (shows active OS keys + opt-out toggle) |
| `J` / `K` or `↑` / `↓` | List / table | Move active row focus |
| `X` | List / table | Toggle selection on focused row |
| `Shift+↑` / `Shift+↓` | List / table | Extend selection range |
| `Enter` | List / table | Open focused record |
| `E` | Focused record | Edit focused record |
| `S` | Focused / selected PO(s) or Transfer(s) | Open `Ctrl+K` directly at `Set status…` sub-view (never changes status directly) |
| `B` | Focused record | Open barcode / print action picker for focused record |
| `M` | Focused / selected row(s) | Open `Ctrl+K` scoped to the focused/selected record(s) |

### Tier 4 — Palette-only (remaining ~35 commands)
- All parameterized variants (`Set status: Draft/Sent/Partially received/Closed`, export formats, label templates), secondary utilities, destructive actions (`Close PO`, `Void`, `Delete`), and all admin settings commands.
- **Safety rule:** No destructive or irreversible action gets a global chord or bare single key.
- **Input & accessibility rules:**
  - Suppress Tiers 2–3 whenever focus is in `<input>`, `<textarea>`, `<select>`, `[contenteditable]`, or an active **Scan Station** capture field (and offer a `"Pause shortcuts during scan bursts"` guard on barcode views).
  - Never override browser-critical chords: `Mod+T`, `Mod+W`, `Mod+N`, `Mod+R`, `Mod+P`, `Mod+F`, `Mod+L`, `Mod+D`.
  - Provide a single user preference: **Enable single-key & sequence shortcuts** (default ON; reachable from Preferences and the `?` sheet).

---

## 3. Committed `Ctrl+K` Command-Palette Structure

**Geometry:** Top-anchored at ~`15vh` (never vertically centered, so height changes never jump the input box), max height `440–480 px` with internal scroll, fixed `40 px` row height, and a persistent 1-line footer legend (`↑↓ Navigate  Enter Run  Backspace Back  Esc Close`). Show shortcut keycaps right-aligned **only** on commands that have a Tier 1–3 binding.

### State A: Root / Browse (0 characters)
Collapse parameterized variants into parent commands ending with `…` (turning the 55-item flat list into a smaller, scannable set of domain-grouped parent commands). Hide role-disallowed Admin commands and inapplicable context actions in browse mode.

```text
┌─────────────────────────────────────────────────────────────┐
│  Search commands or purchase orders…                   Esc  │
├─────────────────────────────────────────────────────────────┤
│  CURRENT CONTEXT  (only when viewing/selecting a record)    │
│    Set status…   PO-10428 · Currently: Sent              S  │
│    Receive items…                                           │
│    Print barcode label…                                  B  │
│                                                             │
│  RECENT  (max 3–4, localStorage)                            │
│    PO-10428 · Acme Fasteners                                │
│    Export…                                                  │
│                                                             │
│  QUICK ACTIONS  (curated 4–5)                               │
│    New purchase order                                  C P  │
│    New stock transfer                                  C T  │
│    Start cycle count                                   C C  │
│    Scan barcode                                        G B  │
│                                                             │
│  ALL COMMANDS  (grouped by the 7 domains)                   │
│    Purchase Orders  · Stock Transfers  · Suppliers          │
│    Cycle Counts     · Barcodes         · Exports            │
│    Admin Settings   (bottom, role-gated)                    │
├─────────────────────────────────────────────────────────────┤
│  ↑↓ Navigate   Enter Run/Open   Backspace Back   Esc Close  │
└─────────────────────────────────────────────────────────────┘
```

*(Note: list parent commands directly under each domain header—no extra click to expand folders; alphabetical tie-breaking only within a domain.)*

### State B: Parameterized Sub-View (Drill-In)
Triggered by selecting a `…` parent command (or pressing `S` on a PO/transfer).

```text
┌─────────────────────────────────────────────────────────────┐
│  [PO-10428 › Set status ×]  Choose status…             Esc  │
├─────────────────────────────────────────────────────────────┤
│  VALID TRANSITIONS                                          │
│    Partially received                                       │
│    Closed  (requires confirmation)                          │
│                                                             │
│  CURRENT                                                    │
│    Sent  (current status — no change)                       │
├─────────────────────────────────────────────────────────────┤
│  ↑↓ Navigate   Enter Apply   Backspace Back   Esc Back      │
└─────────────────────────────────────────────────────────────┘
```

- **Drill-in keys:** `Enter` / `→` opens sub-view; `Backspace` on an empty input (or clicking the chip) pops up one level; `Esc` clears query → pops sub-view → closes palette.
- **Invalid transitions:** Show valid next states first; mark the current state muted (never silently execute a no-op).
- **Direct deep-jump bypass:** From the root input, typing `"closed"`, `"status closed"`, `"partially"`, or `"csv"` fuzzy-matches leaf synonyms and surfaces `Purchase Orders · Set status › Closed` or `Exports · Export › CSV` immediately. If no record is selected for a contextual command, keep it muted with `"Select a purchase order first"` (or route `Enter` into a record picker sub-view).

### State C: Query State (1+ characters) & Non-Shifting Remote Contract
Local **Commands always render above remote Purchase Orders**. That single ordering rule solves layout shift for every case (0, 1, 3, or 5 PO results):
- When the query matches local commands (e.g., `"po"`, `"export"`, `"tran"`), commands stay pinned at the top while POs load below—**zero rows move**.
- When the query is a PO number (e.g., `"PO-10428"` or `"10428"`), local commands naturally match 0 rows, so `Purchase Orders` occupies the top slot automatically with no reordering.

```text
┌─────────────────────────────────────────────────────────────┐
│  po-10                                                 Esc  │
├─────────────────────────────────────────────────────────────┤
│  COMMANDS  (instant, <16 ms, in-memory)                     │
│    No matching commands                                     │
│                                                             │
│  PURCHASE ORDERS  (remote API, ≥ 2 chars)     Loading…      │
│    ▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒  ▒▒▒▒▒▒▒           (40px fixed)  │
│    ▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒     ▒▒▒▒▒▒            (40px fixed)  │
│    ▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒   ▒▒▒▒▒▒▒           (40px fixed)  │
│  ─────────────────────────────────────────────────────────  │
│    Search all purchase orders for "po-10"                   │
├─────────────────────────────────────────────────────────────┤
│  ↑↓ Navigate   Enter Open   Backspace Clear   Esc Close     │
└─────────────────────────────────────────────────────────────┘
```

**Required remote-loading behaviors:**
1. **Local frame 1 (`<16 ms`):** Match command label, domain, synonyms (`"po"`, `"sku"`, `"csv"`, `"grn"`), and variant keywords synchronously.
2. **Skeleton reservation:** At `≥ 2` trimmed chars, immediately render the `Purchase Orders` header plus 3 fixed-height (`40 px`) skeleton rows and cap inline results at 5 rows + a deterministic `"Search all purchase orders for '<query>'"` action row at the bottom.
3. **Selection lock (keyed by item ID, not index):**
   - If `Commands` has ≥ 1 match, keep highlight on `Commands[0]` when remote results arrive.
   - If the user has pressed `↑` / `↓`, lock highlight to that exact item ID.
   - Only move highlight onto `Purchase Orders[0]` on arrival if `Commands` has 0 matches *and* the user hasn't manually moved focus. While skeletons are showing, `Enter` on a skeleton is a safe no-op (or triggers the fallback `"Search all purchase orders for '<query>'"` row).
4. **Request hygiene:** `150–200 ms` debounce; `AbortController` + monotonic `requestId` so slow earlier responses never overwrite newer queries; 30 s LRU client cache so backspacing returns instantly.
5. **Failure & empty states:** On timeout (4 s) or API error, leave local commands working and replace skeletons with `"Couldn't load purchase orders — Retry"` alongside the fallback search link. On `[]`, show `"No purchase orders match '<query>'"`.
6. **Execution safety & accessibility:**
   - Reversible status changes apply immediately with a 5–8 s **Undo** toast; destructive commands (`Close purchase order`, `Void`, `Delete`) require an inline `Confirm` step or confirmation dialog.
   - Wire `role="combobox"` / `aria-expanded` / `aria-activedescendant` + `role="listbox"` / `role="group"` / `role="option"` and a debounced `aria-live="polite"` region announcing resolved counts.

---

## 4. v1 Engineering Acceptance Checklist
1. Zero custom `Alt+<Key>` or `Ctrl+Shift+<Key>` bindings registered; single-key/sequence shortcuts disabled inside inputs, active scan capture, and when the WCAG 2.1.4 preference toggle is off.
2. `Ctrl+K` at 0 chars renders Context, Recent, Quick Actions, and all 7 domain groups immediately; admin commands are hidden for non-admin roles.
3. Typing 1 char filters local commands in `<16 ms` without firing any remote request.
4. Typing `≥ 2` chars shows local commands immediately, debounces remote PO search at `150–200 ms`, cancels stale requests, and never shifts or steals focus from already-rendered command rows when POs arrive.
5. Variant commands (`Set status…`, `Export…`, `Print barcode label…`) stay collapsed in browse mode, drill into valid-only sub-views on `Enter`, and still match directly when typing leaf keywords like `"closed"` or `"partially received"`.
6. Killing or slowing the PO API to 4+ seconds leaves all local commands fully usable and displays an inline retry + fallback link inside the `Purchase Orders` section.
