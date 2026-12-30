**Assumptions:** 16:9 landscape closed WebVTT track, 24–30 fps timeline, English reading-speed baselines (17–20 CPS general adult; 13–16 CPS dense technical/instructional/safety; 37–42 CPL), with the stated platform flush zero-gap chaining rule active.

---

### Critical unflagged error (fix immediately)

- **Cue 3 (`00:00:05.000 --> 00:00:07.800`) — Wrong voltage value (`240 V` vs. `2400 V`) [Critical / Life-safety]:** Per the audio note, the engineer says **`2400 V`**, not **`240 V`**. Dropping a zero turns a medium/high-voltage lockout reading into a low-voltage reading (10× error), affecting PPE, arc-flash boundary, and lockout-tagout safety.
  - **Action:** Fix to `Check lockout voltage on panel 2400 V.` (38 chars; keep the engineer's numeral format matching the note, or use `2,400 V` only if house style mandates thousands commas).

*(Additional unflagged checks below.)*

---

### QA Flag Triage

| Flag | Cue(s) | Verdict | Key metric / check | Disposition |
|---|---|---|---|---|
| **Flag 1** | Cue 1 | **Reject** | `line:10%` top-safe lane; 36 chars, 2.80 s, 12.9 CPS | Keep `line:10%`. Moving captions to the bottom would collide with the locked permanent telemetry bar occupying the bottom 15%. *(See unflagged note on Cues 2–6 below.)* |
| **Flag 2** | Cue 2 | **Reject** | 5 chars, **0.92 s** (22–28 frames), **5.4 CPS** | Leave duration alone—0.92 s already clears the ~0.83–0.85 s minimum for a single-word exclamation (`"Stop!"`). Stretching to 1.5 s would either push `out_time` to `00:00:05.680` (widening the Cue 3 overlap to **680 ms**) or pull `in_time` back to `00:00:03.600` (overlapping Cue 1 by **200 ms** and breaking speech onset). |
| **Flag 3** | Cues 2 & 3 | **Fix** | `00:00:05.100` vs. `00:00:05.000` (**100 ms overlap**) | Resolve overlap flush at 0 ms gap (per the platform rule). **Primary patch:** shift Cue 3 `in_time` +100 ms to `00:00:05.100` (keeps Cue 2 at 0.92 s / 5.4 CPS; Cue 3 becomes 2.70 s / 14.1 CPS with `2400 V`). **Alternative if Cue 3 audio is locked at `5.000`:** trim Cue 2 `out_time` to `00:00:05.000` (0.82 s / 6.1 CPS—10 ms below the 0.83 s guideline—keeping Cue 3 at 2.80 s / 13.6 CPS). Confirm against the audio waveform. Do **not** insert a 2-frame gap here, as that would push Cue 2 down to ~0.74–0.75 s and conflict with flush chaining. |
| **Flag 4** | Cue 4 | **Fix** | `,` comma milliseconds (`08,500`, `11,200`); 35 chars, 2.70 s, 13.0 CPS | Replace commas with dots: `00:00:08.500 --> 00:00:11.200`. Commas are `.srt` syntax and make the cue invalid in WebVTT parsers. Leave text untouched. |
| **Flag 5** | Cue 5 | **Modify** | **51 chars**, 2.70 s → **18.9 CPS** single-line (**19.3 CPS** newline-included), *not* 20.4 CPS | **1) Correct the CPS math:** `51 ÷ 2.70 s = 18.9 CPS` (the flag's `20.4 CPS` appears to divide 51 by ~2.5 s). It is *under* a 20 CPS general adult cap, but **over** the 13–16 CPS dense technical/safety ceiling.<br>**2) Reject the paraphrase:** Cue 5 is a **verbatim regulatory mandate**; `"Everyone leave bay first."` is invalid and drops protected terms (`"All personnel"`, `"gate"`, `"before sluice release"`).<br>**3) Escalate/modify:** Keep wording verbatim, log the 18.9 CPS overrun (19.3 CPS wrapped) against the 13–16 CPS safety target, and request either **timing room** (pulling `in_time` to `00:00:11.200` only reaches `18.2 CPS`; hitting 16 CPS needs ~3.2 s) or a **compliance/editorial waiver**. Also wrap the 51-char line cleanly to stay within 37–42 CPL (see below). |
| **Flag 6** | Cues 5 & 6 | **Reject** | `00:00:14.000` / `00:00:14.000` (**0 ms gap**); Cue 6: 35 chars, 2.80 s, 12.5 CPS | Keep flush at 0 ms. Zero-gap chaining is explicitly required by the platform and overrides the default ~2-frame inter-cue gap. Leave Cue 6 untouched. |

---

### Secondary unflagged observations (verify before delivery)

1. **Top-lane placement on Cues 2–6 [Major — verify player styling]:** Cue 1 sets `line:10%` to avoid the permanent bottom 15% telemetry bar, but **Cues 2–6 omit `line:10%`**. Unless the player globally overrides default bottom positioning to clear that bar, add `line:10%` to Cues 2–6 before publish (left unedited below to avoid touching clean cues if player CSS already handles it).
2. **Line length on Cue 5 [Minor/Major — 51 CPL]:** As a single line, `All personnel clear gate bay before sluice release.` (51 chars) exceeds the 16:9 **37–42 CPL** range. Wrapping verbatim before the preposition gives **28 CPL / 22 CPL** (52 chars newline-included → **19.3 CPS**):
   - `All personnel clear gate bay`
   - `before sluice release.`
3. **Consistency check on 0 ms chaining:** Inter-cue gaps remain at `1→2` (380 ms), `3→4` (700 ms), and `4→5` (100 ms). That is fine for natural pauses; only confirm with platform ingest if it literally forbids *any* gap > 0 ms file-wide.

---

### Original vs. updated summary (changed cues only)

| Cue | Original | Updated | Dur (s) | Chars / CPS | Change applied |
|---|---|---|---|---|---|
| **3** | `00:00:05.000 --> 00:00:07.800`<br>`...panel 240 V.` | `00:00:05.100 --> 00:00:07.800`<br>`...panel 2400 V.` | `2.80` → `2.70` | 37 / 13.2 → **38 / 14.1** | +100 ms flush onset shift (overlap fix); critical `240 V` → `2400 V` correction |
| **4** | `00:00:08,500 --> 00:00:11,200` | `00:00:08.500 --> 00:00:11.200` | `2.70` | 35 / 13.0 (unchanged) | WebVTT dot millisecond separators |
| **5** | single line (51 CPL) | 2-line wrap (28 / 22 CPL, verbatim) | `2.70` | 51 / **18.9** (52 / **19.3** w/ `\n`) | Grammatical break before `before`; wording unchanged; waiver/timing-room note logged |

*Cues 1, 2, and 6 are clean and left untouched.*

---

### Corrected WebVTT (minimal diff)

```webvtt
WEBVTT

1
00:00:01.000 --> 00:00:03.800 line:10%
Keep clear of spillway intake gates.

2
00:00:04.180 --> 00:00:05.100
Stop!

3
00:00:05.100 --> 00:00:07.800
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

*(Note: verify audio onset at `00:00:05.000`–`05.100` for Cue 2/3, confirm whether `line:10%` should be propagated to Cues 2–6 to clear the bottom 15% telemetry bar, and obtain sign-off on Cue 5's CPS waiver or extra timing room.)*
