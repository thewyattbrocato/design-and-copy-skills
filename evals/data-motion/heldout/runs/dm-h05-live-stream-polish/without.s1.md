### Core Principle
Eliminate all **ambient motion** so the wallboard is calm at rest and **only meaningful operational change** draws a dispatcher’s eye.

---

### 1. Fixing the Four Wallboard Issues

| Issue Today | Root Cause of Harm | Polish Fix |
| :--- | :--- | :--- |
| **Wait-time line clears & redraws left-to-right from zero every 10s** | Destroys visual continuity, forces re-reading the entire series, and hides whether the latest point is a real spike. | **Incremental append + keyed data join.** Keep historical points anchored; append only the new right-hand segment (`180ms`, `cubic-bezier(0.2, 0, 0, 1)`, no overshoot) and shift the x-window by one bucket. Keep SLA/target reference lines completely static. |
| **Hub bars continuously pulse 70%→100% opacity** | Perpetual motion across 6 large elements causes eye fatigue and destroys figure-ground pop-out. | **Static 100% opacity bars.** Remove all continuous pulsing from data ink. Move liveness to a single header status indicator (see Section 4). On value change, animate only the changed bar’s length (`220ms` ease-out). |
| **Y-axis rescales with a smooth bounce on a 1% max change** | Moves the ruler under every series, making unchanged hubs look like they moved and hiding real spikes. | **Quantized scale + hysteresis + zero bounce.** Round ceilings to clean steps (e.g., `25`/`50` couriers or `5m` wait time) with `15–20%` headroom. **Scale up** immediately if a value exceeds `95%` of ceiling; **scale down** only after staying below `60–65%` for 3–6 consecutive polls (30–60s). Use a crisp `250ms` ease-out (never spring/bounce) and briefly highlight the updated max tick (`1.5s` bold/pill) so dispatchers notice the ruler shifted. |
| **Late telemetry (2 min prior) silently jumps** | Retroactive jumps erode trust and make dispatchers wonder if they missed a spike. | **Provisional window + explicit revision cue.** Style the trailing 2–3 min provisional window with a subtly dashed stroke so minor settling is expected. When a past point revises by a meaningful delta (`≥ 5%` or `≥ 30s`), smoothly adjust it (`250ms` ease-out), show a brief **ghost dot + vertical delta connector** from old→new value (fading after 30–60s), and display a quiet inline note in the chart header (e.g., `14:12 revised: 6.2m → 7.8m · late telemetry`) for 1–2 poll cycles. |

---

### 2. Update Cadence & Batching
* **Single atomic paint per poll:** Keep the 10-second poll interval, but diff and commit all updates (6 hub bars, wait-time line, KPIs, and timestamp) inside a single `requestAnimationFrame` batch so elements never cascade out of sync.
* **Noise deadband:** Always update underlying values accurately, but suppress visual highlight cues for sub-threshold jitter (e.g., `< 2 couriers` / `< 3%` on hubs, or `< 15s` on wait time) unless an SLA threshold is crossed.
* **Background/reconnect discipline:** If the browser tab/display sleeps or loses connection, do not replay queued animations on reconnect—snap directly to the latest server state.
* **Honest staleness:** If a poll fails or exceeds `25–30s` without a response, transition the status pill to a calm amber `Stale · Last updated HH:MM:SS` state rather than implying live data.

---

### 3. Subtle Change Highlighting
Replace constant motion with **localized, transient, delta-driven cues**:
* **Hub bars:** When a hub’s courier count changes beyond the deadband, briefly tint only the **delta segment** (or apply a soft row background wash for `1.5–2s`) and show a compact inline delta chip (`+4`, `-3`) that fades out over `4–6s`.
* **Wait-time spikes:** Keep the line stroke calm; when a point breaches the SLA threshold or jumps sharply, render a persistent **peak callout dot + direct value label** at the spike so it stays legible across the room.
* **Color discipline:** Keep routine deltas in muted neutral/cool tones; reserve saturated amber/red strictly for threshold breaches, sustained spikes, or stale feeds.

---

### 4. Pause & Live Status Controls
Place a compact control strip in the wallboard header (out of the data area):
* **Live status pill:** Static solid green dot + `Live · 14:22:10` (updates timestamp on poll rather than ticking `1s, 2s, 3s...` every second, which adds unnecessary wallboard flicker). Optionally allow a single subtle 1-beat pulse on the dot *only* when a poll arrives.
* **Pause / Resume (`Space` or button):** Freezes the visual canvas while continuing to buffer polls in the background. While paused, swap the pill to `Paused · 3 updates queued` with a `Resume (Live)` action. Resuming applies the latest snapshot in one clean update—never fast-forwarding intermediate frames.
* **Optional Scale Lock:** A secondary toggle (`Lock scale`) lets dispatchers pin the current axis ceiling during an active incident so sudden spikes aren't visually compressed.

---

### 5. Reduced-Motion Behavior
Support both `@media (prefers-reduced-motion: reduce)` **and** an explicit in-app **"Calm / Static Wallboard"** toggle (since shared wallboard TVs/kiosks rarely have OS reduced-motion enabled):
* **0ms data swaps:** Disable line-draw transitions, bar width animations, and axis rescaling transitions; values and axis ticks snap cleanly on each 10s batch.
* **Zero dot pulsing:** Keep the Live status dot completely static; rely on the `HH:MM:SS` timestamp for freshness.
* **Preserve non-motion signals:** Keep inline delta chips (`+4`, `-3`), SLA peak callout labels, the dashed provisional tail, and the late-telemetry revision marker + header note—every operational signal remains intact with zero movement.

---

### Recommended Rollout Order
1. **Stop the headaches immediately:** Remove bar opacity pulsing, remove axis bounce, and switch the line chart to incremental keyed updates.
2. **Stabilize the reference frame:** Add quantized y-axis steps with asymmetric up/down hysteresis and batched 10s commits.
3. **Make changes trustworthy & legible:** Add delta chips/row washes, provisional-window styling, and late-telemetry revision markers + header notes.
4. **Ship operator controls & accessibility:** Add the Live/Paused/Stale header strip, background-buffer resume, and `prefers-reduced-motion` + static wallboard mode.
