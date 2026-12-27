Here are the defects in the Tamarack Telemetry prototype, ranked **worst-first** by severity of data distortion, tracking failure, and accessibility harm, followed by concrete fixes.

---

### 1. Dropping the Zero Baseline on a Bar Chart (`$0–$640` → `$120–$210`)
* **Why it misleads:** Bar charts encode value by **length from a common baseline**. Truncating the y-axis to `$120` exaggerates differences—for example, `$180` vs. `$150` is a 1.2× difference in reality, but renders as a 2× difference in bar height (`60px` vs. `30px` above `$120`). Because this happens silently during a busy transition, viewers rarely notice the baseline shifted, and the deception **persists permanently** in the resting chart.
* **Fix:** Keep the bar baseline anchored at `$0` (e.g., rescale cleanly to `$0–$240`). If inspecting narrow differences within `$120–$210` is the real analytical goal, switch the mark to a **dot plot** (which encodes position rather than length) and visibly flag the non-zero axis with a clear axis label/scale callout.

---

### 2. Reusing DOM Elements by Array Index + Simultaneous Enter/Exit/Morph
* **Why it breaks tracking and misleads:**
  * **Broken object constancy:** Keying elements by array index means that when four regions exit and two enter, an exiting region's bar morphs directly into an unrelated incoming or surviving region's pie slice. Human vision reads continuous motion as identity—viewers will falsely infer that Region A's value became Region B's slice.
  * **Encoding collision:** Morphing bars (Cartesian length for comparing magnitudes) directly into pie slices (polar angle/area for part-to-whole shares) *while* adding and removing 6 series makes it impossible to tell whether a mark changed because its value changed, because it was filtered, or because the chart type changed.
* **Fix:**
  * Key every mark strictly by an immutable **`regionId`** (e.g., D3 `.data(rows, d => d.regionId)` or React `key={d.regionId}`), never array index.
  * **Stage the transition** instead of running everything at once: (1) fade/collapse exiting regions out → (2) update remaining series and rescale the axis → (3) fade/grow entering regions in.
  * Avoid morphing bars directly into pie slices. Complete the filter first, then transition the view via a clean cross-fade (or reconsider whether a pie chart is needed at all—a sorted bar or 100% stacked bar preserves comparison accuracy).

---

### 3. Broken `prefers-reduced-motion: reduce` Behavior
* **Why it fails:** `prefers-reduced-motion: reduce` is an accessibility setting for users with vestibular disorders, motion sickness, or attention sensitivities. Keeping the large-area spatial morph (bars warping into pie slices on a bounce curve) while stripping out the harmless axis opacity fade gets the requirement completely backward: large spatial/morphing motion is the trigger, whereas gentle opacity fades are safe.
* **Fix:** When `@media (prefers-reduced-motion: reduce)` (or `matchMedia('(prefers-reduced-motion: reduce)').matches`) is active, disable all spatial morphs, bounce easing, and rolling counters. Either snap immediately to the new state or use a brief, stationary **opacity cross-fade (`150ms`)** with zero translation, rotation, or shape morphing.

---

### 4. Single Simultaneous 2.2-Second Bounce-Eased Animation
* **Why it misleads and breaks tracking:**
  * **Bounce easing lies about the data:** Every frame of a data transition implies a value. Overshooting and bouncing past the target makes bars/slices momentarily display phantom spikes or dips that never existed.
  * **2.2 seconds is far too slow:** Interactive filter transitions should feel responsive, not theatrical. A 2.2s lockup interrupts exploratory workflows and causes awkward queuing if the user toggles filters quickly.
  * **Simultaneous compound change:** Changing data membership, y-axis scale, chart geometry, badges, and KPIs all at once exceeds visual tracking capacity.
* **Fix:**
  * Use a **monotonic, non-overshooting easing** such as `cubic-bezier(0.2, 0, 0, 1)` (ease-out).
  * Cap total duration to **300–500ms** for a single-step update, or **600–800ms total** across short, staged phases (e.g., `180ms` exit → `280ms` rescale/update → `180ms` enter), and make the transition **interruptible** so a new filter click immediately redirects to the latest target.

---

### 5. Desynchronized, Cross-Fading Categorical Risk Badges (`Low` → `High`)
* **Why it misleads:**
  * **State–data contradiction:** Switching the badge halfway through the bar's movement produces a screen where a visibly low bar is labeled `High` (or vice versa).
  * **Invalid interpolation:** Cross-fading two mutually exclusive discrete words blurs them on top of each other mid-transition and implies a continuous blend between categorical states.
* **Fix:**
  * Never cross-fade overlapping discrete labels. Swap cleanly (quick fade-out → replace text → fade-in, `~120–150ms` total) or snap without overlap.
  * Synchronize the badge update with the geometry: update it **as the bar finishes settling** (or at the exact moment it crosses the risk threshold, if threshold-driven) so the label never contradicts the visible bar.

---

### 6. Rolling Headline Totals to 4 Decimal Places in a Proportional Font
* **Why it misleads and breaks tracking:**
  * **False precision:** Showing `142.3817` next to a chart scaled in whole dollars (`$120–$210`) implies sub-cent precision that isn't meaningful and turns the digits into unreadable blur during motion.
  * **Horizontal layout jitter:** In a proportional sans-serif, `1` is narrower than `8`, so every animated frame shifts the string's width and shakes adjacent text/units horizontally.
  * **Fake intermediate figures:** A 2.2s odometer roll displays hundreds of fabricated totals that never existed in the dataset.
* **Fix:**
  * Apply `font-variant-numeric: tabular-nums;` (`font-feature-settings: "tnum";`) to all numeric readouts so digits have fixed advance widths and never jitter.
  * Match precision to the domain and chart scale (e.g., `$142` or `$142.38`, not 4 decimal places).
  * Replace the 2.2s roll with an **instant update + subtle opacity/highlight pulse (`150–200ms`)**, or at most a brief (`≤250ms`) ease-out transition using the final rounded precision.

---

### Recommended Replacement Spec (Summary)
| Dimension | Prototype (Current) | Recommended Fix |
| :--- | :--- | :--- |
| **Bar y-axis** | `$120–$210` (truncated) | `$0–$240` (zero baseline) or switch to dot plot |
| **Data join** | Array index | Stable `regionId` key |
| **Sequence & timing** | 1 simultaneous 2.2s bounce | Staged (`~650ms` total), ease-out, interruptible; cross-fade view change separately |
| **Risk badge** | Cross-fade mid-motion | Clean non-overlapping swap when mark settles (or crosses threshold) |
| **Headline totals** | 2.2s roll, 4 decimals, proportional font | `tabular-nums`, domain-appropriate precision (`$142` / `$142.38`), instant or `≤200ms` fade |
| **Reduced motion** | Keeps morph, drops axis fade | Disables morph/bounce/roll; instant swap or `150ms` opacity fade only |
