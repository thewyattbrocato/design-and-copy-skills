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

| Orig. | New | Original Timing | Updated Timing | Duration | Cut Buffer / Gap | Change |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | `00:00:01,100 --> 00:00:04,125` | `00:00:01,100 --> 00:00:03,917` | 2.817 s | −83 ms (2 f) before Cut A; 166 ms to Cue 2 | Pulled out-time back 208 ms (removes 125 ms bleed & 42 ms overlap; keeps speech ending at 3.9 s) |
| 2 | 2 | `00:00:04,083 --> 00:00:08,375` | `00:00:04,083 --> 00:00:08,375` | 4.292 s | +83 ms (2 f) after Cut A; −125 ms (3 f) before Cut B | Unchanged (already ≥ 83 ms buffer) |
| 3 | 3 | `00:00:08,625 --> 00:00:14,500` | `00:00:08,625 --> 00:00:13,117` | 4.492 s | +125 ms (3 f) after Cut B; −83 ms (2 f) before Cut C | Split at Cut C (4.575 s pre-cut minus 83 ms buffer) |
| 3 | 4 | *(second part of Orig. 3)* | `00:00:13,283 --> 00:00:14,500` | 1.217 s | +83 ms (2 f) after Cut C; 100 ms to Cue 5 | Split at Cut C (1.300 s post-cut minus 83 ms buffer) |
| 4 | 5 | `00:00:14,600 --> 00:00:17,850` | `00:00:14,600 --> 00:00:17,850` | 3.250 s | 100 ms after Cue 4; −150 ms (~3.6 f) before Cut D | Renumbered only (already ≥ 83 ms buffer) |

### Notes
- **Cut C split check:** Verify against the audio waveform that `"without thinning."` begins near `00:00:13,283`. If your workflow follows bridge-allowed guidelines (e.g., keeping a single sentence across a shot change when both sides exceed 0.5 s), you can alternatively leave Orig. 3 unsplit as `00:00:08,625 --> 00:00:14,500` (5.875 s) and keep Orig. 4 numbered `4`.
- **Already-compliant boundaries:** Cue 2 start (+83 ms), Cue 2 end (−125 ms), Cue 3 start (+125 ms), and Cue 5 end (−150 ms) already meet or exceed the 83 ms minimum cut buffer and were left unchanged (if you prefer tight exact 2-frame out-points, extend Cue 2 end to `00:00:08,417` and Cue 5 end to `00:00:17,917`).
- **Constraints check:** All cues are ≥ 0.85 s (minimum 1.217 s), zero overlaps, every cut buffer is ≥ 83 ms, and all dialogue wording is preserved verbatim.
