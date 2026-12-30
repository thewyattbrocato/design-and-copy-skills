**Assumptions & snapping rule (24 fps):** 1 frame ≈ 42 ms, 2-frame minimum cut buffer = 83 ms (`cut - 00:00:00,083`), closed 16:9 landscape `.srt` (42 CPL max; instructional pace 13–16 CPS). Cues ending just past or within ~0.5 s before a cut snap to `cut - 2f`; cues starting within ~1–6 frames (≤ ~250 ms) after a cut snap onto `cut`; speech genuinely spanning a cut (≥ 0.5 s on both sides) stays intact across it. Dialogue wording is unchanged verbatim.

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

| Cue | Original | Updated | Final dur. | Chars / CPS | Gap to next | Rule applied |
|---|---|---|---|---|---|---|
| 1 | `00:00:01,100 --> 00:00:04,125` | `00:00:01,100 --> 00:00:03,917` | 2.817 s | 33 / 11.71 | 83 ms (2f) | Out pulled to `Cut A - 2f` (-208 ms, inside post-3.9 s silence); clears 125 ms straddle and 42 ms overlap with Cue 2 |
| 2 | `00:00:04,083 --> 00:00:08,375` | `00:00:04,000 --> 00:00:08,417` | 4.417 s | 39 / 8.83 | 83 ms (2f) | In snapped onto `Cut A` (-83 ms / 2f); out snapped to `Cut B - 2f` (+42 ms / 1f) to close the 3f pre-cut gap cleanly |
| 3 | `00:00:08,625 --> 00:00:14,500` | `00:00:08,500 --> 00:00:14,500` | 6.000 s | 54 (55 w/ newline) / 9.00–9.17 | 100 ms (~2.4f) | In snapped onto `Cut B` (-125 ms / 3f); kept unsplit across `Cut C` (4.700 s before, 1.300 s after); wrapped before `from` (20 / 34 CPL) |
| 4 | `00:00:14,600 --> 00:00:17,850` | `00:00:14,600 --> 00:00:17,917` | 3.317 s | 37 / 11.15 | — | Out snapped to `Cut D - 2f` (+67 ms / ~1.6f) to close the 150 ms (~3.6f) pre-cut gap cleanly; in unchanged |

### Notes
- **Checks:** Sequential numbering, comma millisecond separators, zero overlaps, all durations 2.817–6.000 s (within 0.85–6.0 s), all CPS 8.83–11.71 (headroom below 13–16 CPS under both newline-excluded and newline-included counts), and all lines ≤ 42 CPL (Cue 3 wrapped from 55 chars to 20 / 34 at the preposition `from` with wording unchanged).
- **Pre-cut buffer option (Cues 2 & 4):** Both original out-times (`00:00:08,375` = -125 ms before Cut B; `00:00:17,850` = -150 ms before Cut D) already met the 83 ms minimum buffer; extending to `-2f` (`08,417` / `17,917`) removes the small trailing gaps for uniform 2-frame cut snapping, though holding the original outs is also compliant if you prefer fewer edits.
- **Cut C split option (Cue 3):** Kept unsplit because both sides hold well over 0.5 s (4.700 s before Cut C, 1.300 s after) and no word-level onset is given for Cut C. Only if the audio confirms `"without thinning."` begins right on Cut C, it could split as `08,500 --> 13,117` (`Lift the wall evenly from base to rim`, 37 chars / 8.01 CPS) and `13,200 --> 14,500` (`without thinning.`, 17 chars / 13.08 CPS).
