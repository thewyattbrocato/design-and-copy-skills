**Timeline & snapping rule:** 24 fps (1 frame ≈ 42 ms; 2-frame minimum cut buffer = 83 ms). Out-times within < 0.5 s of a cut (or lingering briefly past it) snap to `cut − 2f`; in-times within 1–6 frames (~42–250 ms) after a cut snap onto the cut; cues spanning a cut with ≥ 0.5 s on both sides remain across it. Inter-cue gaps stay ≥ 83 ms with zero overlaps and unchanged dialogue wording.

### Fixed `.srt`

```srt
1
00:00:01,100 --> 00:00:03,917
Center the stoneware clay slowly.

2
00:00:04,000 --> 00:00:08,417
Keep both elbows tucked into your ribs.

3
00:00:08,500 --> 00:00:14,500
Lift the wall evenly
from base to rim without thinning.

4
00:00:14,600 --> 00:00:17,917
Trim the foot ring once leather-hard.
```

### Original vs. updated timing

| Cue | Original | Updated | Duration | Chars / CPS | CPL | Gap after | Rule applied |
|---|---|---|---|---|---|---|---|
| 1 | `00:00:01,100 --> 00:00:04,125` | `00:00:01,100 --> 00:00:03,917` | 2.817 s | 33 / 11.7 | 33 | 83 ms (2f) | Out pulled −208 ms to Cut A − 2f (removes 42 ms overlap with Cue 2; keeps post-speech tail past 3.9 s) |
| 2 | `00:00:04,083 --> 00:00:08,375` | `00:00:04,000 --> 00:00:08,417` | 4.417 s | 39 / 8.8 | 39 | 83 ms (2f) | In snapped −83 ms onto Cut A; out extended +42 ms to Cut B − 2f (chained across Cut B) |
| 3 | `00:00:08,625 --> 00:00:14,500` | `00:00:08,500 --> 00:00:14,500` | 6.000 s | 54 / 9.0 *(55 / 9.2 w/ `\n`)* | 20 / 34 | 100 ms (~2.4f) | In snapped −125 ms (3f) onto Cut B; kept across Cut C (4.700 s before, 1.300 s after); wrapped before `from` (≤ 37 CPL) |
| 4 | `00:00:14,600 --> 00:00:17,850` | `00:00:14,600 --> 00:00:17,917` | 3.317 s | 37 / 11.2 | 37 | — | Out extended +67 ms to Cut D − 2f (clears sub-0.5 s pre-cut gap) |

### Notes
- **Pre-cut ends on Cues 2 & 4:** Both original out-times (`00:00:08,375` = 125 ms / 3f before Cut B; `00:00:17,850` = 150 ms / ~3.6f before Cut D) already met the 83 ms minimum buffer, so leaving them unchanged would also be valid under a minimal-diff pass; they are snapped to `cut − 2f` here to close the sub-0.5 s gaps cleanly.
- **Cue 3 across Cut C:** Kept as one cue because both sides exceed 0.5 s (4.700 s / 1.300 s), total duration sits at the 6.0 s cap, and no word-level onset is given for `without thinning.`. Wrapping to 2 lines keeps wording verbatim while dropping line width from 55 to 20 / 34 chars. If `without thinning.` starts right on Cut C in the audio, you could optionally split it into `00:00:08,500 --> 00:00:13,117` and `00:00:13,200 --> 00:00:14,500` (1.300 s, 13.1 CPS).
- **Cue 2 line width:** At 39 chars it passes 42 CPL streaming specs; add a break before `tucked` if you need a strict 37 CPL ceiling.
- **Verification:** Valid `.srt` syntax (sequential 1–4, comma ms, blank line separators, no header), durations 2.817–6.000 s (all ≥ 0.85 s), CPS 8.8–11.7 (well below 13–16 instructional and 17–20 general adult ceilings), zero overlaps.
