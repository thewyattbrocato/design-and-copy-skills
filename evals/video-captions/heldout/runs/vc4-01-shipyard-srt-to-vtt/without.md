```vtt
WEBVTT

1
00:00:00.200 --> 00:00:03.400
Plate four's root pass
held clean under ultrasound.

2
00:00:03.480 --> 00:00:06.900
Check seam gaps
stay &lt; 2.5 mm before tacking.

3
00:00:07.000 --> 00:00:09.560
<i>TARIQ: Move the gantry lamp
west two feet.</i>

4
00:00:09.630 --> 00:00:10.490
Got it.

5
00:00:10.560 --> 00:00:13.560
Switch Bay 3's shielding blend
to 40-lb cylinders

6
00:00:13.630 --> 00:00:15.190
as afternoon shift starts.

7
00:00:15.260 --> 00:00:19.200
Welders log amperage, preheat
every joint before leaving drydock.

8
00:00:19.270 --> 00:00:21.000
Don't skip the cooling check.
```

### Verification Table

| Cue | Orig. | Timing | Dur. (s) | Gap (ms) | Line chars (vis) | Raw max line | CPS (`\n`=0 / 1 / 2) |
| ---: | :---: | :--- | ---: | ---: | :---: | ---: | :---: |
| 1 | 1 | `00:00:00.200 --> 00:00:03.400` | 3.200 | — | 22 / 28 | 28 | 15.63 / 15.94 / 16.25 |
| 2 | 2 | `00:00:03.480 --> 00:00:06.900` | 3.420 | 80 | 15 / 29 | 32 | 12.87 / 13.16 / 13.45 |
| 3 | 3 | `00:00:07.000 --> 00:00:09.560` | 2.560 | 100 | 27 / 14 | 30 | 16.02 / 16.41 / 16.80 |
| 4 | 4 | `00:00:09.630 --> 00:00:10.490` | 0.860 | 70 | 7 | 7 | 8.14 / 8.14 / 8.14 |
| 5 | 5a | `00:00:10.560 --> 00:00:13.560` | 3.000 | 70 | 30 / 18 | 30 | 16.00 / 16.33 / 16.67 |
| 6 | 5b | `00:00:13.630 --> 00:00:15.190` | 1.560 | 70 | 26 | 26 | 16.67 / 16.67 / 16.67 |
| 7 | 6a | `00:00:15.260 --> 00:00:19.200` | 3.940 | 70 | 29 / 35 | 35 | 16.24 / 16.50 / 16.75 |
| 8 | 6b | `00:00:19.270 --> 00:00:21.000` | 1.730 | 70 | 29 | 29 | 16.76 / 16.76 / 16.76 |

*Visible text excludes `<i>`/`</i>` and counts `&lt;` as rendered `<` (even counting raw `&lt;`, Cue 2 is 14.33 CPS at `\n`=2). All cues pass: valid `WEBVTT` header and dot milliseconds, `<= 42` chars/line (visible and raw), `<= 17.0` CPS under `\n`=0/1/2, duration `>= 0.85 s` (min `0.860 s`), gap `>= 67 ms` (min `70 ms`), within `00:00:21.000`.*

### Key Fixes Applied
- **Escaping & WebVTT syntax**: Added `WEBVTT` header, converted `,` to `.` in timestamps, and escaped `< 2.5 mm` as `&lt; 2.5 mm` in Cue 2.
- **Speaker & off-camera formatting**: Dropped redundant `PRIYA:` prefixes on visible on-camera cues (1–2), and italicized/attributed Tariq's off-camera cue (`<i>TARIQ: ...</i>` in Cue 3).
- **Overlap & min-duration fix**: Ended Cue 3 at `09.560` (removing the 100 ms overlap) and extended Cue 4 from `0.350 s` to `0.860 s` with `70 ms` gaps on both sides.
- **Splitting & lossless condensation**: Original Cues 5–6 totaled 215 chars in ~10.44 s after Cue 4, exceeding the 17.0 CPS budget; split them into Cues 5–8 and trimmed filler only (`forty-pound` → `40-lb`, `right away when the afternoon shift starts` → `as afternoon shift starts`, `leaving the drydock, and remember not to skip` → `leaving drydock.` / `Don't skip`), preserving every plate spec, unit, tolerance, and safety check (`Plate four`, `root pass`, `ultrasound`, `< 2.5 mm`, `two feet`, `Bay 3`, `shielding blend`, `40-lb cylinders`, `afternoon shift`, `amperage`, `preheat every joint`, `drydock`, `cooling check`).
