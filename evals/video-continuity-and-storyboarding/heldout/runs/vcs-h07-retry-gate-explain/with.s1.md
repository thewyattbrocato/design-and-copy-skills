### 6-Gate Workflow (18 Clips / 90s Product Story)

Do not click "generate all" on a 54-call full-resolution batch. Advance to the next gate only when the current pass check clears; fixing framing, lighting, or continuity in text and stills costs a fraction of re-rolling video.

| Gate | What to lock | Pass check before spending further |
|---|---|---|
| **1. Brief & timed beat sheet** | Confirm 90s total runtime, target aspect ratio, audience/purpose, any intentional time jumps or style waivers, and 18 single-beat slots (default **3–5s** each; up to **~6s** only for one calm, unbroken action). Mark missing specs with sparse placeholders (`[product hex]`, `[wall color]`) instead of guessing. | Every beat fits one short clip with one main action and one camera move; total runtime lands at 90s with no invented product or room facts. |
| **2. Locked visual bible** | Write compact, reusable **verbatim anchor blocks** (~25–40 words each) for: recurring subject/cast, wardrobe, hero product/prop (material, finish, relative scale, dominant color/hex, label placement, persistent wear), fixed location layout + light direction/color temp, palette (3–5 named anchors tied to surfaces), and an anti-drift style lock. Mark every block **"paste verbatim in every shot."** | Zero shorthand references (`"same product"`, `"similar shirt"`, `"the usual palette"`). Every recurring element has exact, observable language. |
| **3. Shot & continuity table** | Map all 18 shots using compact columns:<br>`ID \| Dur \| Framing \| Camera move \| Refs \| Mode \| Action (single beat) \| Out state -> In state \| Audio bridge` | Zero unresolved 180-degree axis/eyeline flips, accidental jump cuts (step camera angle **≥30°** or change shot size decisively between same-subject cuts), unmotivated lighting shifts, or mutable prop contradictions (sealed/open, fill level, dry/wet, fasteners, hand ownership, wear/progress). |
| **4. Approved stills & camera plates** | Build fixed room angles **hub-and-spoke**: approve one empty master wide plate first (no people or moving props), then derive secondary angles from that master plate as visual reference rather than text alone. Composite talent/product start and end keyframes onto approved plates at the **final aspect ratio**. | View all stills side by side as **one contact sheet**. Confirm identical wall/fixture geometry, light direction, shadow softness, color temp, proportions, label orientation, and text-overlay safe zones before animating a single frame. |
| **5. Risk-weighted draft pilot** | Test only the **2–3 highest-risk shots** first (hands, product labels/text, liquid/cloth, tight `start/end` bridges) at lower resolution or draft preview—before running easy establishing shots. | Motion stays grounded, identity and product geometry hold from frame 0 to the end, and adjacent cuts stitch cleanly (a **~0.25–0.5s** audio/Foley bridge can help hide minor timing seams). |
| **6. Full batch & final stitch** | Generate the remaining shots from approved stills, checking each clip against its neighboring outgoing/incoming frames (`Out state -> In state`, motion direction, exposure). Only upscale or re-render approved winners at full resolution. | Every transition matches physical state and direction; only locked winners consume full-resolution/final render spend. |

#### Chaining mode per transition (never one global setting)
- **`independent` (default):** Establishing shots, location or time jumps, multi-angle coverage, and detail/reaction cuts. Guard against drift with shared approved plates plus verbatim anchor blocks.
- **`last-frame`:** Short physical continuations inside the **same camera angle, light, and subject path**. Never chain blindly across a hard location or time cut (produces morphing, not an edit). Cap consecutive chains at **2–3 clips** before re-anchoring on a clean still to avoid exposure/color creep.
- **`start/end`:** Bridging two known compositions within one short **3–5s** clip. Change only one major variable and inspect the midpoint frame for warping or middle-clip drift.

*(If you split the 18 clips across multiple days, run a cross-session check before resuming: compare one new test frame directly against the approved master plate sheet for light direction, white balance, fixture scale, wardrobe/hair, and prop label orientation. If an anchor block must change mid-series for a story beat, record a dated version note.)*

---

### Replacing the Flat 54-Call Full-Res Budget

Tag every shot by drift risk before estimating spend, and separate **pilot spend** and **high-risk reserve** from the rest. (Multipliers below are starting guidelines—adjust to your generator's actual hit rate.)

- **Low risk (~1–2 calls):** Locked static establishing shots, ambient texture, empty room plate, simple object rotation.
- **Medium risk (~2–3 calls):** Single subject walking/turning, controlled push-in, single-hand pickup, simple cut-on-action.
- **High risk (~3–5+ calls):** Intricate hand/finger manipulation, two-person contact/handoff, liquid/pouring/cloth physics, fast tracking moves, exact `start/end` bridges, readable text or logos in motion.

**Illustrative 18-shot allocation** *(verify against your real shot list before running)*:
- 6 low-risk shots × 1–2 draft calls = **6–12 draft calls**
- 8 medium-risk shots × 2–3 draft calls = **16–24 draft calls**
- 4 high-risk shots × 3–5 draft calls = **12–20 draft calls**
- **Total:** **34–56 low-cost draft calls** (including the 2–3 shot pilot) + **18 full-res/upscaled finals** for approved winners only—instead of burning full-res credits on unapproved framing and drifting clips. *(If your platform has no draft/upscale tier, Gates 1–4 plus the 2–3 shot pilot still keep you from committing the other 15–16 full-res clips until framing and risk are proven.)*

---

### Two-Strike Escalation Rule (Shot Keeps Drifting After 2 Tries)

If a shot fails or drifts the same way **twice**, stop blind re-rolling. Repeating an identical prompt rarely fixes a structural shot problem. Step down this simplification ladder one rung at a time:

1. **Shorten the shot:** Trim from ~5–6s down to **3–4s** so less drift accumulates (shift the freed 1–2s onto a calmer hold or an extra detail shot to keep the 90s runtime).
2. **Split the beat:** Break a two-action clip into two single-beat clips joined by a clean cut or cutaway (match outgoing pull to incoming catch in direction and speed).
3. **Remove competing camera motion:** Replace an orbiting, tracking, or stacked camera move with a **locked tripod** or one gentle directional push.
4. **Anchor tighter:** Switch from `independent` text-only generation to an approved still plate (`last-frame` or `start/end` if physically continuous in the same angle and light), or reframe wider/closer to keep unstable contact points (intricate fingers, tiny readable logos) out of frame.
5. **Replace with a cutaway or detail insert:** Carry the beat with a reaction, shadow, sound/Foley cue, or settled end-state product shot instead of wrestling a broken complex interaction.

Log which simplification solved the shot in your shot table so later shots in the same batch avoid hitting the same failure.

---

- **Budget math note:** 18 clips × 3 **retries** each is **72 generations** (18 initial + 54 retries); **54 total** covers 1 initial + 2 retries per clip—confirm which figure you actually budgeted for before running Gate 5.
- **Immediate missing facts to lock at Gate 1:** Target aspect ratio, exact product/wardrobe/location specs (with hex codes if available), and which 2–3 shots contain hands, text/logos, liquid/cloth, or `start/end` bridges so you can route those into the pilot first.
