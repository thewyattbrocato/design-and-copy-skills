### Summary of Decisions

| # | Engineering proposal | Decision | What to keep | v1 replacement |
|---|---|---|---|---|
| 1 | Unique `Alt+<Key>` or `Ctrl+Shift+<Key>` for all 55 commands | **Drop** | Every command stays keyboard-reachable | 4-tier grammar: ~4 universal `Mod` chords, `G`/`N` sequences, ~12 contextual single keys, palette-only for the rest. **Zero `Alt` or `Ctrl+Shift` bindings.** |
| 2 | Flat alphabetical list with parameterized variants as top-level rows | **Drop / Change** | Every command and variant remains searchable | Grouped by domain/task, verb-first naming, parameterized actions collapsed into `…` two-step sub-views—with direct compound matching during search only. |
| 3 | Blank dropdown until 2 characters are typed | **Drop / Change** | 2-character minimum for the *remote PO API* | Populated zero-query state (contextual, recent, quick create, sections) and instant filtering on character 1 for local commands. |
| 4 | Block all results until remote PO API returns (~750 ms) | **Drop / Change** | Never shift rows under the user's cursor/highlight | Local results render in <16 ms at the top; remote POs populate a dedicated, bottom-pinned section with reserved loading space and non-hijacking selection. |

*(Throughout: `Mod` = `Cmd` on macOS, `Ctrl` on Windows/Linux; render native glyphs per platform.)*

---

### Part-by-Part Reasoning

#### 1. Shortcuts for all 55 commands (`Alt+<Key>` / `Ctrl+Shift+<Key>`) — **Drop**
- **Memory & alphabet ceiling:** 26 letters cannot cleanly map 55 commands. Mixing `Alt` and `Ctrl+Shift` with arbitrary numbers or punctuation produces an unlearnable map.
- **Browser, OS, and locale collisions:**
  - `Alt+<Key>` hits Windows menu accelerators (`Alt+F`, `Alt+E`, `Alt+D`), steals focus to browser chrome on Windows, inserts macOS `Option` dead-key characters (`ß`, `¢`, `™`), and conflicts with European `AltGr` (`Ctrl+Alt`).
  - `Ctrl+Shift+<Key>` collides with non-negotiable browser/DevTools shortcuts (`T` reopen tab, `N` incognito, `W` close window, `I/J/C` DevTools, `R` hard reload, `B` bookmarks bar, `P` print/command menu).
- **Risk mismatch:** Admin settings, bulk exports, and destructive actions (`Void PO`, `Archive supplier`) should never sit on global hotkeys. Routing ~30–35 low-frequency commands exclusively through `Mod+K` preserves 100% keyboard reachability with zero accidental fires.

#### 2. Flat alphabetical list with top-level parameterized variants — **Drop / Change**
- **Mental model mismatch:** Warehouse and procurement users think in objects and workflows (*receive PO*, *print label*, *transfer stock*), not exact starting verbs. Alphabetical order scatters related actions and breaks whenever a label changes.
- **Row inflation:** Promoting `Set status: Draft`, `Set status: Sent`, `Set status: Partially received`, `Set status: Closed` (plus export formats, label templates, etc.) buries distinct actions under repeated verb prefixes.
- **Invalid noise:** Offering `Set status: Sent` on a Closed PO or from Admin Settings wastes space and invites invalid transitions.
- **Keep:** Keep deep variants *directly reachable when searching*—typing `status closed` or `export csv` surfaces the compound shortcut in search results without bloating the root list.

#### 3. Blank dropdown below 2 characters — **Drop / Change**
- **Zero-query silence kills discovery:** A blank `Ctrl+K` modal looks unresponsive and gives users no clue what Cobalt supports or what applies to their current screen.
- **1-character dead zone:** Inventory users habitually hit a single letter to jump (`P`, `S`, `R`, `B`, `T`, `E`). Filtering 55 local items in memory takes <1 ms, so withholding results on character 1 buys nothing.
- **Keep:** Apply the **≥2-character gate strictly to the remote PO search API** to prevent noisy broad server queries.

