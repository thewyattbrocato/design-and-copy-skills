Assumptions: general adult documentary audience, closed WebVTT for 16:9 landscape, 30 fps timeline (`~67 ms` 2-frame gaps), targets of `≤ 20 CPS`, `≤ 42 CPL`, and max 2 lines per cue.

```vtt
WEBVTT

1
00:00:00.000 --> 00:00:03.500 line:8%
[distant cello tunes softly]

2
00:00:01.000 --> 00:00:03.800
These tree ferns survived three winters.

3
00:00:06.200 --> 00:00:08.750
LEO (off-screen): [sarcastic]
Oh, this muggy heat

4
00:00:08.817 --> 00:00:10.500
is wonderful for my sheet music.

5
00:00:10.000 --> 00:00:15.500 line:8%
[warm acoustic flute plays]
♪ Green leaves wake the rain ♪

6
00:00:16.000 --> 00:00:17.233
[vent motor clunks shut]

7
00:00:17.300 --> 00:00:18.133
[sudden hush]

8
00:00:18.200 --> 00:00:21.500
Keep the north vents cracked until dusk.
```

### Included vs. skipped

**Included**
- **`0.0–3.5 s` — `[distant cello tunes softly]` (`line:8%`):** Unseen off-screen sound with distance, instrument, and dynamics. Placed in the top-safe lane so it matches its full duration without colliding visually or shifting Cue 2's `00:00:01.000` speech onset. *(The rehearsal gallery itself is not named since it is unseen.)*
- **`6.2–10.5 s` — `LEO (off-screen): [sarcastic]`:** Explicit off-screen speaker tag (not italics alone) plus `[sarcastic]` because his tone reverses the literal positive wording (avoiding softer tags like `[dryly]`). Original words and punctuation are unchanged, and the `00:00:06.200` onset is preserved. Because 29 tag chars + 52 spoken chars = 81 chars cannot fit in 2 lines `≤ 42 CPL` or `≤ 20 CPS` in 3.6 s, it splits cleanly between subject and predicate and extends `out_time` by `0.7 s`.
- **`10.0–15.5 s` — `[warm acoustic flute plays]` + `♪ Green leaves wake the rain ♪` (`line:8%`):** Instrumentation/mood separated from the sung lyric in `♪ ... ♪` markers (no title/artist invented). Kept in the top-safe lane so music enters cleanly at `10.000` during Cue 4's `0.5 s` trailing hold.
- **`16.0–18.133 s` — `[vent motor clunks shut]` → `[sudden hush]`:** Off-screen/mechanical sound and abrupt drop to silence, split sequentially so `[sudden hush]` appears after the clunk rather than spoiling it early. `heavy` is trimmed so both cues stay under 20 CPS and `≥ 0.833 s`.

**Skipped**
- **Cue 1 speaker label (`1.0–3.8 s`):** Clara is an established, visible solo speaker on camera, so leaving her unlabeled avoids unnecessary clutter. *(If house style requires naming a documentary subject on first appearance, add `CLARA:` and wrap onto 2 lines.)*
- **Hand-sprayer misting (`4.0–6.0 s`):** Plainly visible on-camera action adding no hidden or plot-changing information.
- **Gravel footsteps (`18.0–22.0 s`):** Plainly visible close-up walking on camera with no reaction triggered or off-screen reveal.

**Open question on original Cue 3 (`18.2–21.5 s`):** The audio notes do not identify who speaks `"Keep the north vents cracked until dusk."`, so it is left unlabeled rather than guessing. If Clara speaks with her lips off-frame during the gravel close-up after Leo's off-camera line, add `CLARA (off-screen):` (wrap to 2 lines); if her face is visible on camera, leave unlabeled; if Leo speaks, add `LEO (off-screen):`.

### Timing and reading-speed summary

| Cue | Original | Updated | Dur. | Chars (max CPL) | CPS | Note |
|---|---|---|---|---|---|---|
| 1 | *(new)* | `00:00:00.000 --> 00:00:03.500` (`line:8%`) | 3.500 s | 28 (28) | 8.0 | Unseen cello; top lane avoids shift/collision |
| 2 | `00:00:01.000 --> 00:00:03.800` | `00:00:01.000 --> 00:00:03.800` | 2.800 s | 40 (40) | 14.3 | Unchanged (`0.0–3.8 s` combined: 17.9 CPS; 18.2 w/ newline) |
| 3 | `00:00:06.200 --> 00:00:09.800` | `00:00:06.200 --> 00:00:08.750` | 2.550 s | 48 (29) | 18.8 | Split part 1 (`19.2` w/ newline); onset preserved |
| 4 | *(from orig. 2)* | `00:00:08.817 --> 00:00:10.500` | 1.683 s | 32 (32) | 19.0 | Split part 2; `2f` gap, `+0.7 s` trailing hold |
| 5 | *(new)* | `00:00:10.000 --> 00:00:15.500` (`line:8%`) | 5.500 s | 57 (30) | 10.4 | Music + lyric (`10.5` w/ newline); top lane |
| 6 | *(new)* | `00:00:16.000 --> 00:00:17.233` | 1.233 s | 24 (24) | 19.5 | `+0.033 s` hold for CPS headroom |
| 7 | *(new)* | `00:00:17.300 --> 00:00:18.133` | 0.833 s | 13 (13) | 15.6 | `2f` gap before & after; 25 frames @ 30 fps |
| 8 | `00:00:18.200 --> 00:00:21.500` | `00:00:18.200 --> 00:00:21.500` | 3.300 s | 40 (40) | 12.1 | Unchanged; speaker unspecified |

*(Note: If a downstream player or ingest spec forbids any overlapping timestamps even across separate `line:` lanes, move Cue 1 to a tighter pre-roll before `00:00:00.933` or shorten Cue 4 to end at `00:00:09.933` and accept the resulting higher CPS on that verbatim line.)*
