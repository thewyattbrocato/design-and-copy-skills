### Fixed `.srt`

```srt
1
00:00:01,100 --> 00:00:03,917
Center the stoneware clay slowly.

2
00:00:04,083 --> 00:00:08,375
Keep both elbows tucked into your ribs.

3
00:00:08,625 --> 00:00:13,117
Lift the wall evenly from base to rim

4
00:00:13,283 --> 00:00:14,500
without thinning.

5
00:00:14,600 --> 00:00:17,850
Trim the foot ring once leather-hard.
```

### Original vs. Updated Timing

| Orig → New | Original (`in --> out`) | Updated (`in --> out`) | Duration | Cut Buffer | Change |
| --- | --- | --- | --- | --- | --- |
| 1 → 1 | `00:00:01,100 --> 00:00:04,125` | `00:00:01,100 --> 00:00:03,917` | 2.817 s | −83 ms at Cut A | Out trimmed −208 ms; clears Cut A overhang and 42 ms Cue 2 overlap (gap: 166 ms) |
| 2 → 2 | `00:00:04,083 --> 00:00:08,375` | `00:00:04,083 --> 00:00:08,375` | 4.292 s | +83 ms at Cut A / −125 ms at Cut B | Unchanged; already meets 83 ms buffer on both cuts |
| 3 → 3 | `00:00:08,625 --> 00:00:14,500` | `00:00:08,625 --> 00:00:13,117` | 4.492 s | +125 ms at Cut B / −83 ms at Cut C | Split at Cut C (`Lift the wall evenly from base to rim`) |
| 3 → 4 | *(cont. of Cue 3)* | `00:00:13,283 --> 00:00:14,500` | 1.217 s | +83 ms at Cut C | Split at Cut C (`without thinning.`); 166 ms gap from Cue 3, 100 ms before Cue 5 |
| 4 → 5 | `00:00:14,600 --> 00:00:17,850` | `00:00:14,600 --> 00:00:17,850` | 3.250 s | −150 ms at Cut D | Renumbered only; already meets 83 ms buffer |

### Notes
- **Validation:** Zero overlaps (gaps: 166 ms, 250 ms, 166 ms, 100 ms), all durations ≥ 0.85 s (minimum 1.217 s), wording 100% verbatim, reading speeds 8.2–14.0 CPS, and every cut clears ≥ 83 ms.
- **Cut C split:** Because exact word timestamps aren't provided, check the audio onset of `"without"` at Cut C (`00:00:13,200`). If your house style prefers letting continuous mid-clause speech ride across a cut rather than splitting it, keep original Cue 3 unsplit as `00:00:08,625 --> 00:00:14,500` (4.575 s before / 1.300 s after) and leave Cue 4 numbered `4`.
- **Precision edge cases:** The 83 ms buffer matches your prompt's rounding (`4,000 + 83 = 4,083`). If an automated QC enforces strictly ≥ 83.33 ms (`2/24 s`), nudge the 83 ms edges by 1 ms (`03,916`, `04,084`, `13,116`, `13,284`); if quantizing around non-frame-aligned Cut C (`13,200 = 316.8 f`), snap to `13,083` (frame 314) and `13,292` (frame 319).
- **Unchanged buffers:** Cue 2 out (`−125 ms`), Cue 3 in (`+125 ms`), and Cue 5 out (`−150 ms`) were left alone to preserve audio timing; if you use tight Netflix-style snapping within 0.5 s of a cut, they can optionally tighten to `08,417`, `08,583`, and `17,917`.
