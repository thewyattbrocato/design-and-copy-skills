## Brief, Format & Staging Defaults

- **Confirmed specs:** `20s` total across `4 shots` (`5s × 4`), vertical (`9:16`), morning window light from **screen left** throughout, barista in a **slate apron**, props: **matte terracotta cup** and **brass grinder**.
- **Sequence:** (1) opening the shop, (2) grinding beans, (3) pouring a cortado, (4) handing the cup across the counter.
- **Budget stance:** zero-waste stills-first workflow; prevent outfit/lighting/room drift *before* spending any video credit.
- **Assumed default staging (one line):** all four shots stay inside the shop on one side of the customer–barista 180-degree axis—front window wall along **screen left**, service counter across midground/right, barista working left-to-right facing screen right—with implied brief time skips between opening, grinding, pouring, and handoff.
- **Missing-fact policy:** no brand names, prices, dimensions, hex codes, or extra equipment are invented. Fill the sparse placeholders (`[slate hex]`, `[entry door position]`, `[counter material]`, `[catch vessel]`, `[pouring vessel]`, `[barista look]`) once from your real shop photos before Gate 2 closes.

---

## Locked Visual Reference Sheet (Story Bible)

> **Rule:** Paste every relevant block **verbatim** into every still and video prompt. Do **not** replace any block with shorthand like "same barista", "same apron", "matching light", or "similar cup."

- **Barista (subject lock — paste verbatim in S1, S2, S4; keep hands/wrists consistent in S3):**
  > Barista: `[age band]`, `[build]`, `[hair shape and color]`, `[skin tone and features]`, `[one stable trait, e.g., glasses or hair tie]`; calm natural posture, `[wrist/hand detail: bare hands or fixed watch/ring]`, clean short nails.

- **Slate apron (wardrobe lock — paste verbatim in S1–S4 wherever torso/edge appears):**
  > Slate apron: muted slate-grey `[apron fabric]` bib apron (`[slate hex]`), `[strap style and hardware finish]`, `[pocket placement]`, tied cleanly at the waist over `[under-layer top color and sleeve length]`; matte texture, zero embroidered logos or lettering.

- **Matte terracotta cup (prop lock — paste verbatim in S3–S4):**
  > Matte terracotta cup: cortado-sized matte ceramic cup (`[terracotta hex]`), `[handle/silhouette and rim detail]`, `[texture or slight wear note]`, dry matte exterior, `[saucer: confirm none]`; zero brand marks, printed logos, or stickers.

- **Brass grinder (prop lock — paste verbatim in S2; in background plate only if visible):**
  > Brass grinder: countertop coffee grinder with `[brushed/polished]` brass body (`[brass hex]`), `[hopper shape with beans visible inside]`, `[switch/dial orientation facing camera]`; zero brand badge, nameplate, or price tag.

- **Implied service items (confirm from real shop gear, do not invent brands/models):**
  - S1: `[entry door material/lock type]`
  - S2: `[grounds catch vessel or portafilter]`
  - S3: `[cortado pouring vessel]`, `[espresso base already in cup]`
  - S4: `[customer forearm/sleeve color]` only (no customer face — prevents extra-character drift)

- **Location & lighting anchor (paste verbatim in S1–S4):**
  > Small coffee shop interior: front glass window wall running full length along screen left, `[entry door position near screen-left front]`, `[counter material]` service counter spanning midground/right, `[rear wall finish and fixed shelving]`; soft morning daylight enters strictly from screen left, casting gentle shadows screen right.

- **Palette lock (paste verbatim in S1–S4):**
  > Palette: muted slate (`[slate hex]`) apron, matte terracotta (`[terracotta hex]`) cup, warm brass (`[brass hex]`) grinder, `[counter color]` (`[counter hex]`) counter top, `[wall color]` (`[wall hex]`) walls; no extra accent hues or colored signage.

- **Anti-drift style lock (paste verbatim in S1–S4):**
  > Vertical 9:16 frame, natural realistic photography, `[lens/depth-of-field look]`, constant soft morning daylight exposure and white balance, true matte ceramic and brushed metal surfaces, subtle natural grain, zero text overlays, logos, menu boards, prices, or watermarks.

---

## Fixed Camera Plates & Stills-First Plan (Hub-and-Spoke)

Build and lock stills at final `9:16` aspect ratio in this order before calling any video model:

