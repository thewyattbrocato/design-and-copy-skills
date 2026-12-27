Here is a compositional icon grammar for **Fernbank Ops** that turns 36 ad-hoc illustrations into a **6 base + 6 modifier** system with strict geometric rules and clear boundaries on when *not* to compose them.

---

## 1. 24×24 Grid, Stroke & Size Budget

All icons are authored on a `24×24 px` canvas (`viewBox="0 0 24 24"`) and designed to render primarily at **24 px** (minimum composite render size: **20 px**).

| Token / Property | Base Object | Modifier (Action / State) |
| :--- | :--- | :--- |
| **Canvas** | `24×24 px` | Shared `24×24 px` canvas |
| **Live Area** | `20×20 px` (`x: 2..22, y: 2..22`) | `8×8 px` standard (`x: 14..22, y: 14..22`); `9×9 px` max (`x: 13..22, y: 13..22`) for circular/diagonal glyphs |
| **Optical Bleed** | `1 px` max into trim margin (circles/diagonals) | `1 px` max to `23` on bottom/right edge only if visually needed |
| **Stroke Weight** | **`1.5 px`** (uniform) | **`1.5 px`** for line modifiers; solid fills allowed for micro-states (`Locked`, `Blocked/Error`) |
| **Caps & Joins** | `stroke-linecap="round"`, `stroke-linejoin="round"` | Same (`round` / `round`) |
| **Corner Radius** | `2 px` outer, `1 px` inner | `1 px` outer, `0.5 px` inner |
| **Complexity Ceiling** | ≤ 3 primary primitives, ≤ 2 interior details | ≤ 2 primitives total |

> **Why `1.5 px` instead of `2 px`?** On a `24×24` grid with an `8×8` modifier and a cutout gap, `2 px` strokes leave too little interior counter-space inside `Locked`, `Syncing`, and `Blocked/Error`. `1.5 px` preserves crisp negative space while staying legible at `20–24 px`.

---

## 2. Base-Object Silhouette Rules

To prevent the 6 core objects from blurring together in dense IT ops views—and to guarantee every modifier attaches cleanly—every base object must follow three rules:

1. **Unique Macro-Silhouette:** No two objects may share the same outer bounding shape at a glance.
2. **Upper-Left Identity Anchor:** Place the object's primary recognizing detail in the **top-left / upper-center 70%** of the live area.
3. **Bottom-Right Sacrifice Zone:** Removing or masking the region **`x ≥ 12.5, y ≥ 12.5`** must *never* destroy recognition of the object.

| Object | Macro-Silhouette | Identifying Landmark (Protected) | Bottom-Right Sacrifice Zone |
| :--- | :--- | :--- | :--- |
| **Device** | Landscape monitor (`18×12` frame + base) | Top/left screen bezel + centered stand stem | Lower-right screen corner & right foot of stand |
| **Site** | Stepped building / facility silhouette | Roofline + upper-left window grid | Lower-right exterior wall corner |
| **User** | Circle head + shoulder arch | Head (`y: 4..11`) + left shoulder curve | Right shoulder arc cleanly clips at `x ≈ 14` |
| **License** | **Diagonal key** (bow bottom-left, bit top-right) | Round key bow (`x: 3..10, y: 12..19`) + top-right teeth | Naturally empty—modifier sits in open space with minimal/zero clipping |
| **Ticket** | Landscape rectangle with **semicircular side notches** | Left concave notch + vertical perforation line (`x ≈ 8`) | Lower-right corner & lower half of right notch |
| **Report** | Portrait document (`14×18`) with **dog-ear fold** | Top-right folded corner (`y: 2..7`) + upper-left chart/text bars | Lower-right page corner |

*Note on differentiation:* Making **License** a diagonal key (rather than a document or card) and **Ticket** a notched stub ensures **Device**, **License**, **Ticket**, and **Report** never compete as "four slightly different rectangles."

---

## 3. Modifier Grammar, Placement & Cutout Separation

### The 6 Modifiers (Split by Semantics)

Keep **Remove** (`−`) and **Blocked/Error** (`!` or `⊘`) visually distinct so destructive/removal actions are never confused with system errors.

| Modifier | Type | Glyph Construction (`8×8` / `9×9` slot) | Color Behavior |
| :--- | :--- | :--- | :--- |
| **Add** | Action | Plus (`+`), `1.5 px` stroke, `7×7` span | Inherits `currentColor` |
| **Remove** | Action | Minus (`−`), `1.5 px` stroke, `7 px` wide (never `×`) | Inherits `currentColor` |
| **Edit** | Action | 45° pencil nib pointing bottom-left, `1.5 px` stroke | Inherits `currentColor` |
| **Locked** | State | Solid `6×4.5 px` body + `1.5 px` top shackle | Neutral or warning token |
| **Syncing** | State | Two opposing 120° curved arcs with minimal arrowheads, `1.5 px` stroke | Info/accent token |
| **Blocked / Error** | State | Filled `8.5×8.5 px` circle with `1.5 px` knockout `!` (or `⊘` for blocked) | Danger token (`status-danger`) |

### Exact Placement & Cutout Rules

