# Preproduction Plan & Locked Visual Reference Sheet

## 1. Brief & Staging Baseline

- **Format:** 20 seconds total across 4 shots (`5s + 5s + 5s + 5s = 20s`), vertical **9:16** aspect ratio.
- **Sequence:** Opening the shop (S1) → Grinding beans (S2) → Pouring a cortado (S3) → Handing the cup across the counter (S4).
- **Hard locks:** Morning window light from **screen left** in every shot; barista in a **slate apron**; recurring props limited to **matte terracotta cup** and **brass grinder**.
- **Assumed default:** Camera remains strictly on the customer/public side of the horizontal counter across all 4 shots so morning window light enters left-to-right and screen motion flows consistently left-to-right.
- **Time ellipses (explicit):** S1→S2 skips from opening to grinding; S2→S3 omits the intermediate brewing/steaming steps (do not expect raw beans to morph directly into a poured cortado).

---

## 2. Locked Visual Reference Sheet (Story Bible)

> **Rule:** Paste the full matching text block **verbatim** into every still and video prompt that shows the element. Never shorten to "same barista," "same cup," or "matching light." Fill each `[bracket]` once and freeze it before Gate 2—no invented brand names, prices, or equipment.

### A. Barista (Subject) — *Paste verbatim in S1, S2, S3 (hand/forearm), S4*
> Barista: `[age band]`, `[build]`, `[hair color, length, and tie-back style]`, `[skin tone and facial features]`, `[one distinctive stable trait, e.g., glasses or none]`; natural hands, calm focused posture, unhurried movement, no visible jewelry unless locked here.

### B. Wardrobe — *Paste verbatim in S1, S2, S3 (apron/sleeve edge), S4*
> Slate apron (`[slate hex]`) with `[neck or cross-back strap]` and waist ties knotted `[at back / in front]`, worn over a solid `[shirt color and neckline]` with sleeves `[down / rolled to mid-forearm]`, plain matte fabric, zero logos or text.

### C. Matte Terracotta Cup — *Paste verbatim in S1 (if visible), S3, S4*
> Matte terracotta cup (`[terracotta hex]`), compact cortado size, `[handleless / small handle — pick one]`, unglazed satin-matte ceramic exterior with subtle natural clay texture, thick rounded rim, unadorned body with zero logos, stamps, or saucer.

### D. Brass Grinder — *Paste verbatim in S1 (if visible), S2*
> Brass coffee grinder (`[brass hex]`), compact countertop footprint, warm brushed-brass housing with consistent natural sheen, `[hopper style and lid material]`, neutral grind chute and single `[switch/button position]`, clean unbranded body with zero text or badges.

### E. Shop Location & Lighting Anchor — *Paste verbatim in S1, S2, S3, S4*
> Small coffee shop interior: window wall with `[entry door]` on screen left, horizontal `[counter material/color]` counter across midground, plain `[rear wall color/finish]` behind it; low morning daylight enters strictly screen left to right, soft shadows, `[color temp]`.

### F. Palette Lock — *Paste verbatim in S1, S2, S3, S4*
> Palette: slate apron (`[slate hex]`), matte terracotta cup (`[terracotta hex]`), warm brushed brass grinder (`[brass hex]`), `[counter/wall neutral]` (`[neutral hex]`) lit by soft morning daylight (`[color temp]`).

### G. Anti-Drift Style Lock — *Paste verbatim in S1, S2, S3, S4*
> Vertical 9:16 naturalistic live-action look, 35–50mm lens feel, true-to-life matte ceramic and brushed brass texture, subtle organic grain, steady exposure and white balance from frame zero, natural soft shadows, zero text overlays, logos, watermarks, or added props.

---

## 3. Fixed Camera Plates & Stills-First Reference Pack

Generate **static images only** until all plates and refs pass side-by-side review at final **9:16** framing. Build hub-and-spoke from **Plate A**—never generate Plates B–D from text alone.

| Asset | Type / Derivation | Purpose & What It Locks |
|---|---|---|
| **Plate A** (Master) | Empty shop wide, straight-on customer side (`0°` ref), **no people or moving props** | Master room geometry: window wall & `[entry door]` on screen left, horizontal counter line, rear wall, light direction, shadow softness, white balance |
| **Plate B** | Derived from **Plate A** as visual reference; medium close-up, `+35°` shifted toward customer right | Locks brass grinder counter spot (screen right-of-center) with window light still raking screen left → right |
| **Plate C** | Derived from **Plate A** (+ **Plate B**); tight high `~45°` downward counter insert | Locks `[counter surface]` texture, cortado pour spot, and screen-left rim light across empty tabletop |
| **Plate D** | Derived from **Plate A**; counter-level medium across-counter (`~35–40°` back from Plate C) | Locks barista zone (screen left), open counter slide lane, and customer hand zone (screen right) |
| **Ref 1** | Barista turnaround (front, 3/4, back) in locked wardrobe | Locks face, hair, hand proportions, slate apron color, strap layout, knot position, sleeve length |
| **Ref 2** | Matte terracotta cup state sheet (3 views: empty, `[espresso base]`, full cortado) | Locks clay finish, rim thickness, size relative to hand, zero logos, fill line, pale microfoam |
| **Ref 3** | Brass grinder sheet (front, 3/4) under screen-left morning light | Locks brass sheen, hopper shape, switch position, unbranded body |
| **Start stills S1–S4** | Final 9:16 frame composites placing Refs 1–3 onto Plates A–D | Exact frame-0 anchor fed to image-to-video (add optional **S4 end still** only if `start/end` contingency triggers) |