1. **Master Plate A — Empty shop establishing plate (generate and approve FIRST):** no people, no moving props. Locks window-wall height and position on **screen left**, `[entry door]` swing placement (check that opening it does not block or flare the screen-left key light), counter height, rear-wall fixtures, shadow angle, and white balance.
2. **Derived Plates B, C, D (generate using Master Plate A as visual reference — never text-only):**
   - **Plate B (S2 grinder angle):** medium close turned ≥30° onto the brass grinder position on the counter; morning key light still hits the left face of the grinder.
   - **Plate C (S3 pour angle):** tight ~45° downward close-up of the `[counter material]` pour spot; morning highlight falls on the left rim of the cup, shadow extends screen right.
   - **Plate D (S4 handoff angle):** medium shot across the counter looking back at the barista's side of the 180-degree axis (barista screen left, open customer space screen right, window wall still screen left).
3. **Reference turnaround stills (lock once, reuse across sessions):**
   - Barista neutral front + three-quarter pose wearing the slate apron.
   - Close-up of matte terracotta cup (empty & filled cortado view) in screen-left morning light.
   - Close-up of brass grinder showing exact dial/switch/hopper geometry.
4. **Shot start keyframes (S1–S4):** composite approved barista/prop refs onto Plates A–D so every clip starts from an approved `9:16` image—never text-to-video alone.
5. **Cross-session & contact-sheet check:** lay all four start keyframes side by side before animating. Confirm identical (a) screen-left light direction & shadow softness, (b) morning white balance, (c) counter/wall/fixture geometry, (d) slate apron straps, fabric, and under-layer sleeve, (e) brass finish & cup matte texture. If a session spans multiple days, compare one fresh test still side by side against Master Plate A before continuing.

---

## 4-Shot Continuity & Chaining Table (20s Total)

**Axis & screen-direction rule:** Window wall and daylight stay **screen left** in all four shots. Barista moves/works **left-to-right** facing screen right; customer hand enters **screen right**. Every cut changes shot size decisively and/or shifts angle ≥30° on the same side of the barista–customer line.

| ID | Dur | Framing | Camera move | Refs (cast/room/prop) | Mode | Action (single beat) | Out state -> In state | Audio bridge |
|---|---|---|---|---|---|---|---|---|
| **S1** | 5s | Medium-wide (establishing along window wall) | Locked tripod *(optional gentle push-in only if pilot holds)* | Barista, Slate apron, Plate A, `[entry door]` | `independent` | Barista unlocks and pushes `[entry door]` open | **Out:** `[entry door]` open, barista in slate apron with hands off latch, morning light steady from screen left -> **In (S2):** elapsed morning-setup cut; barista standing at counter behind grinder | Lock click & hinge creak; soft street hush tails 0.3s into S2 |
| **S2** | 5s | Medium close (≥30° turn onto bar side) | Locked tripod | Barista, Slate apron, Plate B, Brass grinder, `[catch vessel]` | `independent` | Barista switches on brass grinder and grinds beans into `[catch vessel]` | **Out:** grinder completing cycle, fresh grounds in `[catch vessel]`, hopper still holds beans, apron clean -> **In (S3):** elapsed prep cut; `[espresso base]` ready in cup on counter | Grinder hum fades smoothly across cut (0.3s overlap) into quiet pour ambience |
| **S3** | 5s | Tight close-up (~45° elevated angle) | Locked tripod | Slate apron *(edge)*, Plate C, Matte terracotta cup, `[pouring vessel]` | `independent` | Barista pours cortado from `[pouring vessel]` into matte terracotta cup | **Out:** cup full with cortado foam surface intact, `[pouring vessel]` lifted clear, dry matte cup resting stationary -> **In (S4):** same full cup still resting upright on same counter spot | Pour ends softly; quiet room tone & ceramic stillness bridge 0.3s into S4 |
| **S4** | 5s | Medium (across counter, lower/level ≥30° shift from S3) | Locked tripod | Barista, Slate apron, Plate D, Matte terracotta cup, `[customer hand]` | `independent` | Barista slides/hands full cup left-to-right across counter to `[customer hand]` | **Out:** `[customer hand]` on screen right receives full cup; barista releases cleanly; slate apron, cup finish, and screen-left light match S1–S3 | Soft ceramic slide on counter; warm room ambience tails cleanly to end |

