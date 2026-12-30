```webvtt
WEBVTT

1
00:00:00.000 --> 00:00:03.500
Speed strictly under 8.5 knots
in the channel.

2
00:00:03.600 --> 00:00:07.600
Fog visibility under 400 meters:
don't overtake barges.

3
00:00:07.700 --> 00:00:11.200
Monitor VHF Channel 14
before entering Lock 2.

4
00:00:11.300 --> 00:00:15.300
Never cross red fairway buoy line
without clearance.
```

### Cue-by-Cue CPS Verification

| Cue | Window (Start → End) | Duration (s) | Line Lengths (max ≤ 42) | Chars (excl. `\n`) | CPS (excl. `\n`) | Chars (incl. `\n`) | CPS (incl. `\n`) | Status |
| :--- | :--- | ---: | :--- | ---: | ---: | ---: | ---: | :--- |
| **1** | `00:00:00.000 --> 00:00:03.500` | 3.500 | 30 / 15 (max 30) | 45 | 12.86 | 46 | 13.14 | Pass (≤ 14.0) |
| **2** | `00:00:03.600 --> 00:00:07.600` | 4.000 | 32 / 22 (max 32) | 54 | 13.50 | 55 | 13.75 | Pass (≤ 14.0) |
| **3** | `00:00:07.700 --> 00:00:11.200` | 3.500 | 22 / 23 (max 23) | 45 | 12.86 | 46 | 13.14 | Pass (≤ 14.0) |
| **4** | `00:00:11.300 --> 00:00:15.300` | 4.000 | 33 / 18 (max 33) | 51 | 12.75 | 52 | 13.00 | Pass (≤ 14.0) |

### Verification Notes
- **Preserved details:** Speed (`strictly under 8.5 knots`), visibility distance (`under 400 meters`), channel and lock (`VHF Channel 14`, `Lock 2`), and every negation (`don't`, `Never`, `without`).
- **Cue 2 markup safety:** `<` is written as `under` rather than raw `<` (which is reserved for cue tags in WebVTT). Even under CRLF line endings (2 chars), Cue 2 is `56 / 4.0 = 14.00 CPS`.
- **Cue 4 budget tradeoff:** Over 4.0 s, 14.0 CPS caps the cue at 56 characters including `\n`. Keeping the full hazard name (`red fairway buoy line`), both negations (`Never`, `without`), and `clearance` leaves no room for `from Traffic Control` or `first`, so those words were trimmed (if naming `Control` is preferred over `buoy`, `Never cross red fairway line` / `without Control clearance.` is an alternative at 54 excl. / 55 incl. `\n`, 13.50 / 13.75 CPS).
- **WebVTT validity:** Uses standard `WEBVTT` header, blank line separators, dot-millisecond timestamps (`HH:MM:SS.mmm`), non-overlapping ascending windows, max 2 lines/cue, and no unescaped `<`, `>`, or `&`.
