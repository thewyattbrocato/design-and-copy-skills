## Decisions at a Glance

| Engineering Proposal | Verdict | Keep | Drop / Change |
| :--- | :--- | :--- | :--- |
| **1. Unique `Alt+<Key>` or `Ctrl+Shift+<Key>` for all 55 commands** | **Drop** | Every one of the 55 commands stays keyboard-reachable. | Drop the 1:1 global hotkey mandate and both modifier schemes. Reserve chords for universal actions, use two-key sequences for nav/create, and leave the tail palette-only. |
| **2. Flat alphabetical 55-row list with exploded parameterized variants** | **Change** | Keep every command and every variant value searchable by keyword/alias. | Drop flat alphabetical sorting and separate top-level variant rows. Group by intent/context and collapse variants behind two-step parent rows (`Set status… ›`) with direct-jump search aliases. |
| **3. Blank `Ctrl+K` dropdown until 2 characters are typed** | **Drop** *(local)* / **Keep** *(remote)* | Keep the 2-character minimum **only** for the remote PO search API. | Drop the blank 0-char and 1-char states. Populate recent/contextual/nav rows on open and filter local commands instantaneously from character 1. |
| **4. Hold all results ~750 ms until PO API returns** | **Change** | Keep the goal of preventing mis-clicks from shifting rows. | Drop blocking local results on the PO API. Render local matches immediately, append remote POs strictly below in a reserved skeleton slot, top-anchor the modal, and lock the active highlight. |

---

## Rationale by Part

### 1. Shortcut Assignment — **Drop**
- **Browser and OS collisions kill v1 on day one.** `Ctrl+Shift+<Key>` collides with standard browser shortcuts (`T` reopen tab, `N` incognito, `W` close window, `I/J/C` DevTools, `R` reload, `P` print, `B` bookmarks, `D` bookmark all, `E` Firefox Network, `S` Edge/OS screenshot, `H/L/M`). `Alt+<Key>` triggers Windows menu-bar mnemonics and macOS `Option` dead keys/special characters (`Option+C` → `ç`, `Option+E` acute accent), breaking text input.
- **Alphabet exhaustion ruins memorability.** Forcing 55 bindings across arbitrary modifiers yields unlearnable chords (`Alt+Q`, `Ctrl+Shift+Y`) that nobody uses—especially warehouse users holding a scanner or clipboard.
- **Power-law usage & safety.** Admin settings and infrequent exports do not earn global hotkeys, and binding destructive mutations (`Close PO`, `Void transfer`, `Cancel`) to global chords creates costly misfires.
- **Reachability stays 100% intact** because every command lives inside `Mod+K`.

### 2. Palette List & Variants — **Change**
- **Alphabetical hides intent.** Users think in object/task ("receive this PO", "go to transfers"), not engineering's starting verb (`Adjust`, `Assign`, `Change`, `Mark`, `Open`, `Set`).
- **Exploded variants flood the list and violate workflow rules.** Expanding every status, export format, and barcode size turns 55 commands into 80–100+ noisy rows—most representing *invalid* transitions from the current record's state.
- **Fix:** Collapse parameterized commands into a single parent row (`Set status… ›`, `Export… ›`, `Print barcode labels… ›`, `Transfer stock to… ›`). Pressing `Enter`/`Tab` opens step 2 showing only valid options for the active record. Keep **direct-jump aliases** indexed (`set status closed`, `mark sent`, `csv`) so power users skip step 2 in one query.

### 3. Blank Until 2 Characters — **Drop (local) / Keep (remote)**
- A blank box on open hides what the palette can do, breaks `Mod+K → Enter` recall for recent items, blocks 1-char filtering (`e` → Exports, `b` → Barcodes), and prevents shortcut badges from teaching users faster chords over time.
- **Split the threshold:**
  - **0 chars:** Show `Context`, `Recent`, `Create`, and `Go to` immediately.
  - **1 char:** Filter all local commands, navigation, recent items, and parameter aliases synchronously (0 ms). Keep the remote PO API quiet with a muted line: `Keep typing to search purchase orders…`
  - **≥ 2 chars:** Fire the remote PO search API.

