### Critical unflagged defect (fix first)

- **Cue 3 (`00:00:05.000 --> 00:00:07.800`) — 10× voltage error (life-safety hazard):** The caption reads `240 V.`, but the audio note confirms the engineer says **`2400 V`**. Fix immediately to:
  `Check lockout voltage on panel 2400 V.` (38 chars; 13.6 CPS at 2.80 s, or 14.1 CPS at 2.70 s if shifted to `00:00:05.100`).

### Other unflagged findings

- **Cues 2–6 missing top-safe positioning (major, verify player CSS):** Only Cue 1 has `line:10%`. Because a locked permanent telemetry bar occupies the bottom 15% of this feed, Cues 2–6 will default to the bottom edge and risk colliding with the telemetry bar unless the player stylesheet globally elevates the track lane above 15%. Add `line:10%` to Cues 2–6 if player CSS does not handle it globally.
- **Cue 5 single-line width (moderate):** `All personnel clear gate bay before sluice release.` is **51 CPL** on one line, exceeding the 16:9 cap (37–42 CPL). Wrap verbatim onto two grammatical lines (28 / 22 CPL) as shown below. *(Also check Cue 3 at 38 CPL: fine under a 42 CPL streaming cap; if the feed enforces a strict 37 CPL cap, wrap to `Check lockout voltage` / `on panel 2400 V.`)*

---

### Assumptions & baselines

16:9 landscape closed WebVTT, 24–30 fps frame math, English reading-speed baselines (**17–20 CPS** general adult; **13–16 CPS** dense technical/safety), **37–42 CPL**, minimum duration **0.83–1.0 s** (single-word beats near 0.83 s). Platform rules supplied here (locked bottom 15% telemetry bar, flush 0 ms gap chaining, verbatim regulatory mandate) override defaults.

---

### QA flag triage