- **Total duration:** `5s + 5s + 5s + 5s = 20s` across `4 shots`.
- **Why `independent` on every cut:** every transition steps across either an elapsed prep beat (`S1->S2`, `S2->S3`) or a decisive framing/angle jump (`S3->S4`). Avoid `last-frame` chaining here—feeding a previous frame into a new angle causes morphing and exposure creep; use shared approved plates + verbatim blocks instead.

---

## Approval Gates & Budget Protection

Advance only when the current gate passes. **No video credits are spent until Gate 4 passes.**

1. **Gate 1 — Brief & beat sheet:** `4 × 5s = 20s`, `9:16`, zero invented brands/prices/equipment, placeholders confirmed.
2. **Gate 2 — Locked visual bible:** all placeholders filled from real shop references; zero shorthand phrases left.
3. **Gate 3 — Shot & continuity table:** axis, screen-left light, ≥30°/shot-size shifts, `independent` modes, and `Out -> In` states verified.
4. **Gate 4 — Stills-first contact sheet (hard spend gate):** Plates A–D + prop/cast refs + S1–S4 start keyframes reviewed side by side at `9:16`. Regenerate any cheap still whose apron, brass finish, terracotta tone, fixture position, or shadow direction disagrees.
5. **Gate 5 — Risk-weighted pilot (draft/low-res only):** generate the **two highest-risk shots (S3 & S4)** first at draft cost before touching S1 or S2. Confirm fluid, fingers, cup matte texture, and apron match from frame 0 to end.
6. **Gate 6 — Remaining batch & final stitch:** generate S1 & S2 at draft cost, verify adjacent cut frames (S1->S2->S3->S4), then upscale/render finals **only for winning drafts**.

### Risk-Weighted Retry Planning *(starting multipliers — adjust to your tool's hit rate)*

Drift re-rolls are eliminated by Gate 4; only motion/physics risk remains:

| Shot | Risk tier | Why | Starting draft-call range |
|---|---|---|---|
| **S1** | Medium | Single hand on door latch, possible glass reflection/exposure shift | ~2–3 draft calls |
| **S2** | Medium | Hand on switch + grinder vibration / falling grounds visibility | ~2–3 draft calls |
| **S3** | **High** | Liquid pour stream, foam surface buildup, pitcher/wrist angle | ~3–5+ draft calls |
| **S4** | **High** | Two-person hand proximity, finger grip around cup, liquid stability | ~3–5+ draft calls |

*Budget sequence:* run S3 & S4 pilot (~6–10 draft calls) first so any structural problem is caught before spending on S1 & S2 (~4–6 draft calls) or any full-resolution finals (4 renders).

### Two-Strike Escalation Rule (Never Blind Re-Roll)

If any shot drifts or breaks the same way **twice**, stop re-rolling the same prompt and step down the ladder:

1. **Shorten the clip** (e.g., trim a 5s pour or handoff to 3–4s and hold clean settled end frames in the edit).
2. **Split the beat** (e.g., separate barista picking up cup from setting cup down).
3. **Remove camera movement** (ensure locked tripod — already set on S2–S4; drop optional push-in on S1).
4. **Anchor tighter** (lock a `start/end` keyframe bridge only inside one fixed-camera shot, or tighten framing to hide risky contacts:
   - *S2 fallback:* show hand pressing grinder switch and vibrating brass body/hopper beans without fine falling powder.
   - *S3 fallback:* frame tighter on pouring spout + terracotta rim only, removing wrist/torso drift.
   - *S4 fallback:* use a **set-down-and-slide** handoff — barista slides cup forward on counter and pulls hand back *before* `[customer hand]` picks it up, eliminating simultaneous two-hand finger overlap.)
5. **Replace with a detail insert** (e.g., finished steaming cortado resting on the counter in screen-left light instead of a broken mid-pour).

---

## Next Steps

1. **Missing facts to fill before Gate 2 closes:** sample your real `[hex]` codes from shop photos and fill `[barista look]`, `[apron fabric/straps/under-layer]`, `[cup silhouette/saucer]`, `[brass finish/hopper]`, `[entry door/counter/wall]`, and `[catch vessel / pouring vessel]` so no video prompt falls back to guesses.
2. **Immediate gate before any video spend:** approve the **Gate 4 `9:16` stills contact sheet** (Master Plate A first, then derived Plates B–D and S1–S4 start keyframes side by side) — if an apron, cup, or shadow drifts on a still, fix the still before generating S3 or S4 drafts.