### 4. Blocking 750 ms for Row Stability — **Change**
- 750 ms turns every instant local action (`Mod+K → rec → Enter`) into sluggish wait time, breaks type-ahead muscle memory, and turns flaky warehouse Wi-Fi into a total command-bar outage.
- **Solve row stability structurally, not by stalling:**
  1. **Top-anchor the modal** (`top: 14–16vh`, never vertically centered) so any height change below grows *downward* without shifting rows above.
  2. **Decouple streams:** Render local groups synchronously (≤ 16 ms); pin remote PO results strictly in a bottom `Purchase orders` section—never prepend above local commands.
  3. **Reserve fixed space:** Once debounced remote fetch starts (150 ms debounce), hold a fixed 3-row skeleton slot (3 × 44 px). Cap visible remote PO rows at 5 (with a `See all N on Purchase Orders page` link if more exist).
  4. **Lock highlight & guard races:** Incoming remote responses never change `aria-activedescendant`. Cancel superseded calls via `AbortController` + monotonic request ID so stale 750 ms responses cannot overwrite newer results.
  5. **Handle early `Enter` & errors:** If the query looks like a PO lookup (digits or `#` prefix) with zero local matches and the API is still in flight, show an active row `Search purchase orders for "<query>"` that navigates to `/purchase-orders?q=<query>`. On timeout (> 3.5 s) or network failure, swap the skeleton in place for `Couldn't search purchase orders · Retry` while keeping local commands fully usable.

---

## Concrete Shortcut Grammar

Use platform-aware **`Mod`** notation: **`⌘`** on macOS, **`Ctrl`** on Windows/Linux. Never hijack `Ctrl+K` on macOS (it is kill-to-end-of-line in inputs). Never override browser **`Mod+P`** (warehouse users print POs and slips) or **`Mod+F`**.

### Explicit Bans
- **No global `Alt+<Key>` bindings.**
- **No browser-reserved `Ctrl+Shift+<Key>` bindings** (`T, N, W, I, J, C, R, P, B, D, L, H, E, F, S, O, M`).
- **No global/single-key shortcuts for destructive or irreversible commands** (`Close PO`, `Cancel PO`, `Void transfer`, `Delete`).
- **Strict input guards:** Tier 2 and Tier 3 never fire when focus is inside `<input>`, `<textarea>`, `<select>`, `[contenteditable]`, a blocking dialog, or during IME composition (`event.isComposing`).

### 4-Tier Allocation (All 55 Commands Covered)

| Tier | Scope | Bindings | Purpose |
| :--- | :--- | :--- | :--- |
| **1. Global shell** *(5)* | Everywhere (`Shift+?` non-input only) | `Mod+K` Open palette<br>`Mod+S` Save draft / count<br>`Mod+Enter` Submit active form/drawer<br>`Esc` Layered dismiss (sub-view → palette → edit → selection)<br>`Shift+?` Keyboard shortcuts sheet | Universal muscle memory; zero browser conflicts. |
| **2. Two-key sequences** *(13)* | Non-input only · **750 ms** pending TTL · shows corner pill (`G →` / `C →`) | **Go to (`G` + key):**<br>`G D` Dashboard · `G P` Purchase orders · `G T` Stock transfers · `G S` Suppliers · `G C` Cycle counts · `G B` Barcodes · `G E` Exports · `G A` Admin settings<br><br>**Create (`C` + key):**<br>`C P` New PO · `C T` New transfer · `C S` New supplier · `C C` New cycle count · `C B` New barcode batch | First-letter mnemonics spanning all 7 domains without chord gymnastics. |
| **3. Scoped single-key** *(~6–8)* | Active list or record view, non-input only | **List / table:** `J`/`K` (or `↓`/`↑`) move row · `Enter` open · `X` toggle select · `/` focus table filter · `A` open palette scoped to selected row(s)<br>**Record detail (PO / Transfer / Count):** `E` edit · `R` receive items (opens drawer) · `P` print / barcode preview · `M` open `Set status…` sub-view | Fast one-handed floor/desk triage. Never mutates silently—opens drawer/picker/preview. |
| **4. Palette-only** *(~34–36)* | `Mod+K` only | Admin sub-pages, niche exports, bulk ops, archive/merge, barcode templates, all nested parameter variants | Keeps every remaining command searchable with zero hotkey bloat. |

