Here is a compositional icon grammar for **Fernbank Ops** that reduces 36 custom illustrations down to **12 maintained primitives** (6 base objects + 6 modifiers) combined through strict grid, silhouette, and masking rules.

---

### 1. Grid, Stroke, and Size Budget (`24×24`)

All icons are authored on a **`24×24px` canvas (`viewBox="0 0 24 24"`)** with a **`2px` outer safe margin** (`20×20px` live area, `x: 2..22, y: 2..22`).

| Property | Base Object | Modifier | Rationale |
| :--- | :--- | :--- | :--- |
| **Live area** | `20×20px` (`2..22`) | `8×8px` to `9×9px` (`14..23`) | Allows `1px` optical bleed into the bottom-right margin so modifiers don't crush the base object. |
| **Optical keylines** | Square `18×18`, Circle `20×20`, Rect `16×20` / `20×16` | Center anchored at `(18.5, 18.5)` (or `(18, 18)` for 1px-aligned crosses) | Keeps visual weight consistent across all 6 objects. |
| **Stroke weight** | `1.5px` | `1.5px` (or solid fill for states) | `2px` strokes clog a `9×9` modifier; `1.5px` stays crisp at 24px and 20px. |
| **Caps / Joins** | `round` / `round` | `round` / `round` | Softens dense IT geometry and prevents sharp miter spikes inside tiny modifiers. |
| **Corner radius** | `2px` outer, `1px` inner | `1px` outer, `0.5px` inner | Consistent geometric voice. |
| **Min gap / detail** | `2px` between parallel strokes | `1.5px` minimum internal gap | Prevents strokes from fusing on 1× displays. |
| **Max element budget** | ≤ 4 geometric primitives | ≤ 2 geometric primitives | Forces iconic silhouettes instead of miniature illustrations. |

---

### 2. Base-Object Silhouette Rules

Every base object must pass the **Bottom-Right Sacrifice Test**: if you erase the bottom-right quadrant (`x: 13..24, y: 13..24`), the remaining ~75% of the icon must still be unmistakably identifiable.

* **Front-load distinguishing features** into the **top-left, top-right, and bottom-left**.
* **Keep the bottom-right structurally quiet** (a plain corner, straight edge, or open negative space)—never place a key detail there.
* **Base objects are always outlined (`stroke: currentColor`, `fill: none`)** so filled state modifiers have immediate figure-ground contrast.

| Object | Keyline | Silhouette Blueprint | Bottom-Right Safe Design |
| :--- | :--- | :--- | :--- |
| **Device** | `20×16` (H-rect) | Monitor/laptop frame with a subtle stand bar centered at bottom. | Screen bezel corner is expendable; stand shifts/terminates cleanly left of `x=13`. |
| **Site** | `18×18` (Square) | Two-tier office/facility silhouette with 2–3 minimal window ticks on the upper-left tower. | Lower-right is a plain wall corner (avoids generic map-pin ambiguity). |
| **User** | `18×18` (Square) | Head circle (`r=3.5`) + single-arc shoulders. | Right shoulder arc is cleanly clipped by the cutout without losing the bust silhouette. |
| **License** | `18×18` (Square) | Key angled **bottom-left (bow) to top-right (teeth)**, *or* a badge with the ribbon/seal at top-left. | Placing the key bow at bottom-left and teeth at top-right leaves the bottom-right completely open. |
| **Ticket** | `20×14` (H-rect) | Horizontal stub with semicircular notches on left/right edges and a vertical dashed/ticked stub line on the left (`x=8`). | Left stub line + top edge carry identity; bottom-right corner is plain. |
| **Report** | `16×20` (V-rect) | Portrait document with a folded top-right dog-ear and 2–3 mini vertical bar-chart lines in the upper-left/center. | Differentiated from Ticket/License by portrait ratio + chart bars; bottom-right is plain. |

---

### 3. Modifier Taxonomy, Placement & Cutout Separation

Separate **Actions** (verbs) from **States** (conditions) visually so users can tell at a glance whether an icon is clickable or diagnostic:

* **Actions = Stroked (`1.5px`, `currentColor`)** — open, lightweight, no container.
  * **Add**: `+` (`6×6` cross centered at `18, 18`).
  * **Remove**: `−` (`6px` horizontal bar centered at `18, 18` — avoid `×` so it never collides with Error/Close).
  * **Edit**: Diagonal pencil (`8×8`, nib pointing down-left).
