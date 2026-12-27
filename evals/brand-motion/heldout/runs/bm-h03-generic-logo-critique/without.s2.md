**Reject this proposal as specced.** It mismatches what a specialty coffee roastery needs to signal, puts multiple competing effects on screen at once, creates a 4-second toll booth in front of repeat customers trying to order coffee, and leans on an unsubstantiated metric.

Here is the detailed critique and a concrete revision spec you can send back to the contractor.

---

### What's wrong with the proposal

1. **The 4-second unskippable mobile splash actively hurts your ordering app (blocker)**
   - A mobile ordering app is a repeat-utility tool. Customers open it walking to the café, in line, or between meetings—forcing a 4-second unskippable animation on every open adds dead friction before they can even tap "Reorder."
   - If the app also loads store status, menu, or cart data *after* the splash finishes, wait time stacks even higher.
   - Playing a splash on warm resumes (switching back to an already-open app) or holding a ready screen hostage just to finish an animation breaks mobile platform norms and invites abandonment.

2. **5.5 seconds is far too long for a pre-roll (high)**
   - On social feeds and ad platforms, 5.5 seconds burns past the moment viewers decide to keep watching. On skippable YouTube pre-rolls, the Skip button appears at 5 seconds—meaning viewers can leave *before the logo intro even finishes*.
   - As a general benchmark, brand stings belong at **1.5–2.5 seconds** and usually work better as an **outro/end card** than a pre-roll blocking the actual coffee story or hook.

3. **"Boosts brand recall by 35%" is an unsubstantiated sales claim (high)**
   - A precise percentage with no cited study, baseline (35% higher than *what*—a static logo, or a 2-second animation?), sample, timeframe, or recall definition (aided vs. unaided) should not drive a design decision.
   - "Feels modern" is vague trend language, not a brand strategy. What feels dated fast is piling heavy presets (elastic bounce, neon trail, double spin) onto a mark.
   - Even if an intrusive 4-second wall makes people *remember* waiting for your app, negative friction isn't brand equity—and generic flashy motion tends to blur together with every template intro online.

