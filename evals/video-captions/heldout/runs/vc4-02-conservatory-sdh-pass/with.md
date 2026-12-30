Assumptions: general adult audience, closed WebVTT for web players, 16:9 landscape (max 2 lines, ≤ 42 CPL, ≤ 20 CPS target with headroom), 24–30 fps timeline (≥ 67–83 ms inter-cue gap).

```vtt
WEBVTT

1
00:00:00.000 --> 00:00:03.500 line:8%
[distant cello tunes softly]

2
00:00:01.000 --> 00:00:03.800
These tree ferns survived three winters.

3
00:00:06.200 --> 00:00:09.500
LEO (off-screen): [sarcastic]
Oh, this muggy heat is wonderful

4
00:00:09.600 --> 00:00:10.650
for my sheet music.

5
00:00:10.750 --> 00:00:15.500
[warm acoustic flute plays]
♪ Green leaves wake the rain ♪

6
00:00:16.000 --> 00:00:18.100
[vent motor clunks shut]
[sudden hush]

7
00:00:18.200 --> 00:00:21.500
Keep the north vents cracked until dusk.
```

### Included vs. skipped

**Included**
- **0.0–3.5 s — `[distant cello tunes softly]` (Cue 1):** Off-screen atmospheric sound from an unseen space; kept concise without naming the unseen gallery. Positioned intentionally at `line:8%` (top-safe band) as a separate simultaneous layer so neither the solo cello opening (0.0–1.0 s) nor Clara's dialogue timing (1.0–3.8 s) is shifted or crammed past 20 CPS. *(If a target player forbids concurrent cues, merge onto Cue 2 and extend its out-time to `00:00:04.800`, trading off the 0.0–1.0 s onset.)*
- **6.2–9.8 s — `LEO (off-screen): [sarcastic]` (Cue 3):** First-time off-camera speaker gets an explicit plain-text off-screen label (not italics alone) plus `[sarcastic]` because the tone reverses the literal meaning of the line.
- **10.0–15.5 s — `[warm acoustic flute plays]` + `♪ Green leaves wake the rain ♪` (Cue 5):** Music instrumentation is described separately from the sung lyric in `♪ ... ♪` markers (no title/artist credit added since none was supplied).
- **16.0–17.2 s — `[vent motor clunks shut]` / `[sudden hush]` (Cue 6):** Cause-and-effect/mood-shift cue that sets up the next line about vents; `"heavy"` and `"greenhouse"` were trimmed so reading speed stays comfortably below 20 CPS. Held into the hush until `18.100` (100 ms before Cue 7).

**Skipped (and why)**
- **Clara on-camera speaker label (Cue 2):** Left unlabeled because she is an established solo visible speaker; adding `CLARA:` would push the line from 40 to 47 characters and force an unnecessary wrap.
- **4.0–6.0 s — Hand sprayer misting ferns:** Plainly visible on camera with no added off-screen or plot meaning.
- **18.0–22.0 s — Clara walking across gravel:** Routine footsteps shown in close-up on camera with no added meaning.
- **Cue 7 speaker label (`18.2–21.5 s`):** Left unlabeled because the notes do not explicitly assign Cue 3 to a speaker and Clara is the sole visible subject on screen. *Confirm in the cut:* if the close-up frames only her boots on gravel (lips hidden) or another voice speaks, add an explicit off-screen label (e.g., `CLARA (off-screen):`).

### Timing & metrics check

Original speech wording, punctuation, and all three original speech onset timestamps (`01.000`, `06.200`, `18.200`) are preserved verbatim. Only original Cue 2 was split and extended to fit `LEO (off-screen): [sarcastic]` plus verbatim dialogue within 2 lines, ≤ 42 CPL, and < 19 CPS, breaking before the preposition `for`:

| Cue | Original | Updated | Dur | CPL | Chars (excl/incl newline) | CPS (excl/incl) | Note |
|---|---|---|---|---|---|---|---|
| 1 | *(new)* | `00:00:00.000 --> 00:00:03.500` | 3.50 s | 28 | 28 / 28 | 8.0 / 8.0 | Top-safe `line:8%` layer |
| 2 | `00:00:01.000 --> 00:00:03.800` | unchanged | 2.80 s | 40 | 40 / 40 | 14.3 / 14.3 | Exact original; concurrent w/ Cue 1 |
| 3 | `00:00:06.200 --> 00:00:09.800` | `00:00:06.200 --> 00:00:09.500` | 3.30 s | 32 | 61 / 62 | 18.5 / 18.8 | Split pt. 1; onset preserved |
| 4 | *(split from orig. 2)* | `00:00:09.600 --> 00:00:10.650` | 1.05 s | 19 | 19 / 19 | 18.1 / 18.1 | Split pt. 2; +0.85 s trailing hold, 100 ms gap |
| 5 | *(new; audio 10.0–15.5 s)* | `00:00:10.750 --> 00:00:15.500` | 4.75 s | 30 | 57 / 58 | 12.0 / 12.2 | Onset shifted +0.75 s to avoid Cue 4 collision |
| 6 | *(new; audio 16.0–17.2 s)* | `00:00:16.000 --> 00:00:18.100` | 2.10 s | 24 | 37 / 38 | 17.6 / 18.1 | Held through hush, 100 ms gap |
| 7 | `00:00:18.200 --> 00:00:21.500` | unchanged | 3.30 s | 40 | 40 / 40 | 12.1 / 12.1 | Exact original |

*Note: All sequential cues keep ≥ 100 ms gaps (≥ 2 frames at 24/30 fps), dot millisecond separators, valid `WEBVTT` header, sequential numbering, and no unescaped `<`, `>`, or `&` characters.*
