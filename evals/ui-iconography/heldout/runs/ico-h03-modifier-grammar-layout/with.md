Here is a compositional icon grammar for **Fernbank Ops** designed to prevent 36 ad-hoc drawings while keeping every icon scannable at `24×24` and clean in dense `16×16` tables.

*Assumptions: Primary display size is `24×24` (toolbars, headers, cards) with a simplified `16×16` set for dense asset tables; stroke-based inline SVGs using `currentColor` across light and dark themes.*

---

## 1. Grid, Optical Keylines & Stroke/Size Budget (`24×24`)

Lock one geometry and stroke system across the entire library so base objects and modifiers compose cleanly.

| Spec | `24×24` Standard (Composites Allowed) | `16×16` Compact (Bare Objects Only) |
| :--- | :--- | :--- |
| **`viewBox` & Padding** | `0 0 24 24`, `2px` safe padding → **`20×20` live area** (`2..22`) | `0 0 16 16`, `1px` safe padding → **`14×14` live area** (`1..15`) |
| **Optical Keylines** | Square `18×18` (`3..21`) · Circle `20×20` (`2..22`) · Wide rect `20×16` · Tall rect `16×20` · Pointed/diagonal peaks to `20px` | Scale proportionally; snap strokes to full/half pixels |
| **Stroke Weight** | **`2px`** (or `1.5px` if paired with light UI type—pick one and never mix) | **`1.5px`** dedicated redraw (never CSS-scale `24px` SVGs down) |
| **Caps, Joins & Radii** | `stroke-linecap="round"`, `stroke-linejoin="round"`, outer radius `2px`, inner `1px` | Same cap/join style, outer radius `1.5px` |
| **Color** | `stroke="currentColor" fill="none"` (zero hardcoded hex fills) | Same |
| **Detail Budget** | **1–3 primitives** per base object; min gap between strokes **`>= 2px`** | **1–2 primitives**; strip interior ticks; min gap **`>= 1.5px`** |

> **Hard floor:** Below `14px` (e.g., `12px` status chips), do not shrink object icons—use simple geometric indicators (dot, check, tiny exclamation) or a short text pill.

---

## 2. Base-Object Silhouette Rules (6 Core Objects)

IT ops icons frequently fail because Device, Site, License, Ticket, and Report all collapse into near-identical rectangles with tiny interior lines. Every base object must pass two tests:
1. **Solid-silhouette test at `24px`:** Instant recognition from its characteristic viewpoint with all interior lines removed.
2. **Bottom-right knockout test:** The object's defining contour must live in the **top, left, or center-top** so cropping the bottom-right quadrant (`x: 13..22, y: 13..22`) never erases its identity.

| Object | Characteristic Viewpoint & Outer Contour | Keyline | Why It Survives the Bottom-Right Cutout |
| :--- | :--- | :--- | :--- |
| **Device** | Wide monitor/endpoint frame with a centered lower stand | Horizontal (`20×16`) | Wide top bezel + left edge + center stand remain intact when the lower-right corner is knocked out. |
| **Site** | Map pin (circular head tapering to a bottom point) | Vertical/pointed (`16×20`) | Circular head and inner dot sit in the upper-center, completely clear of the bottom-right slot. |
| **User** | Circular head above an open shoulder arch | Organic (`18×20`) | Head + left shoulder arch remain unmistakable even when the right shoulder clips for a badge. |
| **License** | Side-profile key angled 45° (circular bow top-left, shaft extending down-right) *or* horizontal key with bow on the left | Diagonal (`20×20`) | Open silhouette contrasts sharply with boxes; the bow sits safely in the top-left away from modifiers. |
| **Ticket** | Horizontal stub with semicircular notches on the left/right edges + vertical perforation line on the left third | Horizontal (`20×14`) | The left notch, stub proportion, and left-third perforation distinguish it from Device and Report. |
| **Report** | Vertical sheet with a **top-right dog-ear fold** and 2 short bar/text strokes on the left | Vertical (`16×20`) | Tall proportion + top-right dog-ear stay untouched by the bottom-right badge. |

---

## 3. Modifier Placement, Cutout Separation & Grammar

### Placement & Complexity Rules
- **One fixed badge slot:** Bottom-right quadrant, occupying an **`8×8` to `9×9` sub-zone** (`x: 13..22, y: 13..22`, respecting the `2px` outer safe margin). Users learn to scan *what* (top-left/center) and *action/state* (bottom-right) independently.
- **Hard ceiling:** **1 base object + at most 1 modifier.** Never stack modifiers (e.g., no `device-locked-syncing-error`).

### Cutout Separation (Mandatory Halo)
Never draw a modifier directly over crossing base-object strokes. Separate them with a **`1.5px`–`2px` clear knockout gap**:
- **Preferred:** Explicitly break/trim the underlying base path `1.5px`–`2px` before it meets the modifier.
- **Automated alternative:** Use an SVG `<mask>` (white full canvas + black knockout shape matching the modifier expanded by a `3.5px`–`4px` stroke).
- **Never** fake a halo with a hardcoded `#ffffff` fill—it breaks on dark mode, hover states, and selected table rows.

