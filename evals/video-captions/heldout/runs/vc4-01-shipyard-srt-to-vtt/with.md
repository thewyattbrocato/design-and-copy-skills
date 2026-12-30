Assumptions: closed sidecar WebVTT for a 16:9 landscape player on a 30 fps timeline (`>= 67 ms` ≈ 2-frame gap), with no shot-change cut timecodes supplied.

```vtt
WEBVTT

1
00:00:00.200 --> 00:00:03.400
Plate 4's root pass held clean
under ultrasound.

2
00:00:03.480 --> 00:00:06.820
Check seam gaps stay &lt; 2.5 mm
before tacking.

3
00:00:06.900 --> 00:00:09.750
TARIQ (off-screen):
Move gantry lamp west 2 ft.

4
00:00:09.820 --> 00:00:10.680
Got it.

5
00:00:10.750 --> 00:00:14.830
Switch Bay 3's shielding blend
to 40-lb cylinders, afternoon shift.

6
00:00:14.900 --> 00:00:19.050
Welders log amperage and preheat
every joint before leaving drydock.

7
00:00:19.120 --> 00:00:20.950
Do not skip the cooling check.
```

### Verification Table

| Cue | Original SRT | Updated VTT | Dur (s) | Gap In (ms) | Lines / Max CPL | Chars (excl. / `\n` / `\r\n`) | CPS (excl. / `\n` / `\r\n`) | Key Fixes |
|---|---|---|---|---|---|---|---|---|
| 1 | `00:00:00,200 --> 00:00:03,400` | `00:00:00.200 --> 00:00:03.400` | 3.20 | — | 2 / 30 (30, 17) | 47 / 48 / 49 | 14.69 / 15.00 / 15.31 | Dropped redundant on-camera `PRIYA:`; `four's` → `4's`; broke before `under` |
| 2 | `00:00:03,480 --> 00:00:06,900` | `00:00:03.480 --> 00:00:06.820` | 3.34 | 80 | 2 / 29 vis (32 raw) | 44 / 45 / 46 vis (47 / 48 / 49 raw) | 13.17 / 13.47 / 13.77 vis (14.07 / 14.37 / 14.67 raw) | Dropped `PRIYA:`; escaped `<` → `&lt;`; broke before `before`; trimmed `-80 ms` tail |
| 3 | `00:00:07,000 --> 00:00:09,800` | `00:00:06.900 --> 00:00:09.750` | 2.85 | 80 | 2 / 27 (19, 27) | 46 / 47 / 48 | 16.14 / 16.49 / 16.84 | Added `TARIQ (off-screen):`; `two feet` → `2 ft.`; trimmed `the`; `-100 ms` pre-roll & cleared overlap |
| 4 | `00:00:09,700 --> 00:00:10,050` | `00:00:09.820 --> 00:00:10.680` | 0.86 | 70 | 1 / 7 | 7 / 7 / 7 | 8.14 / 8.14 / 8.14 | Removed overlap (`+120 ms` onset); extended `0.35 s` flash → `0.86 s`; unlabeled visible Priya |
| 5 | `00:00:10,200 --> 00:00:14,100` | `00:00:10.750 --> 00:00:14.830` | 4.08 | 70 | 2 / 36 (30, 36) | 66 / 67 / 68 | 16.18 / 16.42 / 16.67 | Standardized `forty-pound` → `40-lb`; tightened `right away when the afternoon shift starts` → `, afternoon shift`; re-timed to fit `<= 17.0` CPS |
| 6 | `00:00:14,200 --> 00:00:20,800` | `00:00:14.900 --> 00:00:19.050` | 4.15 | 70 | 2 / 35 (32, 35) | 67 / 68 / 69 | 16.14 / 16.39 / 16.63 | Split original Cue 6 at clause boundary; trimmed `the` before `drydock` |
| 7 | *(split from Cue 6)* | `00:00:19.120 --> 00:00:20.950` | 1.83 | 70 | 1 / 30 | 30 / 30 / 30 | 16.39 / 16.39 / 16.39 | Cut filler `and remember`; kept explicit negation `Do not skip the cooling check.`; ends `50 ms` before `00:00:21.000` |

**Compliance summary**
- **Syntax & escaping:** Valid `WEBVTT` header, dot `.` millisecond separators, sequential IDs `1`–`7`, literal `<` escaped as `&lt;` in Cue 2.
- **Timing & limits:** Every cue is `0.86–4.15 s` (`>= 0.85 s`), every gap is `70–80 ms` (`>= 67 ms`), max line length is `36` visible chars (`32` raw max on Cue 2, `<= 42`), and every cue is `<= 16.84 CPS` even under 2-char `\r\n` newline counting (and `<= 14.67 CPS` even if counting raw `&lt;` characters).
- **Content & sync note:** All specs, units, names, and negations are preserved (`Plate 4's`, `< 2.5 mm`, `TARIQ (off-screen)`, `west 2 ft.`, `Bay 3's`, `shielding blend`, `40-lb cylinders`, `afternoon shift`, `amperage`, `preheat`, `drydock`, `Do not skip the cooling check.`). Because Cue 3/4 overlapped (`100 ms`), Cue 4 had to expand to `>= 0.85 s`, and Cue 5 originally ran `25.1 CPS`, onsets for Cues 4–6 shift `+120 ms` / `+550 ms` / `+700 ms` (with a `-100 ms` pre-roll on Cue 3) so all cues stay readable within the 21.000 s clip. In Cue 5, `"right away when the afternoon shift starts"` is condensed to `", afternoon shift."` — double-check against audio if you want exact `"start"` emphasis flagged in an editorial pass.