### Sequence State Machine & Warehouse Guardrails
- **State machine:** `Idle` + `G`/`C` → `Pending(prefix, 750 ms)`. Next valid key runs the bound command; any unmatched key, timeout, or `Esc` returns silently to `Idle` (e.g., `G` then `P` opens Purchase Orders and never triggers single-key `P`).
- **HID barcode-scanner wedge guard:** Outside text inputs, detect rapid bursts (e.g., ≥ 6 printable chars with < 35 ms inter-key interval ending in `Enter`). Suppress shortcut matching for that burst, buffer it, and route to Barcode Lookup. Inside a dedicated scan field, let native input + `Enter` handle it. *(Tune thresholds against actual floor scanner hardware and keep a visible "Scan barcode" trigger so workflows never depend purely on timing.)*
- **WCAG 2.1.4 compliance:** Add `Admin / Profile → Keyboard shortcuts` toggle to disable Tiers 2 & 3 while leaving `Mod+K` active.

---

## Concrete Command-Palette Structure

### Geometry & Anatomy
- **Placement & size:** Modal **top-anchored at `15vh`** (never vertically centered), width `620 px`, max-height `500 px`, scrollable body, uniform **44 px row height**.
- **Header:** Optional scope breadcrumb chip (`PO #4821 › Set status`), search input (`Search commands, pages, or PO #…`), right-aligned subtle spinner (only when remote search is in flight > 150 ms) or `Esc` pill.
- **Row anatomy:** `16 px icon` · `Primary label` + muted metadata (scope or PO supplier / status pill / updated date) · trailing `›` on parameterized parents · right-aligned shortcut keycap badge (`G P`, `C T`, `R`).
- **Sticky footer (34 px):** `↑↓ Move   ↵ Run   Tab Drill in   Esc Back/Close` + right-side count or offline indicator (`14 matching commands · Offline PO search unavailable`).

### Root View (0 Characters — Instant)
```text
┌──────────────────────────────────────────────────────────┐
│ 🔍  Search commands, pages, or PO #…               [Esc] │
├──────────────────────────────────────────────────────────┤
│ ON PO #4821 · ACME FASTENERS                             │
│  ▸ Receive items                                     [R] │
│  ▸ Set status… ›                                     [M] │
│  ▸ Print barcode labels… ›                           [P] │
│  ▸ Export PO PDF                                         │
├──────────────────────────────────────────────────────────┤
│ RECENT                                                   │
│  ▸ PO #4817 · Northwind Metals · Partially received      │
│  ▸ Print bin labels (4×2 in)                             │
│  ▸ Export open POs (CSV)                                 │
├──────────────────────────────────────────────────────────┤
│ CREATE                                                   │
│  ▸ New purchase order                              [C P] │
│  ▸ New stock transfer                              [C T] │
│  ▸ New cycle count                                 [C C] │
├──────────────────────────────────────────────────────────┤
│ GO TO                                                    │
│  ▸ Purchase orders                                 [G P] │
│  ▸ Stock transfers                                 [G T] │
│  ▸ Suppliers · Cycle counts · Barcodes · Exports · Admin │
├──────────────────────────────────────────────────────────┤
│ ↑↓ Move  ↵ Run  Tab Drill in  Esc Close  2+ chars: PO #  │
└──────────────────────────────────────────────────────────┘
```
*(When no record or selection is active, omit the `ON ...` group and show `RECENT` → `CREATE` → `GO TO` with row 1 pre-selected.)*