| Flag | Cue(s) | Verdict | Rationale & action |
|---|---|---|---|
| **Flag 1** | Cue 1 | **Reject** | `line:10%` is valid WebVTT top-safe placement (~8–10% clearance) that keeps Cue 1 clear of the locked bottom 15% telemetry bar. Moving captions to the bottom would collide with telemetry. Leave Cue 1 untouched. |
| **Flag 2** | Cue 2 | **Reject** | `0.92 s` (~22 f at 24 fps / ~28 f at 30 fps) is already compliant for the single-word exclamation `"Stop!"` (5 chars, **5.4 CPS**; minimum floor is ~0.83 s for single-word beats). Stretching to 1.5 s is unnecessary and causes overlaps (extending `out` to `00:00:05.680` slams 680 ms into Cue 3; pulling `in` to `00:00:03.600` overlaps Cue 1's `00:00:03.800` and drifts off onset). |
| **Flag 3** | Cues 2 & 3 | **Fix** | Unintended **100 ms overlap** (`00:00:05.100` vs. `00:00:05.000`) between consecutive single-speaker cues is a genuine defect. Resolve flush at **0 ms gap** per the platform spec—verify the exact voice boundary on the waveform: **Option A (keeps Cue 3 onset):** trim Cue 2 `out` to `00:00:05.000` (Cue 2 becomes `0.82 s` / **6.1 CPS**, 10 ms under the 0.83 s starting floor). **Option B (preserves Cue 2 hold):** move Cue 3 `in` to `00:00:05.100` (Cue 2 stays `0.92 s` / **5.4 CPS**; Cue 3 becomes `2.70 s` / **14.1 CPS** with `2400 V`, a 2.4–3 f shift). |
| **Flag 4** | Cue 4 | **Fix** | `00:00:08,500 --> 00:00:11,200` uses `.srt` comma separators instead of WebVTT dots (`.`), which causes parsers to drop or reject the cue. Change only the commas to dots (`00:00:08.500 --> 00:00:11.200`); keep the cue text and timing intact (`2.70 s`, 35 chars, **13.0 CPS**). |
| **Flag 5** | Cue 5 | **Modify** | Real concern (elevated speed on a safety mandate, plus unflagged 51 CPL width), paired with an **invalid fix**. Do **not** paraphrase—verbatim regulatory mandates prohibit paraphrasing, and `"Everyone leave bay first."` drops protected safety terms (`"personnel"`, `"gate"`, `"sluice release"`). Also note the linter overstated CPS: `51 chars / 2.70 s =` **18.9 CPS** (`50 chars` newline-excluded = **18.5 CPS**), not 20.4 CPS—within the 17–20 CPS general ceiling, though above the 13–16 CPS technical/safety band. Keep wording verbatim, wrap to 2 grammatical lines (`All personnel clear gate bay` / `before sluice release.`), and only reclaim timing room if the audio waveform allows (e.g., `11.200` lead-in drops to 18.2/17.9 CPS; shifting the Cue 5/6 boundary to `14.500` gives 15.9/15.6 CPS and 15.2 CPS on Cue 6, only if Cue 6 does not start strictly at `14.000`). Never push Cue 6 far past speech onset; otherwise record an editorial/regulatory CPS waiver at 18.9 CPS. |
| **Flag 6** | Cues 5 & 6 | **Reject** | False positive. A ~2-frame gap (~67–83 ms) is only the default starting rule; this platform explicitly requires flush **0 ms** zero-gap chaining. Cues 5 and 6 touch cleanly at `00:00:14.000` with zero overlap. Leave untouched. |

---

### Side-by-side audit summary

| Cue | Original timestamps | Updated timestamps | Duration | Chars / CPL | CPS | Status / note |
|---|---|---|---|---|---|---|
| 1 | `00:00:01.000 --> 00:00:03.800 line:10%` | Unchanged | 2.80 s | 36 / 36 | 12.9 | Clean (Flag 1 rejected) |
| 2 | `00:00:04.180 --> 00:00:05.100` | `00:00:04.180 --> 00:00:05.000` *(Opt. A)* | 0.92 → 0.82 s | 5 / 5 | 5.4 → 6.1 | Flag 2 rejected; Flag 3 overlap trimmed flush |
| 3 | `00:00:05.000 --> 00:00:07.800` | Unchanged *(Opt. B: `00:00:05.100`)* | 2.80 s *(2.70 s)* | 37 → 38 / 38 | 13.2 → 13.6 *(14.1)* | **Critical fix:** `240 V.` → `2400 V.` |
| 4 | `00:00:08,500 --> 00:00:11,200` | `00:00:08.500 --> 00:00:11.200` | 2.70 s | 35 / 35 | 13.0 | Flag 4 fixed (comma → dot); text untouched |
| 5 | `00:00:11.300 --> 00:00:14.000` | Unchanged *(pending audio check)* | 2.70 s | 50 excl. / 51 incl.; 28 & 22 CPL | 18.5 excl. / 18.9 incl. | Flag 5 modified (verbatim kept, wrapped; log waiver if audio locks `14.000`) |
| 6 | `00:00:14.000 --> 00:00:16.800` | Unchanged | 2.80 s | 35 / 35 | 12.5 | Clean (Flag 6 rejected; flush 0 ms) |

---

### Minimal-diff WebVTT

Applied changes: Cue 2 `out_time` trimmed flush (Option A), Cue 3 `2400 V.` fixed, Cue 4 separator dots fixed, Cue 5 wrapped verbatim. Clean cues (1, 6, and Cue 4 text) are untouched; add `line:10%` to Cues 2–6 only if the player CSS does not already clear the bottom 15% telemetry bar.

```vtt
WEBVTT

1
00:00:01.000 --> 00:00:03.800 line:10%
Keep clear of spillway intake gates.

2
00:00:04.180 --> 00:00:05.000
Stop!

3
00:00:05.000 --> 00:00:07.800
Check lockout voltage on panel 2400 V.

4
00:00:08.500 --> 00:00:11.200
Verify beacon light before opening.

5
00:00:11.300 --> 00:00:14.000
All personnel clear gate bay
before sluice release.

6
00:00:14.000 --> 00:00:16.800
Report gate lock status to control.
```

**Checks before delivery:** confirm `00:00:05.000` vs. `00:00:05.100` on the audio track for Cue 2/3, confirm whether Cue 5/6 audio allows shifting `00:00:14.000` slightly right (otherwise attach the verbatim CPS waiver), and confirm whether player CSS clears the bottom 15% telemetry bar for Cues 2–6.