**Side-by-side contact sheet check (must pass before video generation):**
- Morning shadows angle **left → right** on every plate and still.
- White balance/color temperature, `[counter material/color]`, and `[rear wall color/finish]` match across Plates A–D.
- Slate apron hue, strap style, knot, and sleeve position match across Ref 1 and S1/S2/S4 start stills (and edge visible in S3).
- Matte terracotta cup finish/size and brass grinder silhouette stay unchanged wherever visible.
- Every image is native **9:16** (no auto-cropped edges left to the video model).

**Cross-session check (if resuming on another day):** Open the approved contact sheet and verbatim blocks first; compare one new test frame against approved Plate A + Ref 1 for shadow angle, color temperature, counter geometry, apron ties, and prop finish before running remaining calls. Record any intentional bible change as a dated version note.

---

## 4. Shot & Continuity Table (4 Shots, 20 Seconds Total)

All cameras remain on the **customer/public side** of the 180-degree counter axis. Morning window light enters **screen left** throughout. All cuts run **`independent`** from approved start stills—no blind `last-frame` chaining across time skips or large angle jumps (prevents morphing and exposure creep).

| ID | Dur | Framing | Camera move | Refs (cast/room/prop) | Mode | Action (single beat) | Out state → In state | Audio bridge |
|---|---|---|---|---|---|---|---|---|
| **S1** | 5s | Wide establishing, customer side, `0°` ref (Plate A) | Slow subtle push-in | Barista, Plate A, Ref 1, Ref 2 (resting), Ref 3 (idle) | `independent` | Opens `[entry door]` inward on screen left; steps half a pace toward the light | Out: door open, morning beam across empty counter, grinder off, cup empty/dry → *(time skip)* → In: barista behind counter | Door latch/hinge Foley; soft grinder hum fades in `~0.4s` before cut |
| **S2** | 5s | Medium close-up, `+35°` customer right (Plate B) | Locked tripod | Barista, Plate B, Ref 1, Ref 3 | `independent` | Presses brass grinder control and holds steady as beans grind inside | Out: grinder running, hand lifting off control, apron clean/dry → *(process ellipsis: brew/steam omitted)* → In: cup holds `[espresso base]` | Grinder whirr tapers `~0.3s` into gentle liquid pour Foley |
| **S3** | 5s | Tight close-up, `~45°` high counter angle (Plate C) | Locked tripod | Barista hand/apron edge, Plate C, Ref 2 | `independent` | Steady pour from `[pouring vessel]` into matte terracotta cup | Out: stream stops cleanly, cortado filled with pale microfoam, cup exterior dry → *(~1s beat)* → In: full cup settled on left of counter | Pour sound stops cleanly; ceramic slide starts `~0.3s` before cut |
| **S4** | 5s | Medium across-counter, counter-level, `~35–40°` shift from S3 (Plate D) | Locked tripod | Barista (left) + customer hand only (right), Plate D, Ref 1, Ref 2 | `independent` | Slides full cup left-to-right across counter; customer hand receives on right | Out: customer hand lifts cup right, barista hand released, apron tied/clean | Ceramic slide finishes; `~0.5s` quiet room tone tail |

**Cut-integrity check:**
- **Axis & screen direction:** S1 movement (left → right), S2 orientation (toward right-hand grinder), S3 pour arm (upper-left → cup), S4 handoff (barista left → customer hand right). Zero axis flips.
- **30-degree / shot-size separation:** S1→S2 (wide → MCU, `+35°`), S2→S3 (MCU → tight CU, `~45°` downward), S3→S4 (tight CU → medium, `~35–40°` back to counter-level). Zero accidental jump cuts.
- **Why not `last-frame` chaining:** S1→S2 and S2→S3 jump across time/process steps; S3→S4 jumps decisively in shot size and angle—feeding S3's overhead tail into S4 causes warping.
- **Customer anti-drift choice (S4):** Frame the recipient as a **hand/forearm only** entering from screen right (`[customer skin tone / plain sleeve]`) so no second recurring face or outfit is invented or exposed to drift.

---

## 5. Physical State Ledger

