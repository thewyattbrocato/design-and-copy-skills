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

| Orig → New | Original Timecode (Dur.) | Updated Timecode (Dur.) | Cut Buffer / Action |
| :--- | :--- | :--- | :--- |
| 1 → 1 | `00:00:01,100 --> 00:00:04,125` (3.025 s) | `00:00:01,100 --> 00:00:03,917` (2.817 s) | Cut A −83 ms (2 f); trims 208 ms, clears 125 ms overhang & 42 ms overlap with Cue 2 (speech ends by 3.9 s) |
| 2 → 2 | `00:00:04,083 --> 00:00:08,375` (4.292 s) | `00:00:04,083 --> 00:00:08,375` (4.292 s) | Unchanged; Cut A +83 ms (2 f), Cut B −125 ms (3 f) |
| 3 → 3 | `00:00:08,625 --> 00:00:14,500` (5.875 s) | `00:00:08,625 --> 00:00:13,117` (4.492 s) | Split at Cut C (−83 ms, 2 f); Cut B +125 ms (3 f); 8.2 CPS |
| 3 → 4 | *(cont. of orig. Cue 3)* | `00:00:13,283 --> 00:00:14,500` (1.217 s) | Split at Cut C (+83 ms, 2 f); 14.0 CPS; 100 ms gap to Cue 5 |
| 4 → 5 | `00:00:14,600 --> 00:00:17,850` (3.250 s) | `00:00:14,600 --> 00:00:17,850` (3.250 s) | Renumbered only; Cut D −150 ms (~3.6 f) |

### Validation & Notes
- **Constraints met:** All wording preserved verbatim; shortest cue is `1.217 s` (≥ `0.85 s`); zero overlaps (gaps: `166 ms`, `250 ms`, `166 ms`, `100 ms`); every cut buffer is ≥ `83 ms` (`2 frames`).
- **Cue 2 & Cue 5:** Left untouched because their existing gaps (`125 ms` around Cut B, `150 ms` before Cut D) already clear the `83 ms` minimum buffer without needing unnecessary adjustments.
- **Alternative for Cut C:** If audio timing shows *"without"* begins well before `00:00:13,200` and your style guide prefers holding continuous speech across a cut (rather than splitting at Cut C), keep original Cue 3 intact as `00:00:08,625 --> 00:00:14,500` and keep Cue 5 numbered `4`.
