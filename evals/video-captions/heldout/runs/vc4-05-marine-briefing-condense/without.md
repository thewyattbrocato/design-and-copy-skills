```webvtt
WEBVTT

1
00:00:00.000 --> 00:00:03.500
Stay strictly under 8.5 knots
in the channel.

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
Never cross the red buoy line
without Control clearance.
```

### Cue-by-Cue CPS Verification

Line breaks use LF (`\n`, 1 character). For Cue 2, `<` is escaped as `&lt;` for valid WebVTT (an unescaped `< ` opens a cue tag annotation and hides following text), so both **rendered** and **raw** counts are reported.

| Cue | Time Window | Duration (s) | Line Lengths (max 42) | Chars (excl. `\n`) | CPS (excl. `\n`) | Chars (incl. `\n`) | CPS (incl. `\n`) | Preserved Constraints |
| --- | --- | :---: | :---: | :---: | :---: | :---: | :---: | --- |
| 1 | `00:00:00.000 --> 00:00:03.500` | 3.500 | 29 / 15 | 44 | 12.57 | 45 | 12.86 | Speed limit (`strictly under 8.5 knots`) |
| 2 (rendered) | `00:00:03.600 --> 00:00:07.600` | 4.000 | 28 / 23 | 51 | 12.75 | 52 | 13.00 | Visibility (`< 400 meters`), negation (`do not`) |
| 2 (raw VTT) | `00:00:03.600 --> 00:00:07.600` | 4.000 | 31 / 23 | 54 | 13.50 | 55 | 13.75 | Same (`&lt;` = 4 raw chars vs. 1 rendered) |
| 3 | `00:00:07.700 --> 00:00:11.200` | 3.500 | 22 / 23 | 45 | 12.86 | 46 | 13.14 | Channel (`VHF Channel 14`), `Lock 2` |
| 4 | `00:00:11.300 --> 00:00:15.300` | 4.000 | 29 / 26 | 55 | 13.75 | 56 | 14.00 | Negations (`Never`, `without`), boundary, clearance |

### Condensation Notes
- **Cue 1:** Cut filler (`So basically,`) and briefing-implicit subject (`harbor traffic`), converting `must keep speed` to the imperative `Stay`.
- **Cue 2:** Kept `< 400 meters` via `&lt;` escaping so both rendered (12.75 / 13.00 CPS) and raw (13.50 / 13.75 CPS) remain below 14.0 CPS.
- **Cue 3:** Cut only the filler `At this point in time,`; all operative terms are verbatim.
- **Cue 4:** Cut filler (`And, uh,`), `fairway`, `Traffic`, and redundant `first` to fit both negations, `red buoy line`, and `Control clearance` at 14.00 CPS including `\n` (note: if CRLF `\r\n` is used instead of LF `\n`, Cue 4 would be 57 chars / 14.25 CPS—use LF line endings, or drop `the` for `51 / 52` chars if CRLF is required).

*(Note: I did not run a script to double-check the table because `python3 -c` was blocked by a permission rule, so all character counts and divisions were verified manually.)*
