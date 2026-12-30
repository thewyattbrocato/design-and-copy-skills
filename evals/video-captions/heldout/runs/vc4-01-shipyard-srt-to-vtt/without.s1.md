```webvtt
WEBVTT

1
00:00:00.200 --> 00:00:03.400
<v Priya>Plate 4's root pass
held clean under ultrasound.</v>

2
00:00:03.480 --> 00:00:06.900
<v Priya>Check seam gaps stay &lt; 2.5 mm
before tacking.</v>

3
00:00:07.000 --> 00:00:09.620
<v Tariq><i>Move the gantry lamp west two feet.</i></v>

4
00:00:09.690 --> 00:00:10.550
<v Priya>Got it.</v>

5
00:00:10.620 --> 00:00:14.940
<v Priya>Switch Bay 3 shielding blend
to 40-lb cylinders, afternoon shift start.</v>

6
00:00:15.010 --> 00:00:19.150
<v Priya>Welders log amperage and preheat
every joint before leaving drydock.</v>

7
00:00:19.220 --> 00:00:20.960
<v Priya>Don't skip the cooling check.</v>
```

### Verification Table

| Cue | Speaker | Timecode | Dur (s) | Gap (ms) | Line lengths | CPS (0 / 1 / 2 per `\n`) | Pass |
| ---: | --- | --- | ---: | ---: | --- | --- | :---: |
| 1 | Priya (on) | `00:00:00.200 --> 00:00:03.400` | 3.200 | — | 19 / 28 | 14.69 / 15.00 / 15.31 | Yes |
| 2 | Priya (on) | `00:00:03.480 --> 00:00:06.900` | 3.420 | 80 | 29 / 15 | 12.87 / 13.16 / 13.45 | Yes |
| 3 | Tariq (off, `<i>`) | `00:00:07.000 --> 00:00:09.620` | 2.620 | 100 | 35 | 13.36 / 13.36 / 13.36 | Yes |
| 4 | Priya (on) | `00:00:09.690 --> 00:00:10.550` | 0.860 | 70 | 7 | 8.14 / 8.14 / 8.14 | Yes |
| 5 | Priya (on) | `00:00:10.620 --> 00:00:14.940` | 4.320 | 70 | 28 / 42 | 16.20 / 16.44 / 16.67 | Yes |
| 6 | Priya (on) | `00:00:15.010 --> 00:00:19.150` | 4.140 | 70 | 32 / 35 | 16.18 / 16.43 / 16.67 | Yes |
| 7 | Priya (on) | `00:00:19.220 --> 00:00:20.960` | 1.740 | 70 | 29 | 16.67 / 16.67 / 16.67 | Yes |

**Limits:** max line length 42 (<= 42), max CPS 16.67 under 0 / 1 / 2 chars per newline (<= 17.0), min duration 0.860 s (>= 0.85 s), min gap 70 ms (>= 67 ms), clip end 20.960 s (<= 21.000 s). Character counts measure rendered text (tags excluded, `&lt;` counted as 1 char `<`).

### Key Changes from Rough SRT
- **Format & escaping:** Added `WEBVTT` header, converted `,` to `.` in timestamps, and escaped `<` as `&lt;` in Cue 2 (`&lt; 2.5 mm`) so it parses as text rather than a tag.
- **Speakers & off-camera cue:** Removed the inconsistent `PRIYA:` text prefixes and tagged every cue semantically with `<v Priya>` or `<v Tariq>`. Cue 3 uses `<i>...</i>` inside `<v Tariq>` for off-camera speech behind the hull plate (if your target player ignores `::cue(v)` styling and requires burned-in SDH IDs, `<i>Tariq: Move the gantry lamp west two feet.</i>` also fits on one line at 42 chars / 16.03 CPS).
- **Overlap, short cue & pacing:** Trimmed Cue 3's out-time from `09.800` to `09.620` to clear the overlap with Cue 4, extended Cue 4 from `0.350 s` to `0.860 s`, normalized `Plate four's` / `forty-pound` to `Plate 4's` / `40-lb`, split original Cue 6 into Cues 6–7, and trimmed filler words in original Cues 5–6 (`right away when the`, `the`, `and remember not to`) because the verbatim 215 characters cannot fit the remaining ~10.2 s at <= 17.0 CPS. All specs, tolerances, bay/plate IDs, shift timing, and safety steps are preserved.

*(Note: Verification math was computed manually because the Python shell command was blocked by a local deny rule.)*