#### 4. Hold all results for ~750 ms to avoid row shifting — **Drop / Change**
- **750 ms breaks flow:** That is ~7× past the ~100 ms responsiveness threshold; users typing `exp` to export CSV should never wait on a purchase-order endpoint.
- **Keep the real goal:** Engineering is right that rows must not jump out from under an arrow key or mouse click. Solve that with **layout anchoring and section order**, not a global freeze.

---

### Concrete Shortcut Grammar

All bindings live in **one central command registry** (single source of truth for buttons, tooltips, palette keycaps, and the `?` cheat sheet). A CI test enforces uniqueness per scope and bans `Alt` and `Ctrl+Shift` combinations.

#### Tier 1 — Universal modifiers (always active, even inside forms where noted)

| Key | Action | Notes |
|---|---|---|
| `Mod+K` | Open / toggle command palette | Capture-phase listener + `preventDefault()` so Firefox/Chrome don't jump to the address bar. |
| `Mod+S` | Save active draft / form | Calls `preventDefault()` only when a dirty editable form is mounted. |
| `Mod+Enter` | Submit active form, modal, or note | Active inside inputs and textareas. |
| `Mod+Z` | Undo last reversible action | Native text undo inside inputs; toast-backed app undo outside inputs. |

#### Tier 2 — Two-key sequences (global navigation & creation, non-input focus)

Using `G` (*Go*) and `N` (*New*) eliminates OS/browser/locale collisions, avoids `Ctrl+Shift` memorization, and never overlaps with Tier 3 single-key starters (zero disambiguation delay).

- **Go to (`G` then key):** `G D` Dashboard · `G P` Purchase orders · `G T` Stock transfers · `G S` Suppliers · `G C` Cycle counts · `G B` Barcodes · `G E` Exports · `G A` Admin settings
- **Create (`N` then key):** `N P` New purchase order · `N T` New stock transfer · `N S` New supplier · `N C` New cycle count
- **Sequence UX:** 800 ms timeout; `Esc` or any invalid second key cancels silently. Show a subtle bottom-left chord pill (`G …` with valid next letters) after 150 ms.

#### Tier 3 — Contextual single-key actions (active list/detail record, non-input focus)

| Key | Action | Scope / guard |
|---|---|---|
| `J` / `↓`, `K` / `↑` | Move row focus | List / table views |
| `X` | Toggle row checkbox (bulk selection) | List / table views |
| `Enter` | Open focused record | Never executes destructive actions |
| `/` | Focus in-page search / filter bar | Current view |
| `?` | Open keyboard shortcuts sheet | Grouped by *This screen / Go / New / General* |
| `Esc` | Step back / clear selection / close overlay | Restores focus to prior element |
| `E` | Edit focused record | Editable PO, transfer, supplier, or draft count |
| `S` | Open `Set status…` picker | Focused PO, transfer, or cycle count (replaces separate status hotkeys) |
| `R` | Receive items | Sent / partially received PO or in-transit transfer |
| `P` | Print barcode / label preview | Selected SKU, PO, or transfer |
| `A` | Approve | Only when user has permission and status is *Pending approval* |

#### Tier 4 — Palette-only (remaining ~30–35 commands; no global hotkey)
- All **Admin settings** (users, roles, warehouses, integrations, webhooks, audit log)
- All **Export variants** (`CSV`, `XLSX`, `PDF`, templates, scheduled exports)
- **Destructive / high-impact actions** (`Void PO`, `Archive supplier`, `Cancel transfer`, `Delete draft`, `Post variance adjustment`) — always behind confirmation
- Infrequent **barcode utilities** (bulk reprint, label template setup, ZPL download)
- All **parameterized values** (`Set status: *`, warehouse assignment, format choices)

