# Cut-handoff specification: Shot 2 → Shot 3

**Assumed defaults (not stated in brief):** travel runs **screen left → right**; both cameras stay locked on the **near side** of the board; standard two-handed forward push (rear hand at back handle, lead hand at front knob).

**Transition / chaining mode:** `independent` — do **not** use `last-frame` chaining. Jumping from a chest-level medium angle to a tight bench-height close-up changes height, angle, and lens distance decisively; feeding Shot 2's final frame into Shot 3 invites zoom-morph drift instead of a clean edit. Anchor both clips with matched approved stills and the verbatim blocks below.

## Framing & axis shift

| Parameter | Shot 2 (outgoing, 3s) | Shot 3 (incoming, 3s) | Continuity check |
|---|---|---|---|
| **Shot size / framing** | Medium shot (torso down to bench top; woodworker, apron, rolled sleeves, both hands, brass plane, walnut board) | Tight close-up at bench height (brass plane sole, blade throat, curling shavings, strip of walnut board; cuffs/apron soft at upper-rear edge if visible) | Decisive shot-size step (prevents jump cut) |
| **180° axis side** | Near side of the walnut board centerline | Same near side of the walnut board centerline | Axis held; never crosses to far side |
| **Camera angle & height** | Elevated above bench (~torso/chest height), angled ~15°–20° downward and ~40°–45° diagonally along the board from the near-right toward the woodworker | Dropped to bench-surface level (~0°–5° tilt), pivoted to near side-on (~0°–10° grazing angle beside the board edge) | ~35°–45° horizontal angle shift **plus** vertical drop (clears 30° rule cleanly) |
| **Screen direction** | Forward push moves **left → right** across the walnut board | Plane enters mid-stroke from left, glides **left → right** past lens, exits toward right | Matching travel vector and plane orientation |
| **Camera move** | Locked-off (static) | Locked-off (static) | One beat per clip; plane motion drives the cut |
| **Light direction** | Overcast north skylight from **above-left** | Overcast north skylight from **above-left** | Shadows fall soft and low toward screen right in both shots |

## Cut-on-action handoff (Out state → In state)

Cut **mid-stroke** with roughly 0.25–0.5s of overlapping forward motion available on the tail of Shot 2 and head of Shot 3 so you can trim precisely to the velocity match.

| Element | Outgoing end state — Shot 2 (tail frame) | Incoming start state — Shot 3 (head frame) |
|---|---|---|
| **Action & momentum** | Mid-stroke forward push, roughly halfway to two-thirds along the board; arms extending toward screen right, **no stop or pause** | Plane enters left-of-center **already moving at the same steady forward pace**, gliding flat across center frame toward screen right |
| **Plane orientation & contact** | Brass sole flat and flush against the walnut board; rear handle trailing left, nose/front knob leading right, zero tilt or wobble | Brass sole flat and flush against the walnut board; rear handle trailing left, nose/front knob leading right, zero lift or chatter |
| **Sawdust curls & shavings** | Tight walnut sawdust curls **actively building and rising** at the blade mouth/throat; light curl scatter already trailing left behind the sole | Active walnut shaving curl **already emerging upward from the blade throat** on frame 1, peeling seamlessly into longer fresh curls as the plane glides past; matching curl scatter trailing behind on the left |
| **Board surface wear** | Behind the sole (screen left): smoother, freshly planed walnut track; ahead of the toe (screen right): matte, unplaned walnut grain | Behind the sole (screen left): matching smoother, freshly planed walnut track; ahead of the toe (screen right): matching matte, unplaned walnut grain |
| **Hands & wardrobe state** | Rear hand pushing on back handle (screen left), lead hand steering front knob (screen right); linen sleeves rolled to fixed mid-forearm height; dark canvas apron tied and seated smoothly | Same hand positions if cuffs/hands enter the upper frame; linen sleeves stay rolled to identical forearm height (never unrolled or pushed down); dark canvas apron stays seated flat as soft background tone if visible |
| **Audio / Foley bridge** | Continuous crisp steel-on-walnut planing hiss/scrape sustains through the tail of Shot 2 | Carry the exact planing hiss uninterrupted ~0.25–0.5s across the cut point (J-cut/L-cut) to mask minor frame-level timing variance |

## Shared anchor cues (paste verbatim in both Shot 2 and Shot 3 prompts)

- **Subject, wardrobe & hands:** `Woodworker ([age/build/skin/hair placeholder]) wearing a dark matte canvas workshop apron over a [linen shirt color] linen shirt with both sleeves rolled cleanly to the exact same mid-forearm height; steady hands seated on the plane with no rings or watches added.`
- **Brass hand plane:** `Heavy brass-bodied hand plane ([handle/knob material placeholder], [plane length/style placeholder]), satin-to-polished warm brass cheeks showing light fine workshop patina, flat steel blade mouth oriented forward toward screen right.`
- **Walnut board & shavings:** `Solid dark-brown walnut board lying horizontally left-to-right across the workbench, visible natural grain; smoother freshly planed strip behind the plane sole on screen left, rougher matte unplaned surface ahead on screen right, curling walnut wood shavings and sawdust curls emerging upward from the blade throat.`
- **Lighting & environment:** `Overcast north skylight positioned above-left casting cool, neutral-diffuse daylight across the bench from upper-left to lower-right; soft feathered shadows falling toward screen right, gentle highlight sheen along the brass body and translucent edges of curling walnut shavings; [bench surface material/background wall placeholder], no direct sunbeams or warm artificial flicker.`

**Notes:**
1. **Stills-first gate:** Generate and inspect one static keyframe still for Shot 2 (tail composition) and one for Shot 3 (head composition) side by side before rendering video—verify identical skylight side, grain contrast, brass finish, and sleeve roll height. If hands or shavings drift identically across two video attempts, stop re-rolling and simplify (keep Shot 3 tighter on the brass sole/throat so hands stay mostly out of frame).
2. **Fill missing specifics once before rendering:** Confirm target aspect ratio, `[age/build/skin/hair]`, `[linen shirt color]`, `[handle/knob material]`, `[plane length/style]`, and `[bench surface/background]`—and flip **left ↔ right** across the entire spec (while keeping skylight **above-left**) only if the woodworker pushes right-to-left.
