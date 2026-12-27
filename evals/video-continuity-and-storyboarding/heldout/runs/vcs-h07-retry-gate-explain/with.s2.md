Flat budgeting (`18 clips × 3 calls = ~54 full-resolution generations`) treats an empty establishing shot the same as a hand-to-product close-up and pushes continuity errors down into the most expensive step. Because video models carry no memory from one call to the next, put cheap approval gates in front of full-resolution spend and only move forward when the current gate passes.

### Gated workflow: rough brief to final batch

1. **Gate 1 — Brief & timed beat sheet**
   - Lock the target aspect ratio, audience/purpose, total runtime (90s), any intentional time jumps or stylistic breaks, and any missing product/location specifics as short visible placeholders (never invent dimensions, colors, or labels).
   - Map all 18 clips at one single beat and one simple camera move each. At 90s ÷ 18 clips, a 5s average sits right at the upper edge of the **3–5s default**—trim busy beats to 3–4s and reserve ~6s only for a calm, unbroken action. If a 5s slot packs two actions or a scene change, split it into shorter single-beat cuts before writing prompts.
   - *Pass check:* every clip holds one beat inside 3–5s (or a justified calm ~6s hold), totaling 90s with zero invented facts.

2. **Gate 2 — Locked visual bible**
   - Write compact, **paste-verbatim** anchor blocks (~25–40 words each) for every recurring element: subject/cast (age band, hair, features, stable trait) and wardrobe; product/key prop (material, finish, relative scale, dominant color with hex if known, label placement/wear); fixed location layout (left/right, foreground/rear wall, windows, light direction and color temperature); palette (3–5 named anchors tied to real objects/surfaces); and an anti-drift style lock.
   - Ban shorthand like "same person," "similar shirt," or "matching lighting." Paste the exact canonical blocks into every shot prompt that shows those elements.
   - *Pass check:* zero shorthand references anywhere in your prompt blocks.

3. **Gate 3 — Shot & continuity table + per-cut chaining**
   - Build one compact working table with: `ID | Dur | Framing | Camera move | Refs (cast/room/prop) | Mode | Action (single beat) | Out state -> In state | Audio bridge`.
   - Audit every adjacent cut before generating:
     - **180-degree axis:** keep subjects on consistent screen sides, eyelines matched, and travel moving the same direction. Cross the line only via a neutral head-on shot, a visible camera move across it, or a cutaway.
     - **30-degree rule / shot-size step:** on cuts of the same subject without a time jump, shift angle by ≥30° or jump decisively in shot size so it never reads as an accidental jump cut.
     - **Cut-on-action:** end outgoing motion mid-action and start incoming motion continuing the same direction, speed, and light; plan a ~0.25–0.5s motion overlap or Foley/audio bridge to hide minor AI timing seams.
     - **Constant light & mutable prop state:** keep light direction, hardness, and color temperature fixed unless time/location changes. Track `Out state -> In state` (open/closed, dry/wet, full/empty, held vs. set down, fasteners/sleeves, wear/progress) so nothing teleports or resets without an action or elapsed-time cutaway.
     - **Intentional waivers:** if the brief deliberately calls for jump cuts or beat-synced lighting flips, log the waiver in one line and judge those cuts on rhythm and viewer focus—while still locking identity, product geometry, and palette.
   - Assign **chaining mode per transition**, never globally:
     - **`independent` (default):** location jumps, time skips, establishing shots, reactions, and detail inserts. Guard with shared approved plates and verbatim blocks.
     - **`last-frame`:** brief physical continuations inside the *same* angle, room, and light. Never chain across a hard location or time cut (it morphs), and cap consecutive chains at 2–3 clips before re-anchoring on a clean still to prevent degradation and color creep.
     - **`start/end`:** short 3–5s moves bridging two known compositions. Watch for middle-clip warping and exposure shifts at stitch points; inspect the midpoint frame.
   - *Pass check:* zero unresolved axis flips, jump cuts, unmotivated light shifts, or prop contradictions; every cut declares `independent`, `last-frame`, or `start/end`.