#### Mandatory safety & warehouse rules
- **Input & IME suppression:** Ignore all Tier 2 and Tier 3 keys when focus is inside `<input>`, `<textarea>`, `<select>`, `[contenteditable]`, an open dialog, or when `event.isComposing === true`.
- **Barcode-scanner (HID keyboard-wedge) protection:** Receiving and cycle-count views keep a dedicated scan-input target. Outside inputs, treat consecutive printable keystrokes arriving `<35 ms` apart as a scanner burst: drop any pending `G`/`N` sequence and suppress single-key triggers so a stray scan never fires `R`, `P`, or `G P`.
- **Accessibility (WCAG 2.1 SC 2.1.4):** Add a User Preference toggle: **“Enable single-key shortcuts”** (turns off Tier 2 & Tier 3 character keys; `Mod+K` and Tier 1 stay active).

---

### Concrete Command-Palette (`Mod+K`) Structure

#### Shell & Geometry
- **Top-anchored modal**, fixed at ~`15vh` from the top edge (never vertically centered), `600–640px` wide, max-height `70vh`. Input bar and footer hints are pinned; only the results list scrolls. Growing downward ensures the input and top commands **never shift**.

```text
┌─────────────────────────────────────────────────────────────┐
│  Q  Type a command or search PO#, SKU, supplier…     [Esc]  │
├─────────────────────────────────────────────────────────────┤
│  THIS PO · PO-1042                                          │
│   ▸ Receive items                                       R   │
│   ▸ Set status…                                         S › │
│   ▸ Print barcode labels…                               P › │
│                                                             │
│  RECENT                                                     │
│   ▸ PO-1039 · Acme Packaging                     Sent       │
│   ▸ Export table → CSV                                      │
│                                                             │
│  CREATE                                                     │
│   ▸ New purchase order                                N P   │
│   ▸ New stock transfer                                N T   │
│   ▸ New supplier                                      N S   │
│   ▸ New cycle count                                   N C   │
│                                                             │
│  PURCHASE ORDERS · STOCK TRANSFERS · …   (scrolls below)    │
├─────────────────────────────────────────────────────────────┤
│  ↑↓ Navigate   ↵ Select   → Options   > Commands   # POs    │
└─────────────────────────────────────────────────────────────┘
```

*(When typing ≥2 chars, a separate `PURCHASE ORDERS` section renders pinned **at the bottom** below `COMMANDS` and `RECENT MATCHES`.)*

#### Zero-Query State (0 chars — rendered immediately)
1. **This view / record** (up to 3–4 eligible commands for the open page or checked rows; omitted on bare views and deduplicated from lower groups).
2. **Recent** (up to 3 items: mix of recently run commands and recently visited records).
3. **Create** (the 4 core creation actions with `N *` keycaps).
4. **Domain groups below the fold** (sticky headers, ~30–35 collapsed top-level commands instead of 55 flat rows): *Purchase Orders*, *Stock Transfers*, *Suppliers*, *Cycle Counts*, *Barcodes & Exports*, *Navigation & Admin*.

#### Parameterized Commands (Two-Step + Fast Path)
- **Root row:** One parent row with trailing ellipsis and chevron (`Set status… ›`, `Export table… ›`, `Print barcode labels… ›`).
- **Drill-down (`Enter`, `→`, or `Tab`):** Shows an inline breadcrumb chip (`PO-1042 › Set status ›`). If invoked without an active record, Step 1 picks the target PO via scoped inline search, Step 2 picks the status.
- **State validity:** Show the current status tagged `Current` and keep invalid transitions disabled with a one-line muted reason (e.g., *“Receive or cancel open lines first”*) so procurement users understand why an option is blocked instead of assuming a bug. `Esc` pops back to root; a second `Esc` closes the palette.
- **Power-user fast path:** During root search, match against child parameter values and surface up to **2–3 direct compound rows** (`Set status → Closed` with subtle breadcrumb metadata) so experienced users don't have to drill down.
- **Destructive confirmation:** Destructive actions enter an inline confirmation step inside the palette (consequence summary + explicit `Enter` confirm / `Esc` cancel) rather than firing on one keystroke.

