### QA Flag Triage Summary

| Flag | Cue(s) | Classification | Decision |
|---|---|---|---|
| **Flag 1** | Cue 1 | **Reject** | Keep `line:10%`; moving to bottom obscures/collides with the locked bottom 15% telemetry bar. |
| **Flag 2** | Cue 2 | **Reject** | Do not stretch to 1.5 s; 0.92 s (`5.4 CPS`) is already readable and 1.5 s cannot fit without overlapping Cue 1 or Cue 3. |
| **Flag 3** | Cues 2 & 3 | **Fix** | Remove the 100 ms overlap (`05.100` vs. `05.000`) to restore clean, flush cue handoff. |
| **Flag 4** | Cue 4 | **Fix** | Replace SRT commas with WebVTT periods: `00:00:08.500 --> 00:00:11.200`. |
| **Flag 5** | Cue 5 | **Modify** | Reject the paraphrase and correct the CPS calculation (`18.9`, not `20.4`); keep verbatim wording, optionally wrap lines / adjust timing if a ≤17 CPS ceiling applies. |
| **Flag 6** | Cues 5 & 6 | **Reject** | 0 ms gap (`14.000` → `14.000`) satisfies the platform's flush zero-gap chaining rule. |

---

### Flag-by-Flag Rationale & Targeted Fixes

- **Flag 1 (Cue 1) — Reject**
  `line:10%` is valid WebVTT cue-setting syntax and keeps Cue 1 clear of the permanent bottom 15% telemetry bar. Moving captions to the default bottom position creates a direct collision with safety-critical telemetry or obscures the caption itself. Leave Cue 1 untouched (`36 chars / 2.8 s = 12.9 CPS`).

- **Flag 2 (Cue 2) — Reject**
  `'Stop!'` is 5 characters (`5.4 CPS` at `0.92 s`), already above the common `0.833 s` (`5/6 s`) minimum duration floor for short interjections. Stretching to `1.5 s` is also impossible without overlap because the entire window between Cue 1 end (`00:00:03.800`) and Cue 3 start (`00:00:05.000`) is only **1.20 s**:
  - Anchoring start at `04.180` → ends `05.680` (**680 ms overlap** with Cue 3).
  - Anchoring end at `05.100` → starts `03.600` (**200 ms overlap** with Cue 1, still overlaps Cue 3).
  - Anchoring end at `05.000` → starts `03.500` (**300 ms overlap** with Cue 1, anticipating the command by 680 ms).
  - *Interaction with Flag 3:* If you resolve Flag 3 by trimming Cue 2's end to `05.000`, Cue 2 becomes `0.82 s` (13 ms under `0.833 s`); handle that during Flag 3 resolution rather than stretching to `1.5 s`.

- **Flag 3 (Cues 2 & 3) — Fix**
  Real 100 ms overlap (`00:00:05.100` > `00:00:05.000`) causes simultaneous stacking/flicker across two urgent safety cues. Confirm the exact speech boundary against audio and fix flush:
  - **Option A (preferred if Cue 3 starts at `05.100` or audio permits):** Change Cue 3 start to `00:00:05.100`. Keeps Cue 2 at `0.92 s` (`5.4 CPS`); Cue 3 becomes `2.70 s` (`38 chars / 2.7 s = 14.1 CPS` after the `2400 V` fix).
  - **Option B (if Cue 3 strictly begins at `05.000`):** Trim Cue 2 end to `00:00:05.000`. If enforcing a ≥`0.833 s` or `1.0 s` floor, pull Cue 2 start slightly earlier (e.g., `00:00:04.167` for `0.833 s`, or `00:00:04.000` for `1.0 s`, leaving a 200 ms gap after Cue 1).

