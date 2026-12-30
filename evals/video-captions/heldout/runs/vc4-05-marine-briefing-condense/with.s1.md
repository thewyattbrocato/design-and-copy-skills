Assuming closed WebVTT for a 16:9 web player (with the 0.100 s inter-cue gaps kept unchanged and literal `<` escaped as `&lt;` so it does not open a WebVTT cue tag).

### Valid WebVTT

```vtt
WEBVTT

1
00:00:00.000 --> 00:00:03.500
In the channel,
stay strictly under 8.5 knots.

2
00:00:03.600 --> 00:00:07.600
Fog visibility &lt; 400 meters:
do not overtake barges.

3
00:00:07.700 --> 00:00:11.200
Monitor VHF Channel 14
before entering Lock 2.

4
00:00:11.300 --> 00:00:15.300
Never cross red buoys
without Traffic Control clearance.
```

### Cue-by-Cue CPS Verification

| Cue | Timestamp (Duration) | Orig. Chars / CPS | Line Lengths (CPL, max 42) | Chars (Excl. `\n`) / CPS | Chars (Incl. `\n`) / CPS | Status |
|---|---|---|---|---|---|---|
| 1 | `00:00:00.000 --> 00:00:03.500` (3.5 s) | 89 / 25.43 | 15 / 30 | 45 / **12.86** | 46 / **13.14** | Pass (0.86 headroom) |
| 2 | `00:00:03.600 --> 00:00:07.600` (4.0 s) | 84 / 21.00 | 28 (31 raw) / 23 | 51 / **12.75** (54 raw / 13.50) | 52 / **13.00** (55 raw / 13.75) | Pass (1.00 vis. headroom; raw `<= 13.75`) |
| 3 | `00:00:07.700 --> 00:00:11.200` (3.5 s) | 69 / 19.71 | 22 / 23 | 45 / **12.86** | 46 / **13.14** | Pass (0.86 headroom) |
| 4 | `00:00:11.300 --> 00:00:15.300` (4.0 s) | 92 / 23.00 | 21 / 34 | 55 / **13.75** | 56 / **14.00** | Pass (at cap, 0.00 incl. `\n` headroom) |

### Key Compliance Notes

- **WebVTT escaping:** Cue 2 escapes `<` as `&lt;`; rendered counts treat `&lt;` as 1 visible character (`<`), and raw source counts (treating `&lt;` as 4 chars) still stay under 14.0 CPS (`13.50` excl. `\n`, `13.75` incl. `\n`).
- **Timing & gaps:** All four original spoken windows are unchanged (durations 3.5–4.0 s; 100 ms inter-cue gaps, no overlaps).
- **Protected facts & negations:** Preserves `strictly under 8.5 knots` (and `channel`), `fog` + `visibility < 400 meters` + `do not overtake barges`, `VHF Channel 14` + `Lock 2`, and `Never` + `without` + `Traffic Control` + `clearance`.
- **Cue 4 trade-off:** `the red fairway buoy line` is tightened to `red buoys` to stay at or below 14.0 CPS under both counters without dropping `Never`, `without`, `Traffic Control`, or `clearance` (exact 56-character budget incl. `\n`, leaving no extra headroom).
