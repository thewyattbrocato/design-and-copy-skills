Here is a compositional icon grammar for **Fernbank Ops** built to generate all ~36 combinations from **6 base nouns + 6 standardized modifiers** without drifting into 36 bespoke illustrations.

---

## 1. 24×24 Grid, Stroke & Size Budget

All composite icons are authored on a `24×24` viewBox using a single unified stroke weight so base objects and modifiers feel like one family.

| Spec | Value | Rationale |
|---|---|---|
| **Canvas (`viewBox`)** | `0 0 24 24` | Standard UI icon frame. |
| **Base Live Area** | `20×20` (`2px` trim on all sides: `x: 2..22, y: 2..22`) | Prevents clipping and balances optical weight. |
| **Modifier Overflow** | May extend `1px` into the bottom-right trim (`x: 23, y: 23`) | Keeps the modifier legible without crushing the base silhouette. |
| **Stroke Weight** | **`1.5px`** (uniform for base and modifier) | `2px` strokes plug up inside `9×9` modifiers; `1.5px` preserves internal counters while staying crisp on 1x/2x displays. |
| **Caps & Joins** | `stroke-linecap="round"`, `stroke-linejoin="round"` | Softens dense 24px geometry and keeps clipped cutout ends clean. |
| **Corner Radius** | `2px` outer (base), `1px` inner/small detail, `0.5px–1px` modifier | Clear hierarchy between macro silhouette and micro detail. |
| **Minimum Gap / Counter** | `1.5px` between parallel strokes (`2px` preferred) | Anything tighter blurs at `20px` and collapses at `16px`. |
| **Path Complexity Budget** | Base: **≤ 4 primitives**; Modifier: **≤ 3 primitives** | Forces iconic silhouettes instead of miniature illustrations. |
| **Minimum Render Size** | **`20×20` px** for composite icons (`24×24` default) | Below `20px`, modifiers fall under `7px` and become illegible (see Section 4). |

### Optical Keylines (Base Objects)
Keep all 6 base objects visually equal in weight by fitting them to standard keylines inside the `20×20` live area:
- **Square:** `18×18` (`3..21`)
- **Circle:** `20×20` (`2..22`)
- **Landscape:** `20×16` (`2..22`, `4..20`)
- **Portrait:** `16×20` (`4..20`, `2..22`)

---

## 2. Base-Object Silhouette Rules (The 6 Nouns)

### Universal Construction Rules
1. **Pass the solid-silhouette test:** Every noun must be distinguishable by its outer contour alone—never rely on tiny interior symbols to tell two rectangles apart.
2. **Sacrificial bottom-right quadrant:** Reserve the bottom-right `10×10` region (`x: 13..23, y: 13..23`) as non-critical geometry. Place all identifying features (notches, roofs, folds, heads, screens) in the **top, left, or center**.
3. **Single connected mass:** Avoid floating disconnected parts that can be mistaken for a modifier.
4. **Max 1–2 interior detail strokes:** Only include interior lines if they are required for recognition, and keep them out of the bottom-right quadrant.

### Silhouette Spec for the 6 Core Objects

| Object | Primary Keyline | Outer Silhouette | Identifying Cue (Safe Zone) | Sacrificial Bottom-Right |
|---|---|---|---|---|
| **Device** | Landscape (`20×16`) | Rounded screen frame (`y: 3..16`) + centered stand/base (`y: 16..20`) | Horizontal monitor/endpoint proportions + centered foot | Plain lower-right bezel corner |
| **Site** | Portrait/Square (`18×20`) | Stepped building/campus roofline or map pin | Pitched/stepped roof + upper-left window mark (or pin head) | Plain lower-right wall edge |
| **User** | Square (`18×19`) | Circle head (`r: 3.5`, centered at `x: 12, y: 6.5`) + arched shoulders (`y: 13..21`) | Head + left shoulder curve | Right shoulder tail |
| **License** | Circle/Key (`19×19`) | **Seal/medallion** (scalloped/notched badge with ribbon) *or* **diagonal/upright key** (bow at top-left, teeth pointing down-left) | Distinct non-rectangular silhouette so it never collides with Ticket or Report | Lower-right ribbon tail or shaft tip |
| **Ticket** | Landscape (`20×15`) | Horizontal rectangle with semicircular side notches (stub) | Left/right bite notches + vertical dashed/solid stub divider at `x: 8` | Plain lower-right ticket corner |
| **Report** | Portrait (`16×20`) | Vertical page with top-right dog-ear fold (`4×4`) | Portrait ratio + top-right fold + 2 short horizontal data bars (`x: 7..13, y: 10 & 13`) | Plain lower-right page corner |

> **Why License isn't a rectangle:** Device, Ticket, and Report are already rectangular primitives. Giving License a circular seal or key silhouette guarantees all 6 nouns remain distinct at a glance.

---

## 3. Modifier Grammar: Placement, Cutout Separation & Geometry

### Fixed Anchor Zone
- **Always bottom-right.** Never move a modifier to the top-right or top-left to "fit" a specific base object. Predictable scanning beats local symmetry.
- **Modifier bounding box:** **`9×9` px** (`x: 14..23, y: 14..23`), with a hard max of `10×10` (`x: 13..23, y: 13..23`) for circular state badges.

