# Shot 2 → Shot 3 Cut-Handoff Specification

**Assumed default:** plane travels **screen left → screen right** across the walnut board (woodworker pushing forward from the left side of the board); camera stays on the near side of the travel axis; aspect ratio matches identically across both clips (`[aspect ratio]`).

## 1. Outgoing End State — Shot 2 (3s, ~3.0s mark)

- **Action phase:** mid-to-late forward push, ending **in motion** (no deceleration, lift, or pause at 3.0s).
- **Position & vector:** brass hand plane has crossed past board center toward the right third, moving briskly left → right along the grain at steady speed.
- **Hands & wardrobe:** both hands planted in continuous pushing contact on the plane; rolled linen sleeves visible down to mid-forearm; dark canvas apron framing the woodworker's torso slightly behind and above the board.
- **Debris & surface state:** a smooth, lighter freshly planed track trails behind the plane sole on the left; fine-to-thin curled walnut shavings are actively bunching right at the blade throat and spilling slightly onto the board edge.
- **Light & optics:** cool diffuse overcast north skylight enters from above-left, tracing a soft highlight along the upper-left brass edge and gentle shadow falloff toward the lower-right across the walnut.

## 2. Incoming Start State — Shot 3 (3s, 0.0s mark)

- **Action phase:** clip opens **already in motion**, catching the same forward stroke from a lower, tighter angle—plan for roughly **0.25–0.5s of motion overlap** with Shot 2's tail so the editor can trim to the cleanest frame-rate match.
- **Position & vector:** brass hand plane enters from left-of-center gliding past center toward screen right at the **same left → right velocity** as Shot 2's exit.
- **Hands & wardrobe:** lower edge of hands and rolled linen cuffs (plus soft out-of-focus dark canvas apron mass behind the plane) carry in consistently at matching forearm roll height; no sudden sleeve shift or hand reset.
- **Debris & surface state:** the board immediately behind the sole already displays the freshly cut lighter track; curled walnut shavings are already rising at the blade throat on frame 1 and continue peeling upward and spilling forward off the blade (never starting from an empty, clean blade or untouched board).
- **Light & optics:** identical cool diffuse skylight from above-left, preserving soft upper-left speculars on the brass body and rightward shadow falloff along the walnut surface and bench plane.

## 3. Framing, Axis & Transition Shift

| Decision | Setting | Continuity guard |
|---|---|---|
| **Shot-size jump** | Medium shot (Shot 2) → tight close-up at bench height (Shot 3) | Decisive size jump prevents an accidental jump cut. |
| **Axis & angle shift** | Drop elevation from chest/standing medium down to **bench height** (≥30° vertical angle change, optional slight forward-oblique tuck) while staying on the **same side of the 180° travel axis** | Locks left → right motion and keeps the skylight from above-left in both frames; no neutral cutaway needed. |
| **Camera move** | Locked or very gentle forward/lateral track aligned left → right in Shot 2; locked bench-height frame letting the plane glide past in Shot 3 (one simple move max per clip) | Avoid stacking whip-pans or rack-focus pulls across a cut-on-action. |
| **Transition / chaining mode** | **`independent`** (do **not** use `last-frame` chaining) | Feeding a medium frame into a tight bench-height angle induces morphing/rubber-zoom instead of a crisp edit. Anchor both shots from matched approved stills + verbatim text locks below. |
| **Audio / Foley bridge** | Continuous plane-iron *shhh/zip* cut sound + quiet room tone | Start cleanly under Shot 2's stroke and carry uninterrupted **0.25–0.5s** past the cut into Shot 3 to mask micro-timing drift. |

## 4. Shared Anchor Cues (Paste Verbatim in Both Shots)

Do not abbreviate to "same plane" or "same apron"—paste each block unchanged into both Shot 2 and Shot 3 prompts:

- **Subject & wardrobe:** `Woodworker ([skin tone]), wearing a dark canvas apron ([apron hex]) over a [sleeve color] linen shirt with sleeves rolled evenly to mid-forearm; both hands stay in steady forward-pushing contact on the brass plane, cuffs remaining rolled.`
- **Hero prop:** `Brass hand plane: warm brass body with consistent [matte/satin] metal finish, [handle/knob style] grips, and angled steel blade emerging slightly past the sole with an open throat clearing curls upward and forward.`
- **Workpiece & curl state:** `Walnut board: straight-grained dark brown walnut lying flat on [bench surface], showing a continuous freshly planed lighter strip directly behind the plane and fine-to-thin curled walnut shavings (no loose powder piles) lifting out of the blade throat.`
- **Lighting & workshop plate:** `Workshop light: cool diffuse overcast north skylight entering from above-left, casting soft highlights on upper-left brass edges and gentle shadow falloff toward lower-right across the walnut board; no direct sun streaks or warm tungsten glare, [workshop background] soft behind bench.`

## 5. Mutable State Check

| State | Shot 2 Out (~3.0s) | Shot 3 In (0.0s) | Break to reject |
|---|---|---|---|
| **Curl form** | Thin walnut curls building at blade throat | Same thin curls already exiting & peeling forward | Shot 2 showing fine dust powder while Shot 3 shows thick ribbons, or starting empty |
| **Board surface** | Fresh lighter planed strip trailing left of sole | Same lighter strip already visible behind sole | Board snapping back to rough/unplaned grain on Shot 3 |
| **Garment / grip** | Sleeves rolled mid-forearm; both hands pushing | Same roll height & pushing contact when in frame | Rolled sleeve slipping down, reversed hand grip, or extra fingers |
| **Light & brass** | Cool diffuse above-left; soft rightward shadows | Same color temp, shadow angle & brass tone | Warm glare, flipped right-to-left lighting, or brass shifting to dark steel |

---

- **Stills-first gate & drift cap:** Approve Shot 2's end-range still and Shot 3's start-frame still side by side (matching light angle, brass tone, walnut grain, and curl shape) before generating video; hands and shaving physics are high-risk, so after two failed attempts showing the same drift, crop Shot 3 slightly tighter around the plane, blade throat, and walnut surface instead of blind re-rolling.
- **Fact-sheet items to lock before rendering:** Fill `[aspect ratio]`, `[skin tone]`, `[apron hex]`, `[sleeve color]`, `[matte/satin]`, `[handle/knob style]`, `[bench surface]`, and `[workshop background]` once—and unify Shot 2's "sawdust curls" wording with Shot 3's "fresh shavings" wording so both prompts ask for the exact same curl texture.