| State category | S1 (Opening) | S2 (Grinding) | S3 (Pouring) | S4 (Handoff) |
|---|---|---|---|---|
| **Contact & surface** | Dry, clean counter; dry cup | Clean counter; zero loose grounds | Dry cup exterior; zero spills/drips | Clean counter slide path; dry cup exterior |
| **Container & fill** | Grinder idle (`[beans in hopper]`); cup empty | Grinder running; hopper closed | Cup starts with `[espresso base]`, ends full cortado | Cup stays full cortado with intact microfoam |
| **Garment & fasteners** | Slate apron tied, dry, sleeves locked | Slate apron tied, dry, sleeves locked | Sleeve/apron edge matches S1/S2 lock | Slate apron tied, dry, sleeves locked |
| **Ownership & hands** | Barista hand on `[entry door]` | Barista hand operates grinder switch | Barista hand holds `[pouring vessel]` | Barista releases cup left → customer hand takes cup right |
| **Progress & wear** | Door goes closed → open | Grinder goes idle → active | Cup goes `[espresso base]` → full cortado | Cup moves barista side → customer side |

---

## 6. Approval Gates, Retry Budget & Two-Strike Rule

### Sequential Gates (Stop Before Advancing)
1. **Gate 1 — Brief & beat sheet:** Confirm 4×5s vertical plan, explicit S2→S3 ellipsis, and missing-fact values.
2. **Gate 2 — Locked visual bible:** Freeze all 7 verbatim blocks with zero brackets or shorthand left unresolved.
3. **Gate 3 — Shot & state table:** Sign off angles, left-to-right screen direction, lighting lock, and state ledger.
4. **Gate 4 — Approved stills & plates *(budget firewall)*:** Review Plates A–D, Refs 1–3, and S1–S4 start stills on one contact sheet. **Do not spend video credits until every still matches on lighting, outfit, and prop geometry.**
5. **Gate 5 — Risk-weighted pilot run:** Render **S3 and S4 first** at draft/low resolution (highest failure risk) and verify motion, physics, and cut pairing against approved stills.
6. **Gate 6 — Remaining clips & stitch:** Render **S2**, then **S1** at draft cost; verify all 4 cuts side by side in the edit timeline before upscaling or rendering final-resolution winners.

### Risk-Weighted Draft Call Estimate *(starting multipliers only—adjust to your tool's hit rate)*

| Shot | Risk tier | Primary drift risks | Draft calls est. | Render order |
|---|---|---|---|---|
| **S3** Pouring cortado | **High** | Liquid stream physics, spout alignment, foam fill, wrist/fingers | 3–5+ | 1 (Pilot) |
| **S4** Counter handoff | **High** | Two-person hand contact, finger overlap, liquid slosh, sleeve swap | 3–5+ | 2 (Pilot) |
| **S2** Grinding beans | **Medium** | Grinder shape/badge hallucination, button-hand anatomy | 2–3 | 3 (Batch) |
| **S1** Opening the shop | **Medium** | Door hinge distortion, full-body apron strap drift during push-in | 2–3 | 4 (Batch) |

- **Estimated draft budget:** ~10–16 total draft calls (**6–10** reserved for S3+S4 pilots; **4–6** for S1+S2), plus final upscale/rerender of the **4 winning clips only**.
- Because outfit, room, and lighting locks are solved at cheap **still** cost in Gate 4, video retries stay concentrated on motion physics rather than appearance drift.

### Two-Strike Escalation Rule
If any shot drifts or fails the same way **twice**, **stop re-rolling** the same prompt and step down one rung:
- **S1:** Switch slow push-in → **locked tripod**; simplify to barista holding/pushing door edge without walking deep into frame.
- **S2:** Frame tighter on brass grinder housing and single finger contact; remove visible falling loose beans if particles jitter.
- **S3:** Crop closer to spout + terracotta rim (hide arm/torso); shorten active pour to 3–4s; if liquid still breaks, swap to a **settled, gently steaming cortado close-up** over pouring Foley.
- **S4:** Convert hand-to-hand transfer to a **released counter slide** (zero overlapping fingers—barista slides cup left-of-center and pulls back before customer hand enters right-of-center); if motion still warps, switch S4 to a **keyframe bridge (`start/end` stills)** and inspect the midpoint frame before accepting.

---

**Missing facts to fill before Gate 2:** Replace the bracketed placeholders once—barista appearance, shirt color/sleeve length, apron strap/knot side, `[slate / terracotta / brass / neutral hex]` values, `[entry door]`, `[counter]` and `[rear wall]` finishes, `[color temp]`, `[pouring vessel]` (confirm type/material so no unapproved equipment is added), `[espresso base]` confirmation for S3's start frame, and `[customer skin tone / plain sleeve]` for S4.

**Immediate gate:** Do not generate any video clip (even a pilot) until **Gate 4's** single contact sheet of Plates A–D, Refs 1–3, and start stills S1–S4 passes side-by-side lighting, apron, and prop inspection.
