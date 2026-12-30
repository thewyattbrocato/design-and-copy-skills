### Condensed WebVTT

```webvtt
WEBVTT

1
00:00:00.000 --> 00:00:03.500
Stay strictly under 8.5 knots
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
Red buoy line: never cross
without Control clearance.
```

### Cue-by-Cue CPS Verification

| Cue | Time Window | Duration | Line Lengths (Max 42) | Chars (excl. `\n`) | CPS (excl. `\n`) | Chars (incl. `\n`) | CPS (incl. `\n`) | Preserved Facts & Negations |
|---:|---|---:|---|---:|---:|---:|---:|---|
| 1 | `00:00:00.000 --> 00:00:03.500` | 3.5 s | 29 / 15 | 44 | 12.57 | 45 | 12.86 | Strictly under **8.5 knots**, in the channel |
| 2 | `00:00:03.600 --> 00:00:07.600` | 4.0 s | 32 / 22 | 54 | 13.50 | 55 | 13.75 | Fog visibility **under 400 meters**, **don't** overtake barges |
| 3 | `00:00:07.700 --> 00:00:11.200` | 3.5 s | 22 / 23 | 45 | 12.86 | 46 | 13.14 | Monitor **VHF Channel 14**, before entering **Lock 2** |
| 4 | `00:00:11.300 --> 00:00:15.300` | 4.0 s | 26 / 26 | 52 | 13.00 | 53 | 13.25 | Red buoy line, **never** cross **without** Control clearance |

### Notes
- **Valid WebVTT escaping:** In Cue 2, `< 400 meters` is written as `under 400 meters` so there is no unescaped `<` character (which in WebVTT opens a cue tag).
- **Compression choices:** Cue 4 trims `fairway`, `Traffic`, and `first` alongside fillers (`And, uh,`) because keeping `never cross red fairway buoy line without Traffic Control clearance` verbatim requires 71 chars (17.75 CPS, above the 56-char limit for 4.0 s). Both negations (`never`, `without`), the marker color/type (`Red buoy line`), and the required authorization (`Control clearance`) remain intact.
- **Line-ending margin:** Counts above use LF (`\n`, 1 char); even with CRLF (`\r\n`, 2 chars), every cue stays at or below 14.00 CPS (13.14, 14.00, 13.43, and 13.50 CPS).
- **Verification note:** Counts were verified manually character-by-character because running `python3` was blocked by a command permission rule in this session.
