Split the treatment by surface: **choreographed lockup** for the video end card, **bars-only micro-settle** for the web app header, and **sound on video only (silent in-app)**.

For a grid-monitoring brand, the motion metaphor is **signal lock on a calibrated meter**—crisp, critically damped deceleration with **zero bounce/overshoot**, and **no sparks, arcs, flicker, or glitch effects** (all of which visually read as a power fault).

### At a glance

| | 2-second video end card | Post-login web app header |
| --- | --- | --- |
| **Role** | Brand recall at close of a passive, one-off view | Subtle "live & ready" confirmation in a daily tool |
| **What animates** | Bars (staggered) + wordmark (masked slide) | Bars only — wordmark stays static & readable |
| **Duration** | ~0.92 s animation + **~1.08 s static hold** | **~340 ms** total |
| **Bar start state** | `scaleY(0)` → `scaleY(1)` | `scaleY(0.35)` → `scaleY(1)` (never invisible) |
| **Easing** | `cubic-bezier(0.16, 1, 0.3, 1)` (no overshoot) | `cubic-bezier(0.22, 1, 0.36, 1)` (no overshoot) |
| **Sound chime** | **Yes** — restrained 3-note ascending cue | **No** — silent |

---

### 1. Product walkthrough video end card (2.0 s)

Use a **staggered lockup reveal** anchored to the bars' shared baseline, finishing in under a second so the viewer gets a full second of stillness to register the mark.

* **0–120 ms — Clean canvas:** Establish the solid light/dark end-card background (no flash).
* **120–620 ms — Bar stagger (500 ms):** Grow the three bars vertically from their shared bottom baseline (`scaleY: 0 → 1`), left to right, **300 ms per bar** with a **100 ms stagger** (Bar 1: 120–420 ms, Bar 2: 220–520 ms, Bar 3: 320–620 ms).
  * *Optional accent:* A single subtle brightness settle on Bar 3 right at 620 ms (~150 ms) to convey "signal locked." Skip electric glows or pulses.
* **470–920 ms — Wordmark reveal (450 ms):** Overlap Bar 3 by ~150 ms so the motion feels continuous rather than stop-start. Use a tight **horizontal masked slide** (`translateX: -10px → 0` inside a clip mask flush beside the tallest bar) paired with `opacity: 0 → 1`. Skip letter-by-letter typing—it wastes hold time.
* **920–2000 ms — Static hold (~1.08 s):** Hold completely still so the wordmark (and any URL/CTA brought in by ~920 ms) stays legible through platform end-screen overlays. Hard-cut out or fade only the last 150 ms if cutting to black.

**Production note:** Align bar edges and inter-bar gaps to whole pixels in your master export (plus alpha / ProRes 4444 and light/dark variants) so H.264/HEVC compression doesn't blur the negative space between the bars.

---

### 2. Web app header micro-moment (post-login)

Keep it **peripheral, non-blocking, and bars-only**. Operators are logging in to inspect grid health, not watch a splash screen.

* **Keep the wordmark static** (`opacity: 1`, zero shift) for instant brand orientation and zero layout shift (CLS).
* **Animate only the three bars** from a partial resting height (`scaleY(0.35)` + `opacity: 0.5` → `scaleY(1)` + `opacity: 1`) so the logo never looks broken or missing before the animation starts.
* **Tight timing (~340 ms total):** **220 ms per bar**, **60 ms stagger** (Bar 1: 0–220 ms, Bar 2: 60–280 ms, Bar 3: 120–340 ms). No glows or blur filters—they smear at 20–28 px header scale.
* **Frequency:** Trigger **once per login session** (e.g., an ephemeral flag from the login redirect / `sessionStorage`), never on route changes, refreshes, or tab switches.
* **Safe resting state & accessibility:** Base styles keep the bars at full height (`scaleY(1)`). Apply the animation only via a transient class, use GPU-only properties (`transform`, `opacity`), and respect `prefers-reduced-motion`.

```css
/* SVG bars default to full height so failed JS/CSS still renders the full logo */
.vw-logo .bar {
  transform-box: fill-box;      /* origin relative to each bar, not the full viewBox */
  transform-origin: bottom center;
}

.vw-logo.is-settling .bar {
  animation: vw-bar-settle 220ms cubic-bezier(0.22, 1, 0.36, 1) backwards;
}

.vw-logo.is-settling .bar:nth-child(2) { animation-delay: 60ms; }
.vw-logo.is-settling .bar:nth-child(3) { animation-delay: 120ms; }

@keyframes vw-bar-settle {
  from { opacity: 0.5; transform: scaleY(0.35); }
  to   { opacity: 1;   transform: scaleY(1); }
}

@media (prefers-reduced-motion: reduce) {
  .vw-logo.is-settling .bar { animation: none; }
}
```

---

### 3. Should you add a sound chime?

* **Video end card — Yes (restrained, muted-safe):** A brief, warm **three-note ascending harmonic cue** timed directly to the three rising bar locks works well here—think soft sine/triangle tones, gentle attack, ~450–600 ms total with a short natural decay, sitting comfortably below voiceover level.
  * **Avoid:** Shrill high-pitched beeps, sharp clicks, bass drops, or electrical buzzes/zaps—in grid operations, those read as SCADA/fault alarms rather than reassurance.
  * **Guardrail:** The end card must carry full impact muted; most LinkedIn, docs, and office-screen playbacks start without sound.
* **Web app header — No (always silent):**
  1. **Alarm-fatigue / signal integrity:** In a monitoring app, audio should be reserved for actionable events (voltage anomalies, outages, threshold alerts). Using sound for branding blurs that contract.
  2. **Repetition and environment friction:** Control rooms, open offices, and live calls make repeated login chimes annoying fast.
  3. **Browser autoplay blocking:** Post-login redirects frequently lack a fresh user gesture on the target page, so audio playback will fail silently or inconsistently anyway.
