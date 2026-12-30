Assumptions: closed WebVTT sidecar track, 16:9 landscape, 30 fps frame baseline (`>= 67 ms` = 2-frame gap), and no shot-change timecodes supplied.

### Valid WebVTT

```vtt
WEBVTT

1
00:00:00.200 --> 00:00:03.400
Plate 4's root pass
held clean under ultrasound.

2
00:00:03.480 --> 00:00:06.630
Check seam gaps stay &lt; 2.5 mm
before tacking.

3
00:00:06.700 --> 00:00:09.560
[Tariq, off-screen]
Move gantry lamp west 2 ft.

4
00:00:09.630 --> 00:00:10.480
Got it.

5
00:00:10.550 --> 00:00:13.500
Switch Bay 3's shielding blend
to 40-lb cylinders

6
00:00:13.570 --> 00:00:15.060
at afternoon shift start.

7
00:00:15.130 --> 00:00:19.190
Welders log amperage and preheat
every joint before leaving drydock.

8
00:00:19.260 --> 00:00:21.000
Don't skip the cooling check.
```

### Verification table

| New Cue | Source | Original Timestamp | Updated Timestamp | Dur (s) | Gap In (ms) | Line Lengths (CPL) | Chars (excl / `\n` / `\r\n`) | CPS (excl / `\n` / `\r\n`) | Key Fixes |
|---|---|---|---|---:|---:|---|---|---|---|
| 1 | 1 | `00:00:00,200 --> 00:00:03,400` | `00:00:00.200 --> 00:00:03.400` | 3.200 | — | 19 / 28 | 47 / 48 / 49 | 14.69 / 15.00 / 15.31 | Dropped redundant `PRIYA:`; `four's` → `4's`; grammatical 2-line break |
| 2 | 2 | `00:00:03,480 --> 00:00:06,900` | `00:00:03.480 --> 00:00:06.630` | 3.150 | 80 | 29 / 15 (raw 32 / 15) | 44 / 45 / 46 (raw 48) | 13.97 / 14.29 / 14.60 (raw 15.24) | Dropped redundant `PRIYA:`; escaped `<` → `&lt;`; trimmed out −0.27 s for Cue 3 |
| 3 | 3 | `00:00:07,000 --> 00:00:09,800` | `00:00:06.700 --> 00:00:09.560` | 2.860 | 70 | 19 / 27 | 46 / 47 / 48 | 16.08 / 16.43 / 16.78 | Added explicit `[Tariq, off-screen]`; `two feet` → `2 ft.`; trimmed `the`; −0.30 s lead |
| 4 | 4 | `00:00:09,700 --> 00:00:10,050` | `00:00:09.630 --> 00:00:10.480` | 0.850 | 70 | 7 | 7 / 7 / 7 | 8.24 / 8.24 / 8.24 | Cleared −100 ms overlap with Cue 3; extended 0.35 s → 0.85 s min |
| 5 | 5a | `00:00:10,200 --> 00:00:14,100` | `00:00:10.550 --> 00:00:13.500` | 2.950 | 70 | 30 / 18 | 48 / 49 / 50 | 16.27 / 16.61 / 16.95 | Split cue (was 25.13/25.38 CPS, 66 CPL); `forty-pound` → `40-lb` |
| 6 | 5b | `00:00:10,200 --> 00:00:14,100` | `00:00:13.570 --> 00:00:15.060` | 1.490 | 70 | 25 | 25 / 25 / 25 | 16.78 / 16.78 / 16.78 | Tightened `right away when the afternoon shift starts.` → `at afternoon shift start.` |
| 7 | 6a | `00:00:14,200 --> 00:00:20,800` | `00:00:15.130 --> 00:00:19.190` | 4.060 | 70 | 32 / 35 | 67 / 68 / 69 | 16.50 / 16.75 / 16.995 | Split cue (was 17.58 CPS, 116 chars); trimmed `the` before `drydock` |
| 8 | 6b | `00:00:14,200 --> 00:00:20,800` | `00:00:19.260 --> 00:00:21.000` | 1.740 | 70 | 29 | 29 / 29 / 29 | 16.67 / 16.67 / 16.67 | Tightened `and remember not to skip` → `Don't skip` (negation preserved) |

### Summary checks & pacing note

- **Format & limits:** Valid `WEBVTT` header, sequential IDs (`1`–`8`), dot milliseconds, `&lt;` entity escaping, max 2 lines/cue, max **35 CPL** (`<= 42`), min duration **0.850 s**, min gap **70 ms** (`>= 67 ms`), ends cleanly at `00:00:21.000`, and **all CPS `<= 16.995`** even under `\r\n` counting (max **16.78 CPS** under standard `\n` or newline-excluded counting).
- **Specs & speaker IDs:** Priya stays unlabeled (visible solo on-camera); Tariq is explicitly marked `[Tariq, off-screen]` on Cue 3. Numerals are aligned across all cues (`Plate 4's`, `2.5 mm`, `2 ft`, `Bay 3's`, `40-lb`), and all specs, tolerances, and the cooling-check negation remain intact.
- **Tight clip budget:** Original Cues 3–6 total 257 chars in 13.80 s (18.62 CPS before adding Tariq's off-screen label), so fitting inside 21.000 s at `<= 17.0 CPS` required the −0.30 s lead on Cue 3, the +0.93 s drift on Cue 7, and trimming `right away` in Cue 6 (`at afternoon shift start.`). If verbatim `"right away"` urgency must be retained alongside tighter lip sync, the clip needs ~0.5–1.0 s of additional trailing time.
