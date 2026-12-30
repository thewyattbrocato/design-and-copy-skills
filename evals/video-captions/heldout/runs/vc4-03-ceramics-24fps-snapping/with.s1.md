**Snapping rule (24 fps, 1 frame ≈ 42 ms, 2-frame buffer = 83 ms, 16:9 closed `.srt`):**
- Ends straddling or within `< 0.5 s` before a cut snap to `cut − 83 ms` (`cut − 2f`).
- Starts within ~1–6 frames (`≤ ~250 ms`) after a cut snap onto `cut`.
- Speech spanning a cut with `≥ 0.5 s` (~12 frames) on both sides stays whole across the cut; wording stays verbatim and wraps only where a single line exceeds 42 CPL.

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

| Cue | Original | Updated | Duration | Chars / CPS | Gap before cue | CPL | Rule applied |
|---:|---|---|---:|---|---:|---|---|
| 1 | `00:00:01,100 --> 00:00:04,125` | `00:00:01,100 --> 00:00:03,917` | 2.817 s | 33 / 11.71 | — | 33 | Out pulled to Cut A `− 2f` (clears +125 ms linger, removes 42 ms overlap with Cue 2; speech ends by ~3.9 s) |
| 2 | `00:00:04,083 --> 00:00:08,375` | `00:00:04,000 --> 00:00:08,417` | 4.417 s | 39 / 8.83 | 83 ms (2f) | 39 | In snapped onto Cut A (from +2f); out snapped to Cut B `− 2f` (from −3f / −125 ms) |
| 3 | `00:00:08,625 --> 00:00:14,500` | `00:00:08,500 --> 00:00:14,500` | 6.000 s | 54 / 9.00 excl. NL (55 / 9.17 incl. NL) | 83 ms (2f) | 20 / 34 | In snapped onto Cut B (from +3f); held across Cut C (4.700 s pre-cut, 1.300 s post-cut); wrapped before `from` |
| 4 | `00:00:14,600 --> 00:00:17,850` | `00:00:14,600 --> 00:00:17,917` | 3.317 s | 37 / 11.15 | 100 ms (~2.4f) | 37 | In unchanged (no cut, ≥ 2f gap); out snapped to Cut D `− 2f` (from −150 ms) |

### Checks & notes
- **Checks passed:** sequential numbering (`1–4`), comma millisecond syntax, zero overlaps, all durations `2.817–6.000 s` (all `≥ 0.85 s` and `≤ 6.0 s`), all cues `≤ 11.71 CPS` (well under 13–16 instructional and 17–20 general ceilings), all lines `≤ 39 CPL` (max 2 lines), dialogue wording verbatim.
- **Minimal-diff option on Cue 2 & Cue 4 outs:** Original outs (`00:00:08,375`, 125 ms before Cut B; `00:00:17,850`, 150 ms before Cut D) already clear the 83 ms minimum buffer if you prefer leaving them untouched (`8.91` and `11.38` CPS respectively) rather than extending to `cut − 2f`.
- **Optional Cut C split for Cue 3:** Kept intact at 6.000 s because no word-level timestamp at `00:00:13,200` was provided. If audio confirms `"without thinning."` begins on Cut C, it can split into `00:00:08,500 --> 00:00:13,117` (`Lift the wall evenly from base to rim`, 37 chars / 8.01 CPS) and `00:00:13,200 --> 00:00:14,500` (`without thinning.`, 17 chars / 13.08 CPS).