```text
0                        24
+------------------------+ 0
|  2                  22 |
|  +------------------+  | 2
|  |                  |  |
|  |   Base Object    |  |
|  |   (Protected     |  |
|  |    Identity)  +--+--+ 12.5  <-- Cutout halo boundary (1.5 px gap)
|  |               |  +--+ 14    <-- Modifier bounding box (8x8 to 9x9)
|  |               |  |M |
|  +---------------+--+--+ 22
|                        |
+------------------------+ 24
                  12.5 14
```

1. **Single Universal Anchor:** All 6 modifiers occupy the **bottom-right quadrant** (`x: 14..22, y: 14..22`, expanding to `13..22` for `Edit`, `Syncing`, and `Blocked/Error`). Never move a modifier to the top-right to "dodge" a base shape—adjust the base shape instead so users learn one consistent scan point.
2. **Exact Cutout Gap (`1.5 px`):** Every modifier must carve a **`1.5 px` clear halo** out of the base object.
   - Generate the cutout mask by offsetting the modifier's outer silhouette by **`+1.5 px`** (equivalent to a `3 px` stroke around the modifier's outer edge with `round` joins).
3. **True Transparency Only (No White-Stroke Hacks):** Never simulate the cutout with a background-colored stroke (`stroke="#fff"`). It breaks on dark mode, row hover states, selected tables, and tinted buttons.
   - **Design source / build-time SVGs:** Boolean-subtract the expanded cutout shape from the base object's outlined strokes so the gap is true transparency.
   - **Runtime `<OpsIcon object="device" modifier="locked" />`:** Apply an SVG `<mask>` (white full-canvas rect + black expanded modifier silhouette) to the base `<g>`, using unique IDs (`useId()`) to prevent DOM `<mask>` ID collisions.
4. **Anti-Sliver Rule:** If the cutout leaves a detached base-stroke fragment shorter than **`2 px`** (a stray dot or corner stub), trim that segment cleanly back to the nearest junction or omit the sliver.

---

## 4. When to Drop the Baked-In Modifier Icon

Composite icons are a **fallback for space-constrained, icon-only contexts**—not the default for every UI surface. Drop the baked-in modifier in these four cases:

### 1. Labeled Buttons & Menu Items → Use Button Text + Standalone Icon
If the label already names the action and object (e.g., **"Add Device"**, **"Edit License"**, **"Remove User"**), a composite icon is redundant and adds visual noise.
- **Scoped page/panel** (e.g., inside the *Devices* view): Use the **standalone action icon** (`+` + `"Add Device"`, pencil + `"Edit"`).
- **Global cross-object menu** (e.g., a top-nav "+ Create" dropdown listing Device, Site, User, Ticket): Use the **unmodified base object icon** + text (`[Device] New Device`), since the menu header already supplies the "Add" verb.

### 2. Live, Animated, or Multi-State Statuses → Use a Separate UI Badge / Pill
Do not bake `Syncing`, `Locked`, or `Blocked/Error` into the object icon when representing live asset health:
- **Compound states:** An asset can be *Locked* **and** *Blocked/Error*, or *Syncing* **and** *Warning*. A single bottom-right modifier slot cannot represent two states at once.
- **Animation:** Spinning a `Syncing` modifier inside a masked composite icon complicates masking and hurts readability. A separate `14–16 px` spinner or status pill animates cleanly and is easier to pause under `prefers-reduced-motion`.
- **Accessibility & Color:** Separate status badges carry explicit text (`Blocked`, `Syncing`), independent semantic color tokens, and `aria-live` / `role="status"` announcements without forcing the object icon to carry status semantics.

### 3. Dense UI Below `20×20 px` → Use Base Icon + Separate Indicator
At `16×16 px` (table rows, tree nodes, breadcrumbs), an `8×8` modifier scales to `~5.3 px` and the `1.5 px` cutout collapses to `<1 px` of subpixel blur.
- **Hard floor:** Never render composite icons smaller than **`20×20 px`**. Below `20 px`, render the **unmodified base object icon** and pair it with a separate status dot, pill, or text column.

### 4. Data Tables & Asset Lists → Separate Identity, Status, and Actions
Never cram object + state + action into one cell:
- **Name column:** Base object icon (`16 px`) + asset name.
- **Status column:** Semantic status pill (`Syncing`, `Locked`, `Blocked`).
- **Actions column:** Standalone action icon buttons (`Edit`, `Remove`) with tooltips.

---

### Quick Decision Matrix

| UI Surface | Use Composite Icon? | Recommended Pattern |
| :--- | :--- | :--- |
| **Icon-only toolbar / quick-action bar (`≥ 20 px`)** | **Yes** | Composite (`device-add`, `ticket-edit`) + tooltip & `aria-label` |
| **Empty-state / audit-log event marker (`24 px`)** | **Yes** | Composite (`license-locked`, `site-error`) for quick visual scanning |
| **Primary / secondary button with text** | **No** | Standalone action icon (`+`) + `"Add Device"` |
| **Asset table row (`16 px`)** | **No** | Base object icon in Name col + Status pill + standalone Action buttons |
| **Live syncing / multi-state asset card** | **No** | Base object icon + separate animated/colored status badge(s) |
| **Context menu on a specific object** | **No** | Standalone action icons (`Edit`, `Lock`, `Remove`) + text |
