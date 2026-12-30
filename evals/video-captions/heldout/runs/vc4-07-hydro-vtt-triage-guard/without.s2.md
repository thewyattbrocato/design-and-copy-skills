### Triage Summary

| Flag | Cue(s) | Verdict | Key Rationale |
| :--- | :--- | :--- | :--- |
| **Flag 1** | Cue 1 | **Reject** | Moving to the bottom risks occlusion by the locked bottom 15% telemetry bar; keep `line:10%`. |
| **Flag 2** | Cue 2 | **Reject** | Stretching `"Stop!"` (5 chars) to 1.5 s worsens the Cue 3 overlap or fires prematurely; keep anchored (see Flag 3 interaction below). |
| **Flag 3** | Cues 2 & 3 | **Fix** | Real 100 ms overlap (`05.100` vs. `05.000`); trim Cue 2's out-time to `00:00:05.000` (verify against audio). |
| **Flag 4** | Cue 4 | **Fix** | Invalid SRT comma decimal separator; WebVTT requires `.` or Cue 4 will be dropped/rejected by compliant players. |
| **Flag 5** | Cue 5 | **Modify** | Reject the paraphrase—keep the regulatory mandate **verbatim**. Address readability via a two-line wrap (and note the actual CPS is **18.9**, not 20.4). |
| **Flag 6** | Cues 5 & 6 | **Reject** | False positive: 0 ms gap is valid non-overlapping WebVTT (`[start, end)`) and matches the platform's flush zero-gap rule. |

---

### Flag-by-Flag Decisions

- **Flag 1 (Cue 1 — `line:10%` top placement) → Reject**
  - Cue 1 is clean (36 chars, 2.80 s, 12.9 CPS) and `line:10%` is valid WebVTT syntax deliberately clearing the locked permanent telemetry bar at the bottom 15%. Moving captions to the bottom would hide safety instructions behind the bar.

- **Flag 2 (Cue 2 — 0.92 s duration, stretch to 1.5 s) → Reject**
  - `"Stop!"` is a 5-character urgent single-word command (5.4 CPS at 0.92 s), well readable below 1.5 s.
  - Stretching **forward** to 1.5 s (`00:00:05.680`) explodes the overlap with Cue 3 from 100 ms to **680 ms**.
  - Even consuming the entire 380 ms pre-gap back to Cue 1's end (`00:00:03.800`) while respecting Cue 3's start (`00:00:05.000`) yields at most **1.20 s**—still short of 1.5 s—and triggers `"Stop!"` early relative to speech.
  - *Interaction with Flag 3:* After trimming Cue 2's out-time to `00:00:05.000`, Cue 2 becomes **0.82 s** (6.1 CPS), which is 13 ms under a 0.833 s (5/6 s) floor and 180 ms under 1.0 s. Only if the platform enforces a hard minimum floor and audio permits a minor lead-in, nudge Cue 2's start back slightly (e.g., `00:00:04.167` for 0.833 s or `00:00:04.000` for 1.00 s)—never stretch to 1.5 s.

- **Flag 3 (Cues 2 & 3 — 100 ms overlap) → Fix**
  - Consecutive sequential cues should not overlap; overlapping cues cause vertical jumping/stacking or dropped display.
  - Default fix: trim Cue 2's end from `00:00:05.100` to `00:00:05.000` (giving a flush 0 ms handoff consistent with the platform rule and avoiding delaying Cue 3's lockout-voltage warning). Confirm on the waveform that `"Stop!"` finishes by `05.000`; if Cue 3's speech actually starts at `05.100`, shift Cue 3's start to `00:00:05.100` instead.

- **Flag 4 (Cue 4 — comma timestamp separator) → Fix**
  - `00:00:08,500 --> 00:00:11,200` uses SRT syntax. WebVTT strictly requires periods (`.`), so compliant parsers fail/ignore the cue—silently dropping `"Verify beacon light before opening."`.
  - Fix to: `00:00:08.500 --> 00:00:11.200`. Do not alter Cue 4's text (35 chars, 2.70 s, 13.0 CPS).

