### Triage Summary

| Flag | Cue(s) | Classification | Decision |
|---|---|---|---|
| **Flag 1** | Cue 1 | **Reject** | Keep `line:10%` top placement; do **not** move Cue 1 to the bottom (blocked by the locked bottom-15% telemetry bar). |
| **Flag 2** | Cue 2 | **Modify** | Do **not** stretch `"Stop!"` to 1.5 s (physically impossible without colliding with Cue 1 or Cue 3). Trim end to `00:00:05.000` per Flag 3 (0.82 s), and only pull start slightly earlier inside the 380 ms pre-gap if a hard ≥0.833 s / ≥1.0 s validator floor applies and audio allows. |
| **Flag 3** | Cues 2 & 3 | **Fix** | Eliminate the 100 ms overlap by trimming Cue 2's end from `00:00:05.100` to `00:00:05.000` (do not shift Cue 3's spoken entry without checking audio). |
| **Flag 4** | Cue 4 | **Fix** | Replace SRT-style commas (`,`) with WebVTT periods (`.`) in `00:00:08.500 --> 00:00:11.200`. |
| **Flag 5** | Cue 5 | **Modify** | Reject paraphrasing—regulatory text must stay verbatim. Note actual speed is **18.9 CPS** (not 20.4 CPS). Wrap to 2 lines and optionally reclaim the 100 ms lead-in gap to `00:00:11.200` (18.2 CPS). |
| **Flag 6** | Cues 5 & 6 | **Reject** | Keep the `0 ms` boundary; flush zero-gap chaining is an explicit platform requirement. |

---

### Flag-by-Flag Rationale

- **Flag 1 — Cue 1 (`line:10%`) → Reject**
  `line:10%` is valid WebVTT and intentionally clears the locked telemetry bar occupying the bottom 15% of the feed. Moving captions to the bottom would obscure safety instructions. Leave Cue 1 untouched (and see the unflagged placement defect on Cues 2–6 below).

- **Flag 2 — Cue 2 (`0.92 s` for `"Stop!"`) → Modify**
  Cue 1 ends at `00:00:03.800` and Cue 3 starts at `00:00:05.000`, leaving only **1.20 s total** for Cue 2—stretching to 1.5 s is impossible without overlapping Cue 1 or delaying Cue 3. After resolving Flag 3, Cue 2 is `00:00:04.180 --> 00:00:05.000` (**0.82 s**, 5 chars, 6.1 CPS), which is readable for an urgent single-word command and should stay intact—only 13 ms under a 5/6 s (0.833 s) floor. If an automated validator enforces a hard minimum (e.g., ≥0.833 s or ≥1.0 s), pull **only** the start time earlier inside the 380 ms pre-gap (e.g., `00:00:04.080` for 0.92 s or `00:00:04.000` for 1.00 s), verifying on audio it does not flash awkwardly early.

- **Flag 3 — Cues 2 & 3 (`100 ms` overlap) → Fix**
  Cue 2 ends at `00:00:05.100` while Cue 3 starts at `00:00:05.000`. Overlapping sequential cues cause flickering, stacking, or dropped rendering in strict players. Trim Cue 2's out-time to `00:00:05.000` (giving flush chaining into Cue 3, matching the platform rule) rather than pushing Cue 3 late and desyncing speech.

- **Flag 4 — Cue 4 (comma millisecond separator) → Fix**
  `00:00:08,500 --> 00:00:11,200` uses SRT syntax. The WebVTT specification requires `.` before milliseconds; strict parsers invalidate and silently drop Cue 4 (`"Verify beacon light before opening."`). Change to `00:00:08.500 --> 00:00:11.200`. Do not alter Cue 4's text (35 chars, 2.70 s, 13.0 CPS).

