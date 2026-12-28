Running 54 full-resolution generations upfront treats a static establishing shot like a close-up hand-on-product shot, and pays full price to discover bad framing, swapped props, or broken lighting that static stills would have caught cheaply. Work through the six gates below in order—do not advance until the current gate passes.

### Gated workflow (rough brief → final batch)

**Gate 1 — Brief & timed beat sheet**
- Lock total runtime (90s), `[aspect ratio]`, audience/goal, intentional time jumps or style waivers (e.g., deliberate jump cuts or beat-synced lighting snaps), and sparse placeholders for missing facts (`[wall color]`, `[brand hex]`). Never invent specs or brand details.
- Break the story into **single-beat shots** (default 3–5s each, one main action, one simple camera move). At 18 clips, you average exactly 5s per clip—flag any beat that sneaks in a scene change or a second action.
- **Pass check:** every beat fits cleanly in one 3–5s slot with a single action, and no missing detail is guessed.

**Gate 2 — Locked visual bible**
- Because video models have zero memory between calls, write compact verbatim anchor blocks (~25–40 words each) and mark each **"paste verbatim in every shot"**:
  - **Cast/subject:** age band, build, hair, face, one stable trait (separate wardrobe block if outfits change).
  - **Product/prop:** material, finish, shape, relative scale, dominant color (with hex if supplied), label placement/wear.
  - **Palette lock:** 3–5 named colors tied to real surfaces/objects—never floating hex lists.
  - **Location layout:** fixed left/right/foreground/rear geometry, materials, window position, light direction, and color temperature.
  - **Anti-drift style lock:** consistent lens feel, surface realism (matte vs. glossy, subtle grain, natural shadows).
- Ban shorthand phrases like `"same person"`, `"similar jacket"`, or `"matching room"`.
- **Pass check:** zero shorthand references anywhere in your notes.

**Gate 3 — Shot & continuity table**
- Build one compact table before generating images:
  `ID | Dur | Framing | Camera move | Refs (cast/room/prop) | Mode | Action (single beat) | Out state -> In state | Audio bridge`
- Verify every cut inside a continuous scene (waive only what the brief explicitly breaks, and log the waiver in one line):
  - **180-degree axis & eyelines:** keep subject placement and travel direction consistent across cuts; cross the line only with a neutral head-on shot, an in-shot camera move, or an unoriented cutaway.
  - **30-degree / shot-size step:** move camera angle by ≥30° or jump decisively in framing size so cuts do not read as accidental jump cuts.
  - **Cut-on-action:** outgoing clip ends mid-motion (limb/prop direction and pace noted); incoming clip catches that same motion from a new angle, bridged with ~0.25–0.5s of overlapping movement or Foley.
  - **Mutable states (`Out state -> In state`):** track dry/wet, capped/open, fill level, fasteners/sleeves, which hand holds the product, and intact/assembled progress.
  - **Per-cut chaining mode (never one global setting):**
    - `independent` — default for establishing shots, location/time jumps, and multi-angle cuts (guarded by shared stills + verbatim anchors).
    - `last-frame` — only for short continuations inside the same angle, room, and light; cap chains at 2–3 clips before re-anchoring on a clean still to prevent color/detail creep. Never feed an outdoor tail into an indoor close-up.
    - `start/end` — only to bridge two known compositions in one short clip; plan to check the midpoint frame for warping.
- **Pass check:** zero unresolved axis flips, jump cuts, unmotivated light shifts, or prop-state contradictions.

**Gate 4 — Approved stills & fixed camera plates**
- Generate stills at the **exact final aspect ratio** before animating a single frame.
- For any room/tabletop appearing in 3+ shots, build **hub-and-spoke**: approve one empty master wide plate first (no people or moving props), then derive secondary angles from that approved plate as a visual reference instead of generating every angle from text alone.
- Layer cast/product start stills (and end stills for `start/end` bridges) onto those approved plates.
- **Pass check:** lay every still side by side on one contact sheet. Confirm light direction, white balance/color temperature, wall/fixture geometry, proportions, wardrobe, product labels, and text-overlay safe zones all agree. Reject and fix a bad plate now—it is far cheaper than re-rolling multiple video clips. *(If generating across multiple days, open this contact sheet at the start of each session and compare one test frame directly against it before running more clips.)*

**Gate 5 — Risk-weighted pilot run**
- Do **not** start with easy establishing shots. Run the **2–3 highest-risk shots first** at draft/lower resolution or shorter preview length.
- **Pass check:** identity and product hold from frame 0 to the end, motion stays grounded, and the draft clips cut cleanly against neighbors. Fix anchor or framing flaws here before paying for the rest of the sequence.

**Gate 6 — Full batch & final stitch**
- Generate the remaining shots from approved stills, drafting risky shots first and checking every clip against its adjacent incoming/outgoing frames before upscaling or committing to full resolution.
- Upscale or finalize only the approved winners.

---

### Risk-weighted retry budget (replace the flat 3× full-res guess)

Tag every shot by drift risk first, and budget **pilot + high-risk allowance separately** before clicking generate. The 6 / 8 / 4 split below is an **illustrative example** for 18 clips (swap in your real shot tags and adjust multipliers to your tool's actual hit rate):

| Risk tier | Typical product-story shots | Starting calls (draft) | Illustrative 18-clip split |
|---|---|---|---|
| **Low** | Static establishing, empty plate, ambient texture, simple product spin | ~1–2 | 6 clips → 6–12 calls |
| **Medium** | Single subject walking/turning, gentle push-in, single-hand pickup, simple cut-on-action | ~2–3 | 8 clips → 16–24 calls |
| **High** | Intricate hand/finger use, pouring/liquid/cloth physics, two-person handoff, fast tracking, exact `start/end` bridges, readable text/logos in motion | ~3–5+ | 4 clips → 12–20+ calls |

That puts failed experiments in **~34–56+ draft/lower-cost calls** while reserving full-resolution renders for the **18 approved winners** (plus a small buffer if your generator re-rolls at full resolution rather than upscaling a locked draft).

---

### What to do when a single shot keeps drifting after two tries

Follow the **two-strike escalation rule**: if a shot fails or drifts the **same way twice**, stop blind re-rolling. Identical prompts rarely fix a structural shot problem. Step down this simplification ladder in order:

1. **Shorten the shot:** trim from ~5–6s down to 3–4s so less drift accumulates.
2. **Split the beat:** break a two-action clip into two single-beat clips joined by a clean cut or cutaway.
3. **Remove competing camera motion:** switch from an orbit, pan, or fast tracking move to a locked tripod or one gentle directional push.
4. **Anchor tighter:** replace text-only `independent` generation with an approved still plate (`last-frame` or `start/end` if physically continuous), or frame slightly wider/closer to keep unstable contact points (fingers, tiny readable logos) out of the danger zone.
5. **Replace with a cutaway or detail insert:** sell the beat through a reaction, shadow, sound cue, or settled end-state product shot instead of fighting a broken complex interaction.

Write down which step fixed the drift in one line (e.g., *"locked tripod + trimmed to 3.5s stopped cap warp"*) so later shots in the batch avoid repeating the same mistake.

---

- **Missing inputs to fill at Gate 1:** confirm target `[aspect ratio]`, whether any intentional style breaks/time jumps apply, and each shot's real risk tier before finalizing the budget.
- **Pacing check:** 18 × 5s sits right at the upper limit of single-beat stability—splitting busy 5s beats into ~20–24 tighter 3–4s clips is often cheaper in retries than wrestling 18 longer takes.