### Typing States (1 Char vs. ≥ 2 Chars)
- **1 character:** Filter `Context`, `Commands & navigation`, `Recent`, and variant aliases locally (0 ms). Pinned bottom `PURCHASE ORDERS` group shows one muted row: `Keep typing to search purchase orders…` (plus cached recent PO hits if any).
- **≥ 2 characters (dual stream):**
  1. `CONTEXTUAL ACTIONS` (local, 0 ms) — valid on current record/selection.
  2. `COMMANDS & NAVIGATION` (local, 0 ms) — collapsed parents **plus** matching deep-link aliases rendered inline as `Set PO #4821 status → Closed` (never silently dropping valid targets).
  3. `PURCHASE ORDERS` (remote, strictly bottom, 150 ms debounce, max 5 rows) — shows **3 fixed-height skeleton rows** while fetching, cross-fades in place on return, appends `See all N on Purchase Orders page` if `total > 5`.

### Parameterized Sub-View (Step 2)
Triggered by `Enter` or `Tab` on any `… ›` row (e.g., `Set status…`, `Export…`, `Transfer stock to…`, `Print barcode labels…`):
```text
┌──────────────────────────────────────────────────────────┐
│ [PO #4821 › Set status]  Filter statuses…          [Esc] │
├──────────────────────────────────────────────────────────┤
│  ▸ Sent                                 Mark sent to Acme│
│  ▸ Partially received                   Log initial drop │
│  ▸ Cancelled (requires confirmation)          Destructive│
│    Closed              Unavailable: receive items first  │
├──────────────────────────────────────────────────────────┤
│ ↑↓ Move   ↵ Apply   ⌫ Back   Esc Close                   │
└──────────────────────────────────────────────────────────┘
```
- **Invalid transitions:** Either omit or show dimmed/unselectable with a concise reason (pick one consistently across objects; dimmed-with-reason cuts "why is Closed missing?" support tickets).
- **Safety:** Destructive/irreversible choices (`Close PO`, `Cancel PO`, `Void transfer`) always trigger a confirmation step showing the exact record ID and impact. Reversible changes execute immediately with an **Undo** toast.
- `Backspace` on an empty sub-view input or `Esc` pops cleanly back to the root query without closing the modal.

### Ranking, Timing & Accessibility Contract
- **Deterministic ranking (within each group):**
  1. Exact prefix match on label or PO number
  2. Word-boundary or alias match (`csv` → `Export → CSV`, `mark sent` → `Set status → Sent`)
  3. Fuzzy match (ranked strictly below exact)
  4. Tie-breakers: *Valid in current context* > *Recent (14-day light weighting)* > *Domain order* > *Alphabetical*
- **Performance targets:**
  - Single client-side declarative command registry (~10–20 KB JSON covering all 55 base commands + aliases + state guards).
  - Local filter ≤ 16 ms; remote debounce `150 ms`; error timeout `3,500 ms`.
- **Empty & error states:**
  - Zero local + zero remote: `No commands or purchase orders matching "<q>"` with actions `Browse all commands` / `Search Purchase Orders page`.
  - Remote API error/timeout: replace PO skeleton in place with `Couldn't search purchase orders · Retry`.
- **Accessibility:** `role="dialog"` + `aria-modal="true"`, WAI-ARIA `combobox` + `listbox` using `aria-activedescendant`, focus trap with restoration to trigger on close, debounced `aria-live="polite"` result summary (e.g., `"4 commands, 3 purchase orders"`), and `prefers-reduced-motion` instant swap instead of fade/shimmer.

---

## Notes to Send Back to Engineering for v1 Scoping
1. **Ask backend to shrink the ~750 ms PO endpoint:** A prefix-indexed autocomplete endpoint returning only `{id, poNumber, supplierName, status, updatedAt}` (limit 5) should land under 150–250 ms; still keep the decoupled UI architecture so slow networks never hurt local commands.
2. **Confirm the canonical status-transition matrix** per object (PO, Transfer, Cycle Count) so the palette and detail views share one guard map instead of diverging.
3. **Validate hardware & OS matrix before launch:** Test keyboard chords and scanner-wedge timing on both macOS and Windows across Chrome, Edge, and Firefox with the actual barcode scanner models used on the floor.
