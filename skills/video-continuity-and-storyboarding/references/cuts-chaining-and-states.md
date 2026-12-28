# Cuts, chaining and state tracking

Use this reference when designing or diagnosing transitions, camera placement, frame-chaining choices and physical prop states across shots.

## Core continuity rules (and when to waive them)

Apply these defaults inside any continuous scene where the viewer expects seamless time and space:

- **180-degree axis (screen direction and eyelines).** Draw an imaginary line between two interacting subjects or along a subject's path of travel. Keep every camera setup on one side of that line so:
  - Subject A stays consistently on screen left looking right; Subject B stays on screen right looking left.
  - A moving subject entering from left and exiting right continues moving left-to-right in the next shot.
  - *How to cross the line cleanly:* insert a neutral head-on shot, show the camera physically moving across the line inside one shot, or cut away to an unoriented detail/object between setups.
- **30-degree rule and shot-size step.** When cutting between two shots of the same subject without a time jump, change camera angle by roughly 30 degrees or more *or* jump decisively in shot size (for example, medium to tight close-up). Smaller shifts on the same framing read as accidental jump cuts.
- **Cut-on-action (outgoing pull -> incoming catch).** When a physical action bridges two shots:
  - Outgoing clip ends *in motion* (mid-reach, mid-turn, mid-stroke), recording exact limb/prop position, direction and pace.
  - Incoming clip begins *continuing the same motion* from a distinct angle or tighter framing, matching direction, speed and lighting.
  - Brief overlapping motion or an audio/Foley bridge starting slightly before or carrying past the cut (around a quarter- to half-second as a starting point) hides slight timing mismatches in AI renders.
- **Constant light and time cues.** Keep sun/window direction, shadow hardness and color temperature fixed unless the storyboard declares a time jump, location change or switch flip.

### Intentional-break waivers

Defaults serve comprehension, not dogma. If the brief explicitly asks for jagged energy, disorientation or rhythmic disruption (for example: music-video staccato cuts, panic montage, beat-synced color snaps):

- **Waive** only the rules that create the requested effect (such as the 30-degree separation, 180-degree axis or constant lighting rule).
- **Judge with editorial craft** instead of checklist labels: check whether cuts land tightly on the beat or sound accent, whether the viewer's focus carries smoothly across rapid frames, and whether the visual disruption reads as deliberate control rather than random drift.
- **Explain** the waiver in one line so reviewers do not flag deliberate craft as errors.
- **Still lock** the non-negotiable anchors that prove it is the same scene: subject identity and wardrobe, instrument/furniture/room layout, hardware/prop placement and the declared palette (for example, sticking to the exact two alternating light hues rather than drifting to random colors).

## Physical state tracking across cuts

Generative models frequently reset props and surfaces between shots. Add explicit `Out state` and `In state` columns to catch contradictions before rendering:

| State category | What to track | Typical AI break to prevent |
|---|---|---|
| Contact & surface | dry vs. wet, clean vs. dusty/muddy, smooth vs. creased | wet shoes turning spotless on the next shot |
| Container & seal | sealed/capped vs. open, full vs. half-empty vs. empty | drinking from a closed lid, or pouring full volume after emptying |
| Fasteners & garments | zipped/buckled/tucked/rolled vs. undone | strap, button or rolled sleeve flipping silently |
| Ownership & hands | which hand holds what; pocket/belt/table placement | object teleporting from one person or hand to another with no handoff |
| Progress & wear | intact vs. cut/assembled/moved | finished material reverting to uncut state |

If a state changes between two adjacent shots, either show the action changing it or insert an explicit elapsed-time cue/cutaway. Never force an unexplained jump.

## Choosing the transition / chaining mode

Pick per cut, never one setting for the whole project:

| Mode | Best for | Avoid when | Main risk & guard |
|---|---|---|---|
| `independent` | Establishing shots, location jumps, time skips, reaction/detail cuts, multi-angle coverage | One unbroken physical path where exact limb position must carry across | Subtle identity/room drift -> guard with shared approved plates + verbatim anchor blocks |
| `last-frame` (I2V chain) | Short physical continuations (same camera angle, same light, same subject path) | Hard location/time cuts (causes hallucinatory morphing) or long chains of 4+ clips | Generation degradation and exposure/color creep -> limit consecutive chains to 2–3 clips before re-anchoring on a clean still |
| `start/end` (keyframe bridge) | Moving cleanly between two known compositions within one short (3–5s) clip | Busy scenes with multiple subjects or unscripted mid-action beats | Middle-clip drift or rubbery warping between anchors -> keep duration short, change only one major variable, review the midpoint frame |

## Minimal shot/continuity table columns

For a **new** multi-shot preproduction plan, keep cells short (phrases, not paragraphs) so the table is usable at generation time:

`ID | Dur | Framing | Camera move | Refs (cast/room/prop) | Mode | Action (single beat) | Out state -> In state | Audio bridge`

When **tightening or fixing an existing compact table**, do not expand it to all nine columns. Keep the user's supplied columns, add only the minimum state/direction columns needed (such as `Out state -> In state` and a brief lighting/direction note), skip unrequested retry or audio commentary, and avoid flooding cells with blank `[placeholder]` brackets.