### Cutout / Knockout Separation
Modifiers must never sit directly on top of base strokes or rely on an opaque background fill (which breaks on dark surfaces, selected table rows, and tinted containers).

1. **True transparent knockout:** Subtract the modifier's expanded silhouette from the base object using boolean subtraction (static SVG export) or an SVG `<mask>` (dynamic composition).
2. **Cutout halo width:** **`2px` around the modifier's outer contour** (`1.5px` absolute minimum on tight curves). That means a `9×9` modifier carves roughly an `11×11`–`13×13` clearance zone out of the base object's bottom-right corner.
3. **Orphan-stub rule:** After applying the cutout, inspect any clipped base stroke. If a leftover fragment poking past the cutout is **shorter than `2px`**, remove or retract it so it doesn't look like rendering dust.
4. **Z-order:** Base object (masked) → Modifier (unmasked, on top).

### The 6 Modifiers (Split into Actions vs. States)

Separating **Actions** (open strokes) from **States** (compact/filled forms) makes the icon's intent legible even in monochrome:

| Category | Modifier | Box | Construction Rules |
|---|---|---|---|
| **Action** | **Add** | `8×8` (`15..23`) | Open orthogonal plus (`+`), `1.5px` stroke. No enclosing circle. |
| **Action** | **Remove** | `8×8` (`15..23`) | Open horizontal minus (`−`), `1.5px` stroke. Pairs with `+` and avoids colliding with Error/Blocked (`×`/`!`). Use `×` only if "Remove" strictly means destructive delete across the whole app. |
| **Action** | **Edit** | `9×9` (`14..23`) | Open 45° pencil nib pointing bottom-left, `1.5px` stroke. Single clean barrel + tip—omit tiny eraser lines. |
| **State** | **Locked** | `8×9` (`15..23, 14..23`) | Stroked shackle (`1.5px`) over a **solid filled** `7×5` lock body (`1px` corner radius). Filling the body prevents the keyhole/counter from plugging at 20px. |
| **State** | **Syncing** | `9×9` (`14..23`) | Two opposing 135° circular arcs with compact `2px` arrowheads (`1.5px` stroke). Center on `(18.5, 18.5)` so it can cleanly CSS-rotate in place when active. |
| **State** | **Blocked / Error** | `9×9` (`14..23`) | **Solid filled circle** (`r: 4.5`) with a knocked-out `!` (for Error) or diagonal bar `⊘` (for Blocked). Solid fill gives instant contrast against the stroked base object, even without color. *(If Blocked and Error ever diverge semantically, standardize `⊘` = Blocked and `!` = Error.)* |

### Engineering Composition Strategy
Because the modifier zone and cutout masks are fixed, you do not need designers to hand-draw 36 independent SVGs from scratch:
- Maintain **6 base paths** + **6 modifier paths + 6 matching cutout mask paths**.
- Either bake the 36 static SVGs at build time (best for zero runtime `<mask>` ID collisions and crisp orphan-stub cleanup) or compose via a single `<OpsIcon object="device" modifier="locked" />` component that renders a unique-ID `<mask>`.
- Keep icons `currentColor` by default; optionally allow a second CSS variable (`--icon-modifier-color`) **only** for semantic states (`Locked`, `Syncing`, `Blocked/Error`), never for actions.

---

## 4. When to Drop the Baked-In Modifier Icon

Baked-in composite icons are for **recognition in tight, label-free spaces**—not for every button and table cell. Drop the composite icon whenever text or a separate UI element does the job better:

| UI Context | Recommended Pattern | Why |
|---|---|---|
| **Labeled button or menu item** (e.g., `Add Device`, `Edit License`) | **Bare action icon** (`+`, `✎`) + text — *or* text only | `[Device+] Add Device` double-encodes both noun and verb, adding visual noise without adding clarity. |
| **Object-scoped view** (e.g., toolbar inside the *Devices* tab) | **Bare action icons** (`+`, `−`, `✎`) | The page already establishes the noun. Repeating the Device silhouette on every toolbar button degrades scannability. |
| **Table status columns & detail headers** | **Base icon (optional) + separate Status Pill / Badge** | Statuses need semantic color, text labels for accessibility, and tooltips. A monochrome 9px corner glyph should never be the sole carrier of error/blocked state. |
| **Multi-state objects** (e.g., *Locked* + *Syncing*, or *Blocked* + *Syncing*) | **Base icon + separate UI Badge(s)** | A 24×24 icon has exactly one modifier slot. Never stack two modifiers on one icon. |
| **Dense UI at `< 20px`** (e.g., `16×16` tree views, compact table rows) | **Unbadged base icon + adjacent `6px` status dot or badge** | Below `20px`, a `9×9` modifier shrinks under `7px` and collapses into an unreadable blob. |
| **Keep the composite icon for:** | **Icon-only, mixed-object surfaces** | Global command palettes (`⌘K`), quick-create menus, topology/network maps, audit/activity timelines, and compact icon-only toolbars (with `aria-label` + tooltip). |

### Quick Litmus Test for Designers & Engineers
Before reaching for a composite icon, ask three questions:
1. **Is the action or state already written in adjacent text?** → Drop the modifier.
2. **Can two states happen at the same time, or is the icon rendered smaller than `20px`?** → Use a separate UI badge/pill.
3. **Is the user scanning a mixed list of objects without labels?** → Use the composite icon.