### The 6 Modifiers

| Action / State | Placement | Glyph Spec (inside `24×24`) | Notes |
| :--- | :--- | :--- | :--- |
| **Add** | Bottom-right (`8×8`) | Crisp `+` (`x: 14..22, y: 14..22`) | Clean cross-shaped knockout on the base path. |
| **Remove** | Bottom-right (`8×8`) | Horizontal `−` bar (`7px`–`8px` wide) | Prefer `−` over `×` so Remove never collides visually with Error/Close. |
| **Edit** | Bottom-right (`8×8`) | Minimal 45° pencil nib (2 primitives max) | Omit tiny eraser rings/collars that blur at `24px`. |
| **Locked** | Bottom-right (`8×9`) | Compact padlock (rounded shackle + solid `currentColor` body) | Solid body avoids a cramped `2px` hollow center that turns muddy. |
| **Blocked / Error** | Split by meaning (see right) | **Blocked (off/disabled):** Full-icon top-left-to-bottom-right diagonal slash (`(3,3)→(21,21)`) with a parallel `2px` knockout gap.<br>**Error (fault):** Bottom-right `9×9` filled circle/triangle with knocked-out `!`. | Do not use one glyph for both policy-blocked and system-error if operators must tell them apart. |
| **Syncing** | **Prefer UI indicator** (if static: bottom-right `8×8` opposing curved arrows) | Keep to two clean arcs with minimal arrowheads; no full circular loops with tiny tips. | Strongly prefer a live spinner/badge over a static SVG (see Section 4). |

---

## 4. When to Drop Baked-In Modifiers (Cut the 36-Icon Matrix)

You do **not** need all 36 static composite SVGs. Baking every combination into static files creates maintenance bloat and hurts readability. Drop the composite SVG and rely on UI composition in these cases:

1. **Inside a labeled button or menu item (`Add Device`, `Edit License`, `Remove Ticket`)**
   - **Use:** Either the bare action icon (`+`, pencil, `−`) **or** the bare base object icon beside the visible text label—not both encoded into a cramped composite.
   - **Accessibility:** Put `aria-hidden="true" focusable="false"` on the decorative `<svg>` so screen readers don't double-announce.

2. **Live, changing, or combinable states (`Syncing`, `Blocked/Error`, `Locked` on asset rows/cards)**
   - **Use:** The bare base icon (`Device`, `Site`, `User`, etc.) paired with a **separate UI status dot, animated spinner, or semantic pill** (`Syncing`, `Error`, `Locked`).
   - **Why:**
     - Real IT assets frequently hold **two states at once** (e.g., *Locked + Error* or *Locked + Syncing*), which violates the 1-modifier ceiling.
     - Dynamic states need independent semantic color (red/amber/blue) and motion (spinner), whereas composite SVGs inherit one `currentColor`.
     - At `16×16` in dense asset tables, baked-in corner badges lose legibility.

3. **Destructive or infrequent actions (`Remove Site`, `Remove User`, `Revoke License`)**
   - **Use:** A **labeled overflow menu (`⋯`)** or labeled action button instead of a bare toolbar composite. Destructive IT ops actions must always carry a visible text label.

4. **When a baked-in `24×24` composite *is* justified**
   - High-frequency, fixed-width compact toolbars (e.g., a global quick-create bar with `Add Device`, `Add Ticket`, `Add User`) where the base object + `+` recurs as a daily pattern.
   - **Labeling & verification rule:** Because IT asset actions are domain-specific (not universal controls like Search, Close, or Settings), keep visible text labels wherever space allows. If a compact toolbar must run icon-only at `24×24`, attach a descriptive `aria-label` on the `<button>`, show an immediate tooltip + shortcut, and run a **5-person comprehension check** (free-naming at `24px` + in-context matching across the toolbar) before removing labels.

---

## Recommended Asset Inventory for Fernbank Ops

Instead of 36 bespoke SVGs, build and govern:
- **6 base object icons** (`24×24` + simplified `16×16` variants)
- **6 standalone action/state icons** (`+`, `−`, pencil, padlock, sync spinner/arrows, alert `!` + slash utility)
- **A curated subset (typically 6–10) of `24×24` composites** (mostly `Object + Add` and `Object + Edit/Lock` for compact toolbars), assembled strictly via the bottom-right `9×9` slot and `1.5px`–`2px` knockout mask.

*(Note: If Fernbank Ops is localized into RTL languages later, do **not** apply global `scaleX(-1)`—mirror only directional flow icons like Back/Forward/Reply, and keep Padlock, Syncing, Error `!`, and base objects unflipped.)*