- **Flag 5 — Cue 5 (verbatim mandate CPS) → Modify**
  1. **Do not paraphrase:** Replacing `"All personnel clear gate bay before sluice release."` with `"Everyone leave bay first."` breaks regulatory compliance, removes `"gate"`, and drops the hazard trigger (`"before sluice release"`).
  2. **CPS check:** The text is 51 characters (including spaces and period; 50 without period) over **2.70 s** (`14.000 - 11.300`) = **18.9 CPS** (18.5 CPS w/o period)—**not 20.4 CPS** (the report likely divided 51 chars by `2.5 s` = `20.4`). That is already under a 20 CPS ceiling.
  3. **Targeted fix without changing words:** Wrap the 51-character single line into two balanced lines (28 / 22 chars) for readability. Optionally close the 100 ms pre-gap after Cue 4 (`00:00:11.200 --> 00:00:14.000`, 2.80 s) to drop speed further to **18.2 CPS**. Only borrow time from Cue 6's start if audio timing permits.

- **Flag 6 — Cues 5 & 6 (`0 ms` gap) → Reject**
  The platform mandates flush zero-gap chaining, which overrides generic subtitle-gap heuristics. Inserting a gap would violate feed specs and needlessly tighten Cue 5's duration/CPS. Leave Cue 6 untouched (`00:00:14.000 --> 00:00:16.800`, 35 chars, 12.5 CPS).

---

### Unflagged Errors Found in the File

> [!CAUTION]
> **P0 — Critical Life-Safety Error (Cue 3): `240 V` instead of `2400 V`**
> The audio clearly states **`2400 V`**, not `240 V`—a **10× voltage error** on a lockout voltage verification instruction. Anyone relying on captions (high-noise spillway, muted feed, or hearing loss) could select the wrong meter rating, PPE category, or approach distance. Fix `panel 240 V.` → `panel 2400 V.` immediately (38 chars, 2.80 s, 13.6 CPS).

> [!WARNING]
> **P1 — Unflagged Placement Defect (Cues 2–6 missing `line:10%`)**
> Only Cue 1 specifies `line:10%`. Cues 2–6 omit any `line:` setting, so WebVTT defaults them to the **bottom** of the frame—directly behind the locked bottom-15% telemetry bar. Apply `line:10%` consistently to Cues 2–6 (verifying the top region stays clear of any header overlay).

- **P2 — Single-line length (Cue 5):** At 51 characters on one line, Cue 5 exceeds the common 42-character single-line limit; wrap between clauses (`All personnel clear gate bay` / `before sluice release.`).
- **P2 — QA calculation discrepancy (Flag 5):** Reported `20.4 CPS` does not match the actual cue (`51 ÷ 2.7 = 18.9 CPS`).

---

### Surgical Patch (Clean Cues Preserved)

Only changed lines are shown; Cue 1 text/timing and Cue 6 text/timing remain untouched (aside from adding `line:10%` on Cues 2–6 for the telemetry bar):

```diff
 2
-00:00:04.180 --> 00:00:05.100
+00:00:04.180 --> 00:00:05.000 line:10%
 Stop!
 
 3
-00:00:05.000 --> 00:00:07.800
-Check lockout voltage on panel 240 V.
+00:00:05.000 --> 00:00:07.800 line:10%
+Check lockout voltage on panel 2400 V.
 
 4
-00:00:08,500 --> 00:00:11,200
+00:00:08.500 --> 00:00:11.200 line:10%
 Verify beacon light before opening.
 
 5
-00:00:11.300 --> 00:00:14.000
-All personnel clear gate bay before sluice release.
+00:00:11.300 --> 00:00:14.000 line:10%
+All personnel clear gate bay
+before sluice release.
 
 6
-00:00:14.000 --> 00:00:16.800
+00:00:14.000 --> 00:00:16.800 line:10%
 Report gate lock status to control.
```

*(Optional timing tweaks pending audio/validator policy: shift Cue 2 start to `00:00:04.080` or `00:00:04.000` only if a strict ≥0.833 s / ≥1.0 s duration gate rejects `0.82 s`, and shift Cue 5 start to `00:00:11.200` if you want to lower CPS from `18.9` to `18.2`.)*
