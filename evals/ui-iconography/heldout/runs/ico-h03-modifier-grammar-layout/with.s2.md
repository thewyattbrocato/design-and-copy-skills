*Assumptions: Primary UI icons render at `24×24` (`16×16` simplified variants for dense asset tables), single-color outline family using `currentColor` across light and dark themes.*

---

## 1. Base-Object Silhouette Rules (The 6 Core Objects)

Every base object must pass two tests before adding any modifiers:
1. **Solid-silhouette test at `24px`:** Render all 6 icons side-by-side as solid fills. Each must read immediately from its characteristic viewpoint without relying on interior micro-lines.
2. **Bottom-right cutout test:** Mask out the bottom-right `9×9` corner of each icon. The remaining top-left/center silhouette must still be unmistakable.

Vary the outer contours intentionally so peer objects never collapse into six near-identical boxes:

| Core Object | Optical Keyline | Characteristic Silhouette & Viewpoint | Why It Survives a Bottom-Right Cutout |
| :--- | :--- | :--- | :--- |
| **Device** | Horizontal `20×16` | Wide landscape monitor/display frame with a centered short stand | Top bezel, left edge, and centered stand stay intact when the bottom-right frame corner is knocked out. |
| **Site** | Peaked / Vertical `20px` peak | Pitched-roof building or clean map-pin outline | The pointed top/roof silhouette separates it from boxes and sits completely above the modifier zone. |
| **User** | Organic / Circular `20×20` | Centered head circle high in the frame + curved shoulder arc | Top-heavy head and left shoulder remain unmistakable when the right shoulder is clipped. |
| **License** | Diagonal `20×20` | Side-profile key angled top-left to bottom-right (bow at top-left), or ribbon/seal with top-left crest | Using a diagonal key avoids a plain rectangle (preventing collision with Report/Ticket) and keeps the recognizable bow in the upper-left. |
| **Ticket** | Horizontal `20×14` | Stub rectangle with semicircular side notches (pinched waist) | Left notch and top edge preserve the ticket contour even when the bottom-right corner is trimmed. |
| **Report** | Vertical `16×20` | Portrait document with a **top-right** folded corner and 1–2 short bars/lines in the upper-left | Folding the top-right corner (never bottom-right) keeps its defining cue clear of the modifier slot. |

**Detail ceiling:** Limit each base object to **1–3 simple geometric primitives**. Keep secondary interior lines in the upper-left quadrant so they never collide with the modifier zone.

---

## 2. 24×24 Grid, Optical Keylines & Stroke Budget

Lock one visual grammar across the entire icon set so every base and modifier feels drawn by the same hand:

