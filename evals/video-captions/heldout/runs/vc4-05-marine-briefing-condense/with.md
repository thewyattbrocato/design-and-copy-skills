```vtt
WEBVTT

1
00:00:00.000 --> 00:00:03.500
In the channel,
stay strictly under 8.5 knots.

2
00:00:03.600 --> 00:00:07.600
Fog visibility &lt; 400 meters:
Do not overtake barges.

3
00:00:07.700 --> 00:00:11.200
Monitor VHF Channel 14
before entering Lock 2.

4
00:00:11.300 --> 00:00:15.300
Never cross red buoy line
without Traffic Control OK.
```

### Cue-by-cue CPS verification

| Cue | Time window | Dur. (s) | Orig. chars / CPS | Line lengths (CPL) | Chars (excl. `\n`) | CPS (excl. `\n`) | Chars (incl. `\n`) | CPS (incl. `\n`) | Headroom vs. 14.0 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `00:00:00.000 --> 00:00:03.500` | 3.5 | 89 / 25.43 | 15 / 30 | 45 | **12.86** | 46 | **13.14** | 1.14 / 0.86 CPS |
| 2 | `00:00:03.600 --> 00:00:07.600` | 4.0 | 84 / 21.00 | 28 / 23 *(raw: 31 / 23)* | 51 *(raw: 54)* | **12.75** *(raw: 13.50)* | 52 *(raw: 55)* | **13.00** *(raw: 13.75)* | 1.25 / 1.00 CPS *(raw: 0.50 / 0.25)* |
| 3 | `00:00:07.700 --> 00:00:11.200` | 3.5 | 69 / 19.71 | 22 / 23 | 45 | **12.86** | 46 | **13.14** | 1.14 / 0.86 CPS |
| 4 | `00:00:11.300 --> 00:00:15.300` | 4.0 | 92 / 23.00 | 25 / 27 | 52 | **13.00** | 53 | **13.25** | 1.00 / 0.75 CPS |

### Validation notes

- **WebVTT syntax & escaping:** Starts with `WEBVTT`, uses dot millisecond separators, preserves exact spoken windows with `100 ms` inter-cue gaps (above a 2-frame gap at 24/30 fps), and escapes literal `<` as `&lt;` in Cue 2 so it is not parsed as a WebVTT cue tag. Cue 2 stays below `14.0 CPS` even if a linter counts the raw 4-character `&lt;` entity instead of the rendered `<`.
- **Line width, breaks, and numerals:** Every line is well under 42 CPL (max 30 rendered / 31 raw), breaks at punctuation or clause boundaries without splitting modifiers, prepositions, or number+unit pairs, and keeps numerals consistent (`8.5`, `400`, `14`, `2`). Cues 1, 3, and 4 are bottom-heavy; Cue 2 breaks after the colon to keep the condition and unit intact.
- **Condensation notes:** All speeds, visibility distances, units, channel/lock numbers, and negations (`strictly under`, `Do not`, `Never`, `without`) are preserved. Cue 1 trims `harbor traffic must keep speed` to the imperative `stay` (keeping `in the channel` and `strictly under 8.5 knots`). Cue 3 strips the filler `At this point in time,`. In Cue 4, fitting `Never`, `without`, `red fairway buoy line`, `clearance`, and `Traffic Control` together is mathematically over 56 chars (14.0 CPS for 4.0 s), so `fairway` and `first` are dropped and `clearance` is tightened to `OK` to keep the full proper noun `Traffic Control` unambiguous alongside `Lock 2`.

*(Default assumption: closed WebVTT for a 16:9 adult English training/briefing player. All metrics were verified by hand without running shell commands.)*