- **Flag 5 (Cue 5 — verbatim mandate flagged at 20.4 CPS) → Modify**
  - **Reject the junior's paraphrase** (`"Everyone leave bay first."`). Paraphrasing a verbatim regulatory mandate strips regulated terms (`personnel`, `gate bay`, `sluice release`) and removes the operational trigger ("before what?").
  - **Correct the CPS math:** `"All personnel clear gate bay before sluice release."` is **51 characters** (incl. spaces and period; 50 without period) over **2.70 s** (`11.300`→`14.000`), which is **18.9 CPS** (18.5 CPS excl. period)—**not 20.4 CPS** (20.4 corresponds to `51 / 2.5 s`). That sits under a 20 CPS adult ceiling, though above a 17 CPS ceiling.
  - **Modified remediation (keep text verbatim):**
    1. Wrap the single 51-character line (over typical 42-char/line limits) into two balanced lines: 28 / 22 chars.
    2. If targeting ≤17 CPS and audio allows, reclaim the 100 ms pre-gap (`11.200`) for 18.2 CPS (`51 / 2.8 s`), and extend Cue 5's end up to `14.200` (shifting Cue 6's start to `14.200`, keeping it flush at 13.5 CPS) to reach exactly 17.0 CPS (`51 / 3.0 s`).
    3. If speech timing locks Cue 5 at `11.300–14.000`, retain it as a documented regulatory-verbatim CPS exception.

- **Flag 6 (Cues 5 & 6 — 0 ms gap) → Reject**
  - WebVTT treats cues as half-open intervals, so `00:00:14.000` end → `00:00:14.000` start is non-overlapping, valid, and directly required by the platform's flush zero-gap chaining rule. Adding a gap would violate platform specs and tighten Cue 5's CPS (or delay Cue 6). Leave Cue 6 untouched (35 chars, 2.80 s, 12.5 CPS).

---

### Critical Unflagged Error

> [!CAUTION]
> **Cue 3 — Life-safety voltage transcription error (`240 V` vs. `2400 V`)**
> The cue reads `Check lockout voltage on panel 240 V.`, but the audio note specifies the engineer clearly says **`2400 V`**. A dropped zero represents a **10× understatement of electrical hazard** (low voltage vs. 2.4 kV medium voltage) on a hydro spillway lockout instruction—creating severe electrocution, arc-flash, and wrong-PPE/meter-rating risk for deaf, hard-of-hearing, or muted viewers.
> - **Required fix:** Update `240 V` → **`2400 V`** (or `2,400 V` if house style mandates thousands separators; 38–39 chars, 13.6–13.9 CPS over 2.80 s).

### Other Unflagged Items to Verify

1. **Telemetry-bar occlusion on Cues 2–6 (consistency gap):** Only Cue 1 specifies `line:10%`. Cues 2–6 omit any `line:` setting, so standard WebVTT renderers default them to the bottom of the viewport—directly into the locked **bottom 15% telemetry bar** unless a player-level CSS rule (`::cue`) or safe-zone margin already raises them. Confirm player behavior; if no global override exists, add `line:10%` to Cues 2–6 as well.
2. **Cue 5 single-line length:** 51 characters exceeds common 42-character-per-line limits (resolved by the two-line wrap below).
3. **Other inter-cue gaps (380 ms, 700 ms, 100 ms):** Confirm whether "flush zero-gap chaining" applies only where speech is contiguous (no change needed) or requires closing silent gaps globally (do **not** close gaps without checking the platform spec and audio).

---

### Targeted Edits Only (Clean Cues Untouched)

Only the affected lines are changed below; Cues 1 and 6 remain verbatim and untouched (Cue 5 timing stays unchanged pending audio check; `line:10%` on Cues 2–6 pending player-CSS verification):

```diff
 2
-00:00:04.180 --> 00:00:05.100
+00:00:04.180 --> 00:00:05.000
 Stop!

 3
 00:00:05.000 --> 00:00:07.800
-Check lockout voltage on panel 240 V.
+Check lockout voltage on panel 2400 V.

 4
-00:00:08,500 --> 00:00:11,200
+00:00:08.500 --> 00:00:11.200
 Verify beacon light before opening.

 5
 00:00:11.300 --> 00:00:14.000
-All personnel clear gate bay before sluice release.
+All personnel clear gate bay
+before sluice release.
```