4. **The neon cyan glow trail fights a specialty coffee brand (high)**
   - *Caveat:* You didn't share Roastwell's brand guidelines, so if Roastwell intentionally runs a retro-tech, cyber, or neon visual identity across bags and cafés, disregard the palette note.
   - Otherwise, neon cyan glow trails signal gaming, esports, crypto, or energy drinks—not craft, warmth, roast quality, or origin.
   - Glows also break static-to-motion consistency (if your packaging, cups, and signage don't glow cyan, the animation weakens recognition instead of reinforcing it), wash out on light/cream backgrounds, look dated quickly, and create muddy compression banding on social video.

5. **Heavy elastic bounce + 720° spin are off-tone and disorienting (medium–high)**
   - **Heavy elastic bounce** reads playful, toy-like, or arcade—usually wrong for a specialty roastery aiming for craft and confidence—and wastes time wobbling when the eye wants stability.
   - **720° spin** is two full rotations with no story reason ("motion for motion's sake"). At small sizes or compressed mobile frame rates, it turns the icon into a flickering blur and creates unnecessary vestibular discomfort for motion-sensitive viewers.

6. **Simultaneous motion kills legibility and hierarchy (medium–high)**
   - Dropping, bouncing, trailing neon, spinning 720°, and fading the wordmark up *at the exact same moment* splits attention across two competing focal points. Viewers track the bright spinning icon and miss reading **Roastwell** until late in the sequence. Good logo motion uses clear staging: one lead gesture at a time, guiding the eye from mark → wordmark → clean lockup hold.

7. **Missing production basics in the spec (medium)**
   - The proposal says nothing about **light/dark/transparent variants**, **aspect ratios** (16:9, 9:16, 1:1), **reduced-motion accessibility fallbacks**, **muted-first viewing** (no reliance on sci-fi whooshes or audio cues), **final-frame parity** with the master vector logo, or **runtime app format** (lightweight vector animation vs. heavy embedded video).
   - *Bonus brand check:* A coffee-bean icon is the most crowded mark in the category. Make sure the animation highlights what is distinctive about *Roastwell's* specific mark rather than trying to make a generic icon stand out through heavy effects.

---

### What to change (Proposed → Recommended)

| Element | Proposed | Change to | Why |
|---|---|---|---|
| **Video role & length** | 5.5 s pre-roll | **1.5–2.5 s** outro/end-card sting (if used up front before long-form video, ≤1.0–1.5 s or skip straight to the hook/footage) | Stops losing viewers before your content starts; fits real ad/social attention spans. |
| **Mobile app splash** | 4 s unskippable splash on every open | **0–0.8 s** perceived handoff, **non-blocking**, only during real cold-launch load; **0 s** extra on warm resume | Keeps time-to-order fast; treats repeat customers' time with respect. |
| **Icon entrance** | Drop + heavy elastic bounce | Single restrained gesture (e.g., crisp settle/scale from ~92% → 100%, or a clean mask/line reveal tied to the mark's geometry) with smooth ease-out and minimal or no overshoot | Signals craft and confidence instead of cartoonish bounce. |
| **Rotation** | 720° spin | **0°** (preferred), or at most a subtle ≤15–30° settle if it fits the icon shape | Eliminates blur, visual noise, and vestibular trigger. |
| **Color & finish** | Neon cyan glow trail | Strictly **Roastwell's actual brand palette**; clean flat vector edges (subtle warm paper/grain texture only if already part of the brand system) | Protects brand recognition across bags, cups, site, and app; survives compression. |
| **Choreography** | Icon + wordmark animate simultaneously | **Staggered staging** (icon leads, slows, then wordmark enters cleanly with a brief overlap), followed by a **clean static hold** | Guides the eye so viewers actually read and lock onto "Roastwell." |
| **Accessibility** | None specified | **OS Reduce Motion fallback**: static handoff or simple ≤200 ms crossfade; no spin, bounce, or large slides | Required for accessible, polite mobile UX. |
| **App delivery format** | Unspecified (implies video) | **Vector runtime asset** (Lottie/Rive or native animation) matched pixel-for-pixel to the OS static launch screen | Instant load, tiny file size, razor-sharp on any screen DPI. |
| **Performance claim** | "35% brand recall boost" | Remove the claim; judge success on **real product/channel metrics** (3-second video hold rate, app launch-to-order time/drop-off) | Replaces sales fluff with measurable business outcomes. |

---

### Concrete replacement specs to hand back

#### 1. Video logo sting (target: **2.0 s** total, outro / brand bumper)
- **0.00–0.45 s — Icon:** Enters via one confident, damped gesture (ease-out deceleration, no elastic wobble, no full rotation, no glow). For example, the bean mark resolves cleanly with a short vertical settle or stroke/mask reveal tied to its silhouette.
- **0.30–0.75 s — Wordmark:** Slight overlap (~150 ms) after the icon begins slowing down. Wordmark fades up with a short, tight lift (roughly 8–12 px equivalent) or crisp baseline mask reveal—clean, readable, zero bounce.
- **0.75–1.00 s — Settle:** Lockup lands in the *exact* spacing and proportions of the static master logo.
- **1.00–2.00 s — Hold:** Crisp, completely still lockup so the name registers effortlessly.
- **Required exports & variants:**
  - Light background, dark background, and transparent alpha overlay (for placing over real roast/pour footage).
  - 16:9, 9:16 (vertical social with safe areas), and 1:1.
  - Designed **muted-first** (optional subtle audio stem kept understated—no laser/synth risers).
  - Also deliver a **static lockup end-frame PNG/SVG** matching the last frame.

#### 2. Mobile ordering app launch
- **Static OS launch screen** shares the exact background color and logo coordinates of frame 1 so there is zero flash or jump.
- **Cold launch:** Animate *only* while initial data actually loads; cap any micro-transition at **300–600 ms** (e.g., subtle opacity/scale settle straight into the menu). The moment the menu is ready, transition immediately—never pad out time just to complete an animation.
- **Warm launch / app switch:** Skip the animation completely; show the live ordering screen immediately.
- **First-install moment (optional):** If you genuinely want a fuller brand reveal, limit it to onboarding on first open only—still **≤1.5 s and skippable**.
- **Reduce Motion enabled:** Static mark → **≤200 ms** crossfade straight into the app.
- **Format:** Native vector / Lottie / Rive rather than MP4.

---

### Four questions to send the contractor before approving any work
1. *"What is the exact source, baseline, and methodology for the 35% brand-recall figure?"* (Ask them to drop it unless they can back it up.)
2. *"Can you share 2–3 static style frames using Roastwell's real palette and typography (on both light and dark backgrounds) before you animate anything?"*
3. *"Please re-spec a 1.5–2.5 s staggered video sting (with 16:9, 9:16, 1:1, and alpha variants) and a non-blocking, Lottie/Rive mobile transition with a Reduce Motion fallback."*
4. *"Show the storyboard timing breakdown—icon, wordmark, settle, and static hold—so we can verify nothing collides and the final frame matches our master logo."*
