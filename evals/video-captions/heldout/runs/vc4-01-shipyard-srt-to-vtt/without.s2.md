```webvtt
WEBVTT

1
00:00:00.200 --> 00:00:03.400
<v Priya>Plate four's root pass
held clean under ultrasound.</v>

2
00:00:03.480 --> 00:00:06.900
<v Priya>Check seam gaps stay
&lt; 2.5 mm before tacking.</v>

3
00:00:07.000 --> 00:00:09.200
<v Tariq><i>Move the gantry lamp west two feet.</i></v>

4
00:00:09.280 --> 00:00:10.130
<v Priya>Got it.</v>

5
00:00:10.200 --> 00:00:13.150
<v Priya>Switch Bay 3's shielding blend
to 40-lb cylinders</v>

6
00:00:13.220 --> 00:00:15.060
<v Priya>right at afternoon shift start.</v>

7
00:00:15.130 --> 00:00:19.210
<v Priya>Welders log amperage and preheat
every joint before leaving drydock.</v>

8
00:00:19.280 --> 00:00:21.000
<v Priya>Don't skip the cooling check.</v>
```

### Verification Table

| Cue | Src | Timecode | Dur (s) | Gap (ms) | Line Chars* | Total Chars (0 / 1 / 2 NL) | CPS (0 / 1 / 2 NL) | Speaker |
| --- | --- | --- | ---: | ---: | --- | --- | --- | --- |
| 1 | 1 | `00:00:00.200 --> 00:00:03.400` | 3.200 | — | 22 / 28 | 50 / 51 / 52 | 15.63 / 15.94 / 16.25 | Priya (on-cam) |
| 2 | 2 | `00:00:03.480 --> 00:00:06.900` | 3.420 | 80 | 20 / 24 | 44 / 45 / 46 | 12.87 / 13.16 / 13.45 | Priya (on-cam) |
| 3 | 3 | `00:00:07.000 --> 00:00:09.200` | 2.200 | 100 | 35 | 35 / 35 / 35 | 15.91 / 15.91 / 15.91 | Tariq (off-cam, *italic*) |
| 4 | 4 | `00:00:09.280 --> 00:00:10.130` | 0.850 | 80 | 7 | 7 / 7 / 7 | 8.24 / 8.24 / 8.24 | Priya (on-cam) |
| 5 | 5a | `00:00:10.200 --> 00:00:13.150` | 2.950 | 70 | 30 / 18 | 48 / 49 / 50 | 16.27 / 16.61 / 16.95 | Priya (on-cam) |
| 6 | 5b | `00:00:13.220 --> 00:00:15.060` | 1.840 | 70 | 31 | 31 / 31 / 31 | 16.85 / 16.85 / 16.85 | Priya (on-cam) |
| 7 | 6a | `00:00:15.130 --> 00:00:19.210` | 4.080 | 70 | 32 / 35 | 67 / 68 / 69 | 16.42 / 16.67 / 16.91 | Priya (on-cam) |
| 8 | 6b | `00:00:19.280 --> 00:00:21.000` | 1.720 | 70 | 29 | 29 / 29 / 29 | 16.86 / 16.86 / 16.86 | Priya (on-cam) |

*\*Rendered characters (WebVTT tags stripped, `&lt;` decoded to `<`). Even if counted raw, Cue 2 line 2 is 27 chars (max 14.33 CPS).*

### Key Fixes Applied
- **Format & escaping**: Converted SRT commas to dots, added `WEBVTT` header, and escaped `<` as `&lt;` in Cue 2 (`&lt; 2.5 mm`) while keeping `< 2.5 mm` intact on one line.
- **Speakers & off-camera styling**: Removed inconsistent on-camera `PRIYA:` prefixes, tagged all cues with `<v Priya>` / `<v Tariq>`, and italicized Cue 3 for off-camera speech.
- **Overlap & duration**: Trimmed Cue 3 end (`09.800` → `09.200`) and shifted/extended Cue 4 (`09.700–10.050`, 0.35 s → `09.280–10.130`, 0.85 s) with 80 ms / 70 ms gaps.
- **CPS & line limits**: Original Cues 5 + 6 totaled 215 chars across `10.200–21.000` (10.80 s, ~20.3 CPS after split gaps), so verbatim text could not meet `<= 17.0 CPS` inside 21 s. Split both cues and lightly condensed filler (`forty-pound` → `40-lb`, `right away when the afternoon shift starts` → `right at afternoon shift start`, `leaving the drydock, and remember not to skip` → `leaving drydock.` / `Don't skip`), preserving every plate spec, unit, tolerance, and check.
- **Limits check**: Max line 35/42 chars, max 2 lines/cue, max CPS 16.95/17.0 (including CRLF = 2 chars/newline), min duration 0.850 s, min gap 70 ms, clip end `00:00:21.000`.