#### Matching, Ranking, and Optional Prefixes
- **Matching:** Case-insensitive prefix, substring, and token-independent fuzzy matching across **title + domain + curated synonyms** (e.g., `vendor`/`bill` → *Suppliers*, `sticker`/`label`/`zpl` → *Barcodes*, `dock` → *Receive items*, `excel`/`csv` → *Exports*, `inventory check` → *Cycle counts*). Bold matched substrings.
- **Ranking order (local sections):**
  1. Exact title prefix / exact alias match
  2. Context eligibility boost (valid on current screen/selection)
  3. Bounded recency/frequency tie-breaker
  4. Fuzzy matches on title → domain → synonyms
- **Optional prefixes (power users only, never required):**
  - `>` — Commands only (skips remote PO API entirely)
  - `#` — Purchase orders only (expands remote cap from 5 to 10 rows)

#### Async Remote PO Search (Zero-Shift Contract)
- **Trigger & hygiene:** Starts at **≥2 chars** (skipped in `>` mode and inside sub-views), **150–200 ms debounce**, `AbortController` to cancel superseded requests, results strictly keyed to the active query string, **30–60 s in-session cache** so backspacing is instant.
- **Loading slot (bottom-pinned):** Immediately display the `PURCHASE ORDERS` header with a subtle spinner (`Searching…`) and **3 fixed-height skeleton rows** (matching real PO row height, `44px` each) below local results. On refetch with prior results visible, dim previous PO rows (`opacity: 0.55`) instead of flashing back to skeletons.
- **Capping & overflow:** Show top **5** PO rows + `View all matches for “…” in Purchase Orders →` (or `No purchase orders matching “…”` on empty, `Couldn't search purchase orders · Retry` on error/5 s timeout—local commands remain fully usable).
- **Selection stability (no hijacking):**
  - On every keystroke, keep `aria-activedescendant` on row 0 of **local matches** so `exp` + `Enter` executes deterministically in <16 ms.
  - When remote POs resolve at ~750 ms, **never steal highlight** from a local command or after any arrow-key movement.
  - **One narrow exception:** If **0 local commands match** and the user hasn't pressed arrow keys, auto-select the first returned PO on arrival. If the user hits `Enter` on an exact PO ID pattern (`^PO-?\d+$`) before resolution finishes, transition into an optimistic `Opening PO-4821…` lookup rather than dropping the keypress.

#### Row Anatomy & Accessibility
- **Command row (~38px, 1 line):** `[icon]` `[verb-first title]` `[muted domain or target chip, e.g. PO-1042]` `[keycap(s) or ›]`.
- **PO row (~44px, 2 lines):**
  - Line 1: `PO-4821` (tabular/monospace) · `Supplier Name` · right-aligned status pill
  - Line 2: muted metadata (`$14,200 · 6 lines · Due May 12 · Austin DC`)
- **ARIA & focus:** WAI-ARIA `combobox` + `listbox` (`aria-activedescendant`, `role="option"`), modal focus trap, polite debounced `aria-live` announcement for async count (e.g., *“4 purchase orders found”*), and exact focus restoration to the triggering element on close.

---

### v1 Engineering Handoff Checklist

1. **Audit & classify Cobalt's 55 commands** into Tiers 1–4 and collapse parameterized variants under parent `…` rows in one typed registry schema (`id`, `title`, `domain`, `synonyms`, `shortcut`, `scope`, `params`, `isAvailable`, `destructive`).
2. **Add a CI registry test** blocking duplicate bindings in the same scope and rejecting any `Alt` or `Ctrl+Shift` chord.
3. **Implement input/IME guards, `<35 ms` HID burst detection**, and the `Enable single-key shortcuts` preference toggle.
4. **Ship local zero-query + 1-char filtering synchronously**, mount remote PO search in the bottom-pinned slot with debounce, `AbortController`, cache, fixed `44px` skeletons, and the non-hijacking selection rule.
5. **Instrument two metrics** before tuning v2: (a) `% of palette sessions completed via search vs. zero-query`, and (b) `commands with zero hotkey/palette usage after 30 days` (to refine synonyms and Tier 3 assignments).
