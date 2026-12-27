*Assumptions: Primary display size is `24×24` (with `16×16` compact rows in ops tables), outline style using `currentColor` for light/dark themes, and LTR English UI (if localized to RTL later, mirror only directional icons—never apply global `scaleX(-1)`).*

Instead of drawing 36 bespoke icons, build Fernbank Ops around **6 distinct base silhouettes**, **1 fixed modifier grammar**, and **strict rules for when to skip composite SVGs altogether**.

---

## 1. Base-Object Silhouette Rules (The 6 Core Objects)

Every base icon must pass two tests at `24px`:
1. **Solid-silhouette test:** recognizable as a flat filled outline with no interior detail.
2. **Corner-knockout test:** still unmistakable when the bottom-right `9×9` zone is masked out.

Keep each base to **1–3 geometric primitives**, and deliberately vary outer contours so peer objects never collapse into "six vertical boxes with tiny inner lines":

| Object | Optical Keyline | Characteristic Viewpoint & Silhouette | Why It Survives a Bottom-Right Knockout |
| :--- | :--- | :--- | :--- |
| **Device** | Horizontal `20×16` | Monitor/laptop screen with centered base foot | Wide top-left screen mass stays intact; foot sits center-bottom, away from the corner. |
| **Site** | Tall/peaked `16×20` | Location pin (teardrop) or gabled facility roof | Curved/pointed upper silhouette is distinct from all rectangles; bottom-right is open negative space. |
| **User** | Circle + arc `20×20` | Circular head + open shoulder arc | Head and left shoulder carry 100% of the recognition; right shoulder clips cleanly. |
| **License** | Diagonal `20×20` | Side-profile key oriented **bottom-left bow → top-right teeth** | Diagonal silhouette never collides with rectangular objects; bottom-right quadrant stays completely open. |
| **Ticket** | Horizontal `20×16` | Horizontal stub with semicircular notches on left/right edges | Distinct from Device via side notches; left notch and top edge read clearly even if the bottom-right is cut. |
| **Report** | Vertical `16×20` | Vertical sheet with a folded top-right corner and 2 simple bars/lines | The *only* vertical rectangle in the set, so it stands alone without colliding with License or Ticket. |

---

## 2. Stroke, Optical Grid & Size Budget (`24×24` and `16×16`)

### Standard `24×24` Grid (`viewBox="0 0 24 24"`)
- **Live area & padding:** `2px` safe padding on all sides (`20×20` live area, `x: 2..22, y: 2..22`) so strokes never clip.
- **Optical keylines** (equalize perceived mass across shapes):
  - Square: `18×18` (`3..21`)
  - Circle: `20×20` (`2..22`, extending `1px` past the square on each side)
  - Horizontal rectangle: `20×16`
  - Vertical rectangle: `16×20`
  - Diagonals / peaks (key, pin tip): extend to the `20px` live-area boundary.
- **Locked stroke grammar:**
  - **Stroke width:** Lock to **`1.5px`** across the entire set (prefer `1.5px` over `2px` for a modifier-heavy system so `8×8` corner badges stay open and crisp on 1x and 2x screens).
  - **Caps & joins:** `stroke-linecap="round"`, `stroke-linejoin="round"`, consistent corner radii (`2px` outer / `1px` inner).
  - **Minimum gap:** `>= 1.5px` (target `2px`) between adjacent strokes so lines never fuse.
  - **Color:** `stroke="currentColor" fill="none"` with zero hardcoded hex values so hover, disabled, error, and dark-mode themes work via CSS.

### Small-Size Budget (`16×16` and Below)
- **Never CSS-scale `24×24` composite SVGs to `16px`.** A `1.5px` stroke scales to `1px` on half-pixels and an `8×8` modifier turns into a smudge.
- **At `16×16` (`viewBox="0 0 16 16"`):** Draw dedicated simplified **base-only** variants (`1px` padding, `14×14` live area, pixel-aligned `1.5px` stroke, stripped interior details like reducing Report to 1–2 lines). Do **not** bake corner modifiers into `16×16` icons—pair them with button text or a separate UI indicator instead.
- **Below `14px` (e.g., `12px` status chips):** Drop object icons completely; use a geometric dot, check, or short text pill.

---

## 3. Exact Modifier Placement & Cutout Separation

