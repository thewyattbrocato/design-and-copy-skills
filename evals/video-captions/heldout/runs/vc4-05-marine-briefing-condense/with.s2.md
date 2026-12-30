Assumptions: closed WebVTT sidecar track, 16:9 landscape player (max 42 CPL, max 2 lines), exact spoken windows kept unchanged (100 ms inter-cue gaps, ≥ 2 frames at 24/30 fps).

```webvtt
WEBVTT

1
00:00:00.000 --> 00:00:03.500
Keep channel speed
strictly under 8.5 knots.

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
Never cross red buoy line
without Traffic Control OK.
```

### Cue-by-Cue CPS Verification

| Cue | Timestamp Window (Gap) | Dur (s) | Orig. Chars / CPS | Line Lengths (CPL ≤ 42) | Chars Excl. `\n` / CPS | Chars Incl. `\n` / CPS | Status (≤ 14.0) |
|---|---|---|---|---|---|---|---|
| 1 | `00:00:00.000 --> 00:00:03.500` (—) | 3.5 | 89 / 25.43 | 18, 25 (max 25) | 43 / **12.29** | 44 / **12.57** | Pass (1.43 headroom) |
| 2 | `00:00:03.600 --> 00:00:07.600` (100 ms) | 4.0 | 84 / 21.00 | 28, 23 visible *(31, 23 raw)* | 51 / **12.75** *(54 / 13.50 raw)* | 52 / **13.00** *(55 / 13.75 raw)* | Pass (1.00 vis / 0.25 raw headroom) |
| 3 | `00:00:07.700 --> 00:00:11.200` (100 ms) | 3.5 | 69 / 19.71 | 22, 23 (max 23) | 45 / **12.86** | 46 / **13.14** | Pass (0.86 headroom) |
| 4 | `00:00:11.300 --> 00:00:15.300` (100 ms) | 4.0 | 92 / 23.00 | 25, 27 (max 27) | 52 / **13.00** | 53 / **13.25** | Pass (0.75 headroom) |

### Verification Notes

- **WebVTT syntax & escaping:** `WEBVTT` header with blank line, dot (`.`) millisecond separators, sequential IDs, zero overlaps, and `<` escaped as `&lt;` in Cue 2 so it renders as `<` instead of opening a cue tag. Cue 2 passes ≤ 14.0 CPS under both rendered visible counts (`&lt;` = 1 char) and raw byte/character counts (`&lt;` = 4 chars).
- **Line breaks & shape:** Broken at natural clause/preposition/punctuation boundaries (`speed` / `strictly under`, after `:`, before `before`, before `without`), keeping `strictly under 8.5 knots`, `400 meters`, `do not overtake`, `VHF Channel 14`, `Lock 2`, `red buoy line`, and `Traffic Control` intact.
- **Preserved facts & tightening:**
  - **Cue 1:** Dropped filler (`So basically,`) and implied subject (`harbor traffic must`); preserved `channel`, `speed`, `strictly under 8.5 knots`.
  - **Cue 2:** Tightened `Whenever fog drops visibility` / `you are required not to` to `Fog visibility < 400 meters:` / `do not`; preserved `< 400 meters` and negation `do not`.
  - **Cue 3:** Removed filler (`At this point in time,`); preserved `VHF Channel 14` and `Lock 2`.
  - **Cue 4:** Dropped filler (`And, uh,`), `the`, redundant `first`, and `fairway`, and tightened `clearance` → `OK` (keeping `red buoy line`, `Traffic Control`, and negations `Never` / `without` intact — the full phrase with `fairway` and `clearance` is 71 chars / 17.75 CPS excl. `\n`, exceeding the 56-char cap for a fixed 4.0 s window).
