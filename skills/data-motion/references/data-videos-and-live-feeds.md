# Data videos and live feeds

Standalone data videos and live-updating metric screens sit at opposite ends of pacing, yet share the same rule: **never let movement outrun comprehension or disguise what actually changed in the data.** All durations and thresholds below are starting points.

## Chart videos (progressive line draws and reveals)

Design every data video to be understood **with the sound off** first; narration may add context, but titles, units, labels, and callouts must carry the finding on screen.

### Time budget structure

Always budget reading time before and after movement—never spend 98% of the runtime drawing and cut away on the final frame.

| Segment | Starting duration | Job |
| --- | --- | --- |
| **Opening orienting hold** | `1.5–2.5 s` | Show the headline takeaway (or neutral title), units, axes, and starting state before lines start moving. |
| **Main progression** | Remaining runtime | Advance steadily (typically `linear` across equal time intervals so slopes and speed reflect true rates). |
| **Inflection / anomaly holds** | `0.8–1.5 s` each | Slow down or pause briefly at key turning points, milestones, or one-off spikes with a short direct callout. |
| **Closing reading hold** | `2.5–4.0 s` (longer if dense) | Freeze on the complete, cleanly labeled final chart so viewers can inspect the ending before any loop or end card. |

- For short social clips (`10–15 s`), trim the progression rate or simplify the data rather than stealing time from the opening and closing holds.
- If showing a logo or credit card at the end, keep the finished chart visible first for a full closing hold—never cut straight to a blank logo frame within `0.3–0.5 s` of the last point landing.

### Series discipline and labeling

- **Cap simultaneous active lines:** Viewers cannot read seven competing saturated lines drawing at once. Spotlight `1–2` focal lines (or the total) in strong ink and drop the rest into muted gray context—or introduce series in sequential beats, or switch to static small multiples.
- **Direct labels over legends:** Attach each label directly to the leading tip (or final endpoint) of its line instead of making viewers bounce down to a color-only bottom legend while the chart moves. Add gentle vertical collision avoidance so converging labels never stack on top of each other.
- **Never rely on color alone:** Pair distinct hues with line weight, subtle dash patterns, end markers, or direct labels.

### Anomalies, missing gaps, and forecasts

- **Explain one-off shocks inline:** If a series spikes because of a one-time event (a policy change, a merger, a rare windfall), pause or slow slightly at that exact period and place a crisp 2–5 word callout pointing at the peak. Racing past it invites readers to mistake an anomaly for steady growth.
- **Do not bridge missing data silently:** When periods are missing, break the line (or switch to a clearly labeled dashed/dotted bridge) rather than drawing a solid continuous stroke that implies measured readings.
- **Separate actuals from provisional or forecast periods:**
  - *Visual separation:* switch to a clearly lighter/muted weight or opacity, distinct dashed stroke or hollow marker, a subtle shaded background band, and an explicit inline label (`Projected`, `Preliminary`, or `Incomplete`).
  - *Temporal separation:* add a brief pause (`~0.5–1.0 s`) at the boundary between the last verified reading and the forecast so the eye registers the shift from fact to estimate—or draw verified actuals first and reveal the forecast as a distinct closing beat.

## Rank transitions and bar-chart races

Bar-chart races work best for **engaging, narrated or silent-first overviews** of how a handful of leaders traded places over time. When a reader needs exact comparisons across many periods, prefer a static bump chart, slope chart, or small multiples.

- **Cap visible rows:** Show roughly **5 to 10 rows** (e.g., top 8–10) regardless of how many entities exist in the dataset. Let new entrants slide and fade smoothly in across the bottom boundary, and let departing items slide and fade cleanly out below it. Never cram 15–20 tiny unreadable bars onto one frame.
- **Keep identity constant:** Each entity keeps one fixed color, label, and optional concise tag/icon across the entire clip. Avoid assigning 15 bright competing hues; group secondary competitors in calm neutral or restrained regional tones and reserve stronger accent colors for the `1–3` focal contenders.
- **Zero-based scale and predictable rescaling:** Keep horizontal bars anchored at zero. As the leader grows, rescale the x-axis smoothly and continuously (never jumping abruptly) with clean, readable tick lines sliding across the plot so viewers feel the changing scale rather than assuming every bar behind the leader shrunk in absolute terms.
- **Throttle rank swaps:** Give vertical rank exchanges a smooth, readable swap duration (`~250–500 ms`, `ease-in-out`) with tiny visual layering consistency (the rising bar briefly crosses cleanly above the falling bar with slight contrast separation). Avoid rapid back-and-forth jitter by smoothing overly noisy sub-period sampling or choosing an appropriate aggregation unit (e.g., annual or rolling average).
- **Discrete period indicator and honest interpolation:**
  - Display the active period prominently in a fixed corner using **discrete units** (`2018`, `Q3 2021`)—never display invented fractional timestamps (`2018.63`).
  - Format animated bar-end counters with `tabular-nums` and consistent rounding matching source precision.
  - If you interpolate bar lengths smoothly between discrete snapshots (such as annual totals) to avoid jerky frame jumps, add a brief, plain footnote (`Smoothly interpolated between annual totals`) and keep any callout or inflection hold anchored to an actual measured period.