### Corner Slot & Antithesis Rule
- **Fixed badge slot (bottom-right):** Place corner modifiers in an **`8×8` to `9×9` sub-zone** at the bottom-right of the `24×24` grid (`x: 14..22, y: 14..22`, allowing `1px` optical overhang to `23` for round/pointed badges). Consistent placement lets operators parse *object* (top-left/center) and *action/state* (bottom-right) independently.
- **Diagonal slash for Blocked/Disabled:** Separate **Blocked** from **Error**. Use a clean top-left-to-bottom-right diagonal slash (`3,3` to `21,21`) for *Blocked / Off / Disabled* instead of cramming another tiny badge into the corner.
- **Hard complexity ceiling:** **1 base + at most 1 modifier.** Never stack two modifiers (e.g., *Locked + Error* or *Syncing + Locked*).

### Cutout / Halo Separation
- Never draw a modifier directly across underlying base strokes.
- Cut an explicit **`1.5px`–`2px` knockout gap** around the modifier (or parallel to a diagonal slash).
- **How to build it:** Break the base SVG paths cleanly for static exports, or apply a shared SVG `<mask>` in a compositional `<OpsIcon object="device" modifier="lock" />` component. **Never fake a halo with a hardcoded white (`#fff`) stroke or fill**—it breaks immediately in dark mode, selected table rows, and tinted hover states.

### Grammar Mapping for the 6 Modifiers

| Modifier | Form & Placement | Bake into `24×24` SVG? |
| :--- | :--- | :--- |
| **Add** | Crisp `+` (`6×6`–`7×7`) in bottom-right slot | Only for compact icon-heavy toolbars; otherwise use plain `+` + button text. |
| **Remove** | Crisp `−` (`6px`–`7px` bar) in bottom-right slot | Only when paired directly with Add in a compact bar; otherwise use text/menu. |
| **Edit** | Small diagonal pencil (`7×7`–`8×8`) in bottom-right slot | Sparingly; usually clearer as bare pencil or labeled button. |
| **Locked** | Compact padlock (`7×8`) in bottom-right slot | **Yes** — static structural state that pairs cleanly with any of the 6 objects. |
| **Blocked** | Full diagonal slash (`3,3 → 21,21`) with `1.5px`–`2px` parallel knockout | **Yes** (when shown in a compact list) — unambiguous across all 6 bases. |
| **Syncing** | *(Do not bake)* | **No** — render as a separate animated spinner or live status pill. |
| **Error** | *(Avoid baking)* | **No** — render as a separate semantic UI badge/dot (red/amber) with tooltip. |

---

## 4. When to Drop Baked-In Modifiers for Button Text or a UI Badge

You rarely need all 36 static SVGs. Drop the baked-in modifier and simplify in these four cases:

1. **Inside labeled buttons or menu items (`Add`, `Remove`, `Edit`):**
   If a button reads **"Add Device"**, **"Edit License"**, or **"Remove User"**, use either the bare action icon (`+`, pencil, `−`) or the bare base object (`Device`, `License`, `User`) with `aria-hidden="true" focusable="false"`. Double-encoding both in a composite glyph adds clutter without helping recognition.
2. **Live, changing, or semantic-color states (`Syncing`, `Error`):**
   - **Syncing** is transient and animated; spinning an `8×8` corner badge is noisy and hard to read. Render a separate spinner or status pill beside the bare object icon.
   - **Error** usually requires semantic color (red/amber), a count, or a hover explanation. A separate UI status dot/badge lets the base icon stay neutral (`currentColor`) while the badge carries semantic color and an accessible status label—and avoids colliding with a **Locked** icon when both states happen at once.
3. **Infrequent or destructive actions:**
   Don't mint bare toolbar composites for low-frequency commands (e.g., *Remove Site*, *Edit Report*). Move them into a labeled overflow menu (`⋯`).
4. **Domain-specific controls without universal conventions:**
   Bare icons without visible labels are only safe for universal controls (`Search`, `Close`, `Settings`, `More`, `Back/Forward`, `Undo/Redo`) paired with `aria-label` and fast tooltips. IT ops actions on *License*, *Ticket*, and *Site* are domain-specific—keep visible text labels by default. If you want to ship any custom composite icon unlabeled, run a quick **5-person comprehension check** (free-naming at actual `24px`, plus a matching test in the real toolbar) and keep the label unless recognition is near-unanimous.

### Practical Implementation Summary
Instead of maintaining 36 hand-drawn SVGs, ship:
- **6 base icons** at `24×24` + **6 simplified base icons** at `16×16`
- **4–5 reusable modifier masks/overlays** (`add`, `remove`, `edit`, `locked`, `blocked-slash`) at `24×24` only
- **UI-level indicators** for `syncing` (spinner/pill) and `error` (semantic badge/dot), plus visible button labels for all domain actions.
