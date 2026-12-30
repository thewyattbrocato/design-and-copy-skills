Assumptions: closed WebVTT for 16:9 web playback at 30 fps (2-frame gap ≈ 67 ms); `O.S.` denotes off-screen (behind the hull plate).

```webvtt
WEBVTT

1
00:00:00.200 --> 00:00:03.400
Plate 4's root pass
held clean under ultrasound.

2
00:00:03.480 --> 00:00:06.900
Check seam gaps stay &lt; 2.5 mm
before tacking.

3
00:00:07.000 --> 00:00:09.630
TARIQ (O.S.):
Move gantry lamp west 2 ft.

4
00:00:09.700 --> 00:00:14.400
Got it. Switch Bay 3's shielding blend
to 40-lb cylinders at afternoon shift.

5
00:00:14.470 --> 00:00:17.170
Welders log amperage
and preheat every joint

6
00:00:17.240 --> 00:00:21.000
before leaving the drydock,
and don't skip the cooling check.
```

### Verification Table

| Cue (Src) | Original Time | Updated Time | Dur (s) | Gap (ms) | CPL (L1 / L2) | Chars (no `\n` / `\n` / `\r\n`) | CPS (no `\n` / `\n` / `\r\n`) | Key Edits |
|---|---|---|---|---|---|---|---|---|
| 1 (1) | `00:00:00,200 --> 00:00:03,400` | `00:00:00.200 --> 00:00:03.400` | 3.200 | — | 19 / 28 | 47 / 48 / 49 | 14.69 / 15.00 / 15.31 | Dropped on-camera `PRIYA:`; `four's` → `4's`; 2-line subject/predicate break |
| 2 (2) | `00:00:03,480 --> 00:00:06,900` | `00:00:03.480 --> 00:00:06.900` | 3.420 | 80 | 29* / 15 | 44 / 45 / 46* | 12.87 / 13.16 / 13.45* | Dropped on-camera `PRIYA:`; escaped `<` → `&lt;`; broke before `before` |
| 3 (3) | `00:00:07,000 --> 00:00:09,800` | `00:00:07.000 --> 00:00:09.630` | 2.630 | 100 | 13 / 27 | 40 / 41 / 42 | 15.21 / 15.59 / 15.97 | Added `TARIQ (O.S.):`; `two feet` → `2 ft.`; trimmed `the` and pulled out `-170 ms` to clear overlap |
| 4 (4+5) | `00:00:09,700 --> 00:00:10,050` + `00:00:10,200 --> 00:00:14,100` | `00:00:09.700 --> 00:00:14.400` | 4.700 | 70 | 38 / 38 | 76 / 77 / 78 | 16.17 / 16.38 / 16.60 | Merged 0.35 s `Got it.` into Cue 5 (anchored at `09.700`); `forty-pound` → `40-lb`; extended out `+300 ms`; tightened timing clause |
| 5 (6a) | `00:00:14,200 --> 00:00:20,800` | `00:00:14.470 --> 00:00:17.170` | 2.700 | 70 | 20 / 23 | 43 / 44 / 45 | 15.93 / 16.30 / 16.67 | Split 116-char cue into 2 cues; shifted onset `+270 ms`; broke before `and` |
| 6 (6b) | (from 6) | `00:00:17.240 --> 00:00:21.000` | 3.760 | 70 | 27 / 33 | 60 / 61 / 62 | 15.96 / 16.22 / 16.49 | Continued clause after comma; `remember not to skip` → `don't skip`; extended out to clip end `21.000` |

*\*Cue 2 counts show rendered text (`&lt;` displays as `<`). Even counting raw source `&lt;` as 4 chars, Line 1 is 32 chars (≤ 42) and CPS is 13.74 / 14.04 / 14.33 (≤ 17.0).*

### Notes
- **Compliance check:** All cues are valid WebVTT (`.`, `WEBVTT` header, `&lt;` escaped), ≤ 2 lines, ≤ 38 chars/line, 2.63–4.70 s duration (≥ 0.85 s), 70–100 ms gaps (≥ 67 ms), zero overlaps, and ≤ 16.38 CPS with `\n` (≤ 16.67 even under `\r\n`), with consistent digits (`Plate 4's`, `2.5 mm`, `2 ft.`, `Bay 3's`, `40-lb`).
- **Speaker attribution:** On-camera Priya stays unlabeled to preserve CPS headroom; off-camera Tariq uses `TARIQ (O.S.):` (explicit off-screen tag; spelled-out `TARIQ (off-screen):` would hit 17.49+ CPS in 2.63 s without delaying Priya's `09.700` onset).
- **Condensation note:** All specs, tolerances, and negations are intact (`Plate 4's`, `< 2.5 mm`, `west 2 ft.`, `Bay 3's shielding blend`, `40-lb cylinders`, `afternoon shift`, `amperage`, `preheat`, `don't skip the cooling check`). In Cue 4, `right away when the afternoon shift starts` is condensed to `at afternoon shift` to stay within 2 × 42 CPL and ≤ 17.0 CPS without pushing Cue 5 more than +270 ms past `14.200`; if verbatim urgency wording (`right away`) is mandatory, you would need roughly 0.6–0.8 s of extra sync drift on Cue 5.