- **Flag 4 (Cue 4) — Fix**
  `00:00:08,500 --> 00:00:11,200` uses SRT comma separators instead of WebVTT periods (`.`). Compliant WebVTT parsers **reject and silently drop the entire cue**, hiding *"Verify beacon light before opening."*
  - Change timing line only to: `00:00:08.500 --> 00:00:11.200` (text is clean: `35 chars / 2.7 s = 13.0 CPS`).

- **Flag 5 (Cue 5) — Modify**
  1. **Reject the paraphrase:** Never rewrite a verbatim regulatory mandate. `'Everyone leave bay first.'` drops who (`personnel`), which location (`gate bay`), and the critical operational trigger (`before sluice release`).
  2. **Correct the CPS math:** `All personnel clear gate bay before sluice release.` is **51 characters** (including the period; 50 without) over `2.7 s` (`14.000 − 11.300`):
     - Actual reading speed: **`18.9 CPS`** (51 / 2.7 = 18.89 CPS; 50 / 2.7 = 18.52 CPS) — **not** `20.4 CPS` (which matches `51 / 2.5 s`, suggesting a misread duration or miscount of 55 chars).
     - `18.9 CPS` is under a 20 CPS ceiling, though above a stricter 17 CPS ceiling.
  3. **Targeted remediation:** Keep every word verbatim. Break the 51-character single line into two balanced lines (to stay under a 42-char/line cap):
     ```vtt
     All personnel clear gate bay
     before sluice release.
     ```
     *Only if* a strict ≤17 CPS house ceiling applies and audio permits, pull start into the preceding 100 ms gap (`00:00:11.200` → `18.2 CPS`) and/or nudge the Cue 5/6 flush boundary to `00:00:14.300` (`17.0 CPS` from `11.300`, or `16.5 CPS` from `11.200`, keeping Cue 6 at `14.0 CPS` and preserving zero-gap chaining).

- **Flag 6 (Cues 5 & 6) — Reject**
  `00:00:14.000` → `00:00:14.000` is a 0 ms flush transition, which **explicitly matches** the platform's flush zero-gap chaining requirement. Do not insert an artificial gap. Cue 6 itself is clean (`35 chars / 2.8 s = 12.5 CPS`).

---

### Critical Unflagged Error

- **Cue 3 — Life-safety voltage magnitude error (`240 V` vs. `2400 V`):**
  The audio clearly states **`2400 V`**, but Cue 3 renders **`240 V`** — a **10× error** that understates medium/high voltage as standard low voltage. On a spillway lockout/voltage-check procedure, this directly risks wrong meter rating, inadequate PPE/arc-flash protection, and fatal electrocution.
  - **Fix (Cue 3 text):** `Check lockout voltage on panel 2400 V.` (`38 chars`; `13.6 CPS` at `2.8 s` or `14.1 CPS` at `2.7 s` under Option A).

### Other Unflagged Issues to Address

- **Cues 2–6 — Missing safe-zone `line:` placement:** Only Cue 1 specifies `line:10%`. Cues 2–6 omit a `line:` setting, so WebVTT defaults them to the bottom edge—directly overlapping the **locked bottom 15% telemetry bar** (especially if Cue 5 wraps to two lines). Audit the feed and apply consistent clearance positioning (e.g., `line:10%` matching Cue 1, or a verified position safely above the bottom 15% bar).
- **Cue 5 — Single-line length:** At **51 characters**, Cue 5 exceeds the standard 42-character line limit; wrap verbatim as noted in Flag 5 above.
- **Metadata hygiene:** Ensure the trailing `(Audio track note: ...)` line is excluded from the delivered `.vtt` file itself.
- **Gaps across Cues 1–5 (informational):** Cue 1→2 (`380 ms`), Cue 3→4 (`700 ms`), and Cue 4→5 (`100 ms`) have non-zero gaps. Normally flush zero-gap chaining applies only to back-to-back speech (not silence pauses), so no change is needed unless the platform enforces global zero-gap chaining across pauses too.

*(Cue 1 and Cue 6 wording/timings remain completely untouched—no clean cues rewritten.)*