* **States = Contained / Solid-accented (supports semantic color tokens)** — high salience, distinct silhouette.
  * **Locked**: Compact padlock (`7×8`: solid `7×4.5` body + `1.5px` arched shackle).
  * **Syncing**: Two opposing `1.5px` curved arrows in an `8×8` ring (can be animated independently when live).
  * **Blocked / Error**: Solid `9×9` circle (`r=4.5` at `18.5, 18.5`) with a knocked-out `!` (Error) or `⊘` slash (Blocked).

#### Exact Cutout & Masking Rules
1. **Anchor**: Always **bottom-right**, never top-right or bottom-left. Consistency beats per-icon "cleverness."
2. **Cutout gap**: Maintain a **`1.5px` minimum (`2px` ideal)** clear gap between the ink edge of the base object and the ink edge of the modifier.
3. **Never fake the cutout with a background-colored stroke**: Hardcoding a white/dark halo breaks on hover states, selected table rows, and dark mode. Use an **SVG `<mask>`** applied *only* to the base-object `<g>`:
   * Mask background: `white` (`24×24` rect = fully visible).
   * Cutout shape: the modifier's outer silhouette drawn in `black` with a `black` stroke sized to `modifierStroke + 2 × desiredGap`.
   * *Example*: For a `1.5px`-stroked `+` modifier and a `1.5px` visual gap, draw the mask's `+` with `stroke-width="4.5"` (`1.5 + 2×1.5`). For a solid `r=4.5` Error circle, draw the mask circle at `r=6` (`4.5 + 1.5`).
4. **No orphan nubs**: If the cutout slices a base-object corner and leaves a detached `<2px` dot of stroke behind, expand the mask's bottom-right corner to the canvas edge (`24, 24`) to swallow the stub cleanly.

#### Component Model (12 Primitives → 36 Icons)
Engineers should render these compositionally rather than storing 36 static SVGs:

```tsx
<OpsIcon object="device" modifier="locked" modifierTone="warning" />
```

* Base layer (`<g mask={modifier ? `url(#${maskId})` : undefined}>`) renders one of the 6 base paths.
* Modifier layer renders one of the 6 modifier paths on top, optionally accepting a semantic color (`currentColor`, `--color-danger`, `--color-info`) without tinting the base object.
* Generate unique `maskId`s per instance (e.g., React `useId()`) so multiple icons on the same page don't collide.

---

### 4. When to Drop the Baked-In Modifier Icon

Compound icons are a specialized tool, not the default. Drop the modifier and use **text**, **standalone icons**, or **separate UI badges** in these cases:

| Context | What to Do Instead | Why |
| :--- | :--- | :--- |
| **Buttons & menu items with text labels** (`"Add device"`, `"Remove user"`) | Use the standalone action icon (`+`, `−`, pencil) or the plain base object. | Pairing `device-add` with `"Add device"` double-encodes the action and shrinks the `+` into visual noise. |
| **Dynamic / live states** (`Syncing`, `Locked`, `Blocked/Error`) in tables, detail headers, or cards | Render the plain base object (`device`) + a **separate Status Pill/Badge** (icon + text + semantic color). | Data-driven states need readable labels, tooltips, `aria-live` updates, and color contrast. Separate badges also compose cleanly when an asset has *two* states at once (e.g., `Locked` + `Syncing`). |
| **Icons smaller than `20×20px`** (e.g., `16px` inline or compact table icons) | Always drop the modifier; show either the base object *or* the standalone action/state icon. | At `16px`, an `8×8` modifier scales down to ~`5.3px` and collapses into an illegible blob. |
| **Single-object views** (e.g., inside the "Devices" table or toolbar) | Drop the base object and use standalone action icons (`+`, `−`, pencil). | The page header already establishes that every row is a Device; repeating the Device silhouette 30 times adds clutter. |

#### When to *Keep* the Baked-In Compound Icon
* **Icon-only compact toolbars (`24px`)** where mixed-object actions sit side-by-side (always paired with a tooltip and `aria-label`).
* **Command palettes / quick-create menus** where scanning mixed objects (`Add Device` vs. `Add Ticket` vs. `Add Site`) benefits from a single scannable glyph.
* **Topology graphs, rack diagrams, and dense Kanban cards** where a single `24px` node marker must convey `"Blocked Site"` or `"Locked Device"` without room for an adjacent text pill.