- **Milestone holds and closing frame:** Slow or pause (`~1.0–1.5 s`) at the key overtake or turning point with a concise direct label; end with a generous hold (`~2.5–4.0 s`) on the final ranked state and total units.
- **Pair with a static companion:** Embed a static poster showing a meaningful frame (usually the final ranking), playback controls (play/pause, scrub, replay), a brief text takeaway, and the underlying table or static summary chart.

## Live-updating and streaming metric feeds

Wallboards and operational monitors are stared at for hours. Restless motion causes fatigue and masks the real incidents operators are paid to notice.

- **Append and update in place:** Never clear a line chart and redraw it from zero on every poll. For rolling time windows, slide the window smoothly by one step and append only the new point/segment (and drop the oldest off the left edge), keeping existing history steady. For live bar or category views, transition only the changed bar lengths smoothly (`200–400 ms`, `ease-out`, zero bounce).
- **Kill fake "alive" motion:** Never pulse bars, glow borders, or breathe opacity continuously to prove the connection is active. Replace it with **one** quiet status indicator (`Live` / `Paused` / `Reconnecting`) plus a `tabular-nums` last-updated timestamp (e.g., `Updated 14:22:10` or `Updated 4s ago`).
- **Batch, throttle, and set a noise deadband:**
  - For human-read dashboards, coalesce bursts arriving faster than roughly `1–2 s` into calm, readable frames (or match the polling interval, e.g., every `5–10 s`).
  - Skip motion and highlights for tiny sub-threshold fluctuations (e.g., a change smaller than `~1–2%` or less than one meaningful unit) so noise does not hijack attention.
- **Stabilize the axis with headroom and hysteresis:**
  - Never auto-rescale a live y-axis (especially with bounce) whenever the maximum nudges by `1%`.
  - Add comfortable headroom above the current peak (`~15–25%` starting point, snapped to clean round ticks) and keep bars anchored at zero.
  - Apply **hysteresis** when shrinking back down: expand upward promptly when a real value approaches or exceeds the ceiling (using a crisp, non-bouncy `250–350 ms` transition and a subtle brief tick highlight so operators notice the scale changed), and step downward only after values stay comfortably below a lower threshold (e.g., `< 60%` of the current axis max) for several consecutive intervals (e.g., `3–5` polls).
- **Transient highlight for real changes:** When a specific bar, point, or KPI tile shifts meaningfully, apply a brief, calm emphasis—such as a soft background tint, subtle outline, or tiny dot halo that fades out over `~800–1,200 ms`—and keep the mark itself steady (no scale pop or jitter). Reserve stronger warning styling strictly for breached operational thresholds, paired with text/icon cues.
- **Handle late or retrospective corrections honestly:** Distributed telemetry often arrives late and revises an earlier point. Never silently snap historical data to a new height with zero trace.
  - Visually distinguish **provisional/open** windows (e.g., hollow dot or dashed trailing segment) from **finalized** ones.
  - When a previously displayed historical point is revised, mark it visibly (e.g., a small revision ring, subtle indicator badge, or updated tooltip noting `Revised` and, where helpful, the prior vs. updated value) and note `1 earlier point updated` quietly in the feed status rather than animating a jarring global redraw.
- **Pause control and reduced motion:**
  - Any auto-updating chart moving for longer than `~5 s` must expose an obvious, keyboard-accessible **Pause / Resume** control (and pausing automatically on deep inspection/hover is helpful if you show a calm count of buffered updates and offer a one-click jump back to live).
  - Under `prefers-reduced-motion: reduce`, skip sliding, scrolling, and fade-in sweeps: swap in the updated values and marks quietly in place (keeping `tabular-nums`, the timestamp, and clear threshold/revision markers).