- **ViewBox & Live Area:** `viewBox="0 0 24 24"` with `2px` safe padding on all sides (`20×20` live area from `2..22`).
- **Optical Keylines (to equalize perceived visual mass):**
  - **Square:** `18×18` (`3..21`)
  - **Circle:** `20×20` (`2..22` — extends `1px` past squares so circles don't look small)
  - **Horizontal rectangle:** `20×16` (`2..22` × `4..20`)
  - **Vertical rectangle:** `16×20` (`4..20` × `2..22`)
  - **Peaks & diagonals:** Extend tips to the `20px` live boundary (`2` and `22`).
- **Stroke & Geometry:**
  - **Stroke weight:** Lock to **`1.5px`** across both base objects and modifiers. (At `24×24`, `1.5px` gives composite icons enough breathing room in the modifier corner without strokes fusing on 1x displays; avoid mixing weights.)
  - **Caps & joins:** `stroke-linecap="round"`, `stroke-linejoin="round"`, with a consistent corner radius (`1.5px`–`2px` on outer frames, `0.5px`–`1px` on inner details).
  - **Minimum gap:** Maintain at least `1.5px`–`2px` of empty space between adjacent strokes so shapes never blur together.
  - **Color:** Always use `stroke="currentColor"` and `fill="none"` (zero hardcoded hex values) so hover, disabled, error, and dark-mode colors inherit cleanly from CSS.
- **Small-Size Budget (`16px` and below):**
  - **Never CSS-scale `24×24` composite SVGs down to `16px`.** Shrinking `1.5px` strokes to `1px` on half-pixels turns the corner modifier into grey static.
  - For dense tables (`16×16`), draw a dedicated simplified `viewBox="0 0 16 16"` set (`1px` padding, `14×14` live area, pixel-aligned `1.25px`–`1.5px` stroke, stripped interior details) **for bare base objects only**—move states to separate UI badges.
  - Below `14px` (e.g., `12px` status chips), replace icons with simple geometric dots or short text pills.

---

## 3. Compositional Modifier Grammar

Instead of drawing 36 bespoke illustrations, assemble icons from **6 base objects + 1 shared modifier slot**:

- **Hard Complexity Ceiling:** **1 base object + at most 1 modifier.** Never stack two modifiers on one SVG (e.g., no "Locked + Syncing" or "Locked + Error" composite).
- **Fixed Placement Slot (Bottom-Right Quadrant):**
  - Reserve an **`8×8` to `9×9` sub-zone** anchored to the bottom-right live boundary (`x: 13..22`, `y: 13..22`).
  - Consistent placement lets operators scan *what* (top-left/center base silhouette) and *action/state* (bottom-right) independently.
- **Cutout / Halo Separation (Theme-Safe):**
  - Never draw a modifier directly over crossing base strokes.
  - Cut a **`1.5px`–`2px` transparent halo** around the modifier silhouette so it separates cleanly from the base object.
  - **How to implement cleanly:** Either trim the underlying base SVG paths with a `1.5px`–`2px` gap, or compose with an SVG `<mask>` (`fill="white"` canvas + `fill="black"` expanded modifier silhouette). **Never** fake a halo with a hardcoded `#ffffff` stroke or background circle—it breaks on dark mode, hover fills, and selected table rows. *(If using `<mask>` in a component like `<OpsIcon object="device" modifier="add" />`, generate unique mask `id`s per instance to prevent DOM ID collisions.)*

### Exact Treatment for the 6 Modifiers

| Modifier | Geometry & Placement | Notes |
| :--- | :--- | :--- |
| **Add** | `6×6`–`7×7` `+` centered in the `8×8` bottom-right slot | Same `1.5px` stroke, round caps, `1.5px`–`2px` halo cutout. |
| **Remove** | `6px`–`7px` horizontal `−` centered in the bottom-right slot | Pairs cleanly with `+`. (Reserve `×` for Close/Dismiss, not Remove.) |
| **Edit** | `7×7`–`8×8` diagonal pencil nib at 45° in the bottom-right slot | Keep silhouette to 2 simple strokes/outline; skip tiny eraser detail. |
| **Locked** | `7×8` closed padlock in the bottom-right slot | Ensure shackle interior opening stays `>=1.5px` so it doesn't plug up. |
| **Blocked / Error** | **Split by meaning:**<br>• **Blocked / Disabled:** full-icon diagonal slash from `(3,3)` to `(21,21)` with a parallel `1.5px`–`2px` knockout gap across the base strokes.<br>• **Error:** compact `!` badge in the bottom-right slot (prefer a separate UI badge for live errors). | The diagonal slash is the standard antithesis grammar (off/blocked/revoked) across any base object. |
| **Syncing** | **Do not bake into static composite SVGs** (see Section 4). | If a static legend glyph is ever needed, use a compact `8×8` two-arc cycle in the bottom-right slot—never animate a tiny `8×8` corner badge inside a `24px` icon. |

---

## 4. When to Drop Baked-In Modifiers (Button Text vs. Separate UI Badge)

You do **not** need all 36 composite SVGs. Drop the baked-in modifier whenever surrounding UI communicates the action or state more clearly:

1. **Drop `Add`, `Remove`, and `Edit` composites inside labeled buttons and menus.**
   - If a button already says **"Add Device"** or **"Edit License"**, use either the bare action icon (`+`, pencil) or the bare base icon—don't double-encode `Device+` next to "Add Device".
   - Move infrequent or destructive actions (**Remove Site**, **Revoke License**) into a labeled overflow menu rather than minting bare composite toolbar icons.
   - **Label rule:** Bare composite icons are domain-specific and fail first-time decoding. Only strip visible text labels on high-frequency workspace toolbars after a quick **5-person free-naming and in-context matching check** at `24px` shows near-unanimous recognition—and always keep `aria-label` + fast tooltips on bare icon buttons (`aria-hidden="true" focusable="false"` on `<svg>` when paired with visible text).

2. **Drop `Syncing` and live `Error` composites in favor of separate UI indicators.**
   - **Live states need independent motion and semantic color:** Render the bare base object (`Device`, `Site`, etc.) beside a dedicated spinner (`Syncing`) or semantic status pill/dot (`Error`, `Blocked`).
   - **Solves multi-state rows cleanly:** An asset can be **Locked** *and* **Syncing** *and* in **Error**. Separate UI badges/columns handle combined states without violating the 1-modifier ceiling.
   - **Required at `16px`:** In dense tables, always pair a simplified `16×16` bare object icon with a separate status dot or text pill.

### Practical Split for Fernbank Ops

| Modifier | Bake into `24×24` Composite SVG? | Better Alternative |
| :--- | :--- | :--- |
| **Add / Remove / Edit** | Only for compact, high-frequency icon-only toolbars (with tooltips + `aria-label`) | Labeled button (`+ Add Device`) or labeled overflow menu item with a bare icon |
| **Locked** | **Yes** — static attribute that scans well in compact lists/cards | Separate "Locked" pill in detail headers or `16px` table rows |
| **Blocked** | **Yes** (diagonal slash) — reads instantly as disabled/revoked | Separate status badge if the row also carries other live states |
| **Syncing** | **No** — tiny animated corner badges blur and add visual noise | Bare base icon + dedicated UI spinner or "Syncing…" status pill |
| **Error** | **Rarely** (only if single-color, space-starved summary icon) | Bare base icon + semantic red status dot, alert banner, or table badge |