4. **Gate 4 — Stills-first approval & fixed camera plates**
   - Generate and approve static images at the **final target aspect ratio** before animating a single frame: subject/wardrobe refs, product close-ups (verifying label orientation), shot start/end keyframes, and clean empty architectural room plates.
   - For any room appearing in 3+ shots, build plates **hub-and-spoke**: approve one master wide empty plate first, then derive secondary and reverse angles using it as visual reference so wall fixtures, windows, and light direction stay locked.
   - Place all approved stills side by side on **one contact sheet**. Check light direction, color temperature, room geometry, outfits/proportions, product scale, and text-overlay safe zones. Reject and fix mismatched stills here—re-rolling one room plate is far cheaper than re-rolling six video clips.
   - *Pass check:* every plate and keyframe agrees visually on the contact sheet at final aspect ratio.

5. **Gate 5 — Risk-weighted pilot run (draft cost first)**
   - Stop using a flat `3×` retry guess. Tag each shot by drift risk and budget retry headroom where failures actually happen (starting multipliers—adjust once you see your tool's hit rate):

     | Risk tier | Typical shots | Est. calls |
     |---|---|---|
     | **Low** | Locked establishing shot, empty room plate, ambient texture, simple object rotation | 1–2 |
     | **Medium** | Single subject walking/turning, gentle push-in, single-hand pickup, simple cut-on-action | 2–3 |
     | **High** | Intricate hands/fingers, two-person contact/handoff, liquid/pour/cloth physics, fast tracking, exact `start/end` bridges, readable text/logos in motion | 3–5+ |

   - *Illustrative reallocation* (replace with your real counts): if 6 shots are low risk, 8 medium, and 4 high, draft calls come to **34–56 total** (6–12 + 16–24 + 12–20)—similar raw call count to 54, except retries concentrate on the 4 hard shots instead of padding 6 easy ones. Where your tool supports draft/lower-res previews or shorter tests, run drafts first and reserve full resolution for winners only.
   - Run the **2–3 highest-risk shots first** as a pilot before generating the remaining 15.
   - *Pass check:* motion stays grounded, identity and product hold from frame 0 to the end, and the pilot shots cut cleanly at draft cost.

6. **Gate 6 — Full batch & final stitch**
   - Generate the remaining shots from your approved stills, checking each clip immediately against its neighbors (exit/entry motion, light, prop state, exposure creep on any `last-frame` chain). Upscale or re-render **only approved winners** at full resolution, then stitch with ~0.25–0.5s audio/Foley bridges overlapping cuts.
   - If the batch spans multiple days, reopen the master plate sheet and verbatim bible and verify one test frame against the earlier approved frames for light, white balance, geometry, wardrobe, and label orientation before continuing.

---

### If a single shot keeps drifting after two tries (two-strike rule)

If a shot fails or drifts the same way **twice**, stop blind re-rolling. Repeating an identical prompt rarely fixes a structural shot problem—step down this simplification ladder instead:

1. **Shorten the shot:** trim from 5–6s to 3–4s so less drift accumulates (rebalance the freed second elsewhere in the 90s edit).
2. **Split the beat:** break a two-action shot into two single-beat clips joined by a clean cut or cutaway.
3. **Remove competing camera motion:** replace orbiting, fast tracking, or stacked moves with a locked tripod or one gentle directional push.
4. **Anchor tighter:** swap text-only `independent` generation for an approved still plate (`last-frame` or `start/end` only if physically continuous), or reframe wider/closer to hide unstable contact points like fingers or tiny readable logos.
5. **Replace with a cutaway or detail insert:** sell the beat through a reaction, shadow, sound cue, or settled end-state product shot instead of wrestling a broken complex interaction.

Write down which simplification worked so later shots with the same risk factor skip straight to it instead of hitting the same two-strike wall.

---

**Two details that determine your real pilot list:** confirm your target aspect ratio before Gate 4 stills, and flag which of the 18 clips involve hands on the product, liquids/cloth, or readable logos in motion—those become your Gate 5 pilot shots.
