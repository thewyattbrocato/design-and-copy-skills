Assumptions: general adult audience, closed WebVTT for web/player playback, 16:9 landscape (≤ 42 CPL, ≤ 2 lines, ≤ 20 CPS with ~0.8 CPS headroom), 24 fps timeline (2-frame gap ≈ 83 ms).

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
00:00:08.833 --> 00:00:10.500
is wonderful for my sheet music.

5
00:00:10.583 --> 00:00:15.500
[warm acoustic flute plays]
♪ Green leaves wake the rain ♪

6
00:00:16.000 --> 00:00:18.117
[vent motor clunks shut]
[sudden hush]

7
00:00:18.200 --> 00:00:21.500
Keep the north vents cracked until dusk.
```

### Timing changes & pacing check

| Cue | Original | Updated | Duration | Chars (excl./incl. `\n`) | CPS | Note |
|---|---|---|---|---|---|---|
| 1 | — | `00:00:00.000 --> 00:00:03.500` (`line:8%`) | 3.500 s | 28 | 8.0 | Top-safe lane so cello stays synced without shifting Cue 2's onset or exceeding 20 CPS |
| 2 | `1` `00:00:01.000 --> 00:00:03.800` | `00:00:01.000 --> 00:00:03.800` | 2.800 s | 40 | 14.3 | Unchanged verbatim |
| 3 | `2` `00:00:06.200 --> 00:00:09.800` | `00:00:06.200 --> 00:00:08.750` | 2.550 s | 48 / 49 | 18.8 / 19.2 | Split verbatim at subject/predicate boundary; keeps 2-line max & `00:00:06.200` onset |
| 4 | *(cont. of original `2`)* | `00:00:08.833 --> 00:00:10.500` | 1.667 s | 32 | 19.2 | 83 ms gap; extended +0.700 s past `9.800` so speaker/tone tags stay ≤ 19.2 CPS |
| 5 | — | `00:00:10.583 --> 00:00:15.500` | 4.917 s | 57 / 58 | 11.6 / 11.8 | Shifted +0.583 s after `10.000` (83 ms gap after Cue 4) |
| 6 | — | `00:00:16.000 --> 00:00:18.117` | 2.117 s | 37 / 38 | 17.5 / 18.0 | Extended into the trailing hush to stay ≤ 18.0 CPS (83 ms gap before Cue 7) |
| 7 | `3` `00:00:18.200 --> 00:00:21.500` | `00:00:18.200 --> 00:00:21.500` | 3.300 s | 40 | 12.1 | Unchanged verbatim |

*(If your target player requires strictly non-overlapping single-track timestamps, replace Cue 1 with `[cello tunes]` at `00:00:00.000 --> 00:00:00.917` — 13 chars, 14.2 CPS, 83 ms gap before Cue 2 — though it drops `distant` and `softly`.)*

### Included vs. skipped

**Included**
- **0.0–3.5 s — `[distant cello tunes softly]`**: Off-screen/unseen sound setting atmosphere. Avoided naming the "unseen rehearsal gallery" because viewers cannot identify an unseen room from sound alone.
- **6.2–9.8 s — `LEO (off-screen): [sarcastic]`**: Explicit off-screen speaker tag (not italics alone) plus meaning-reversing tone tag `[sarcastic]` (not a vague tag like `[dryly]`). Omitted `"behind glass"` to avoid adding ~13 chars of CPS pressure; add it if your spec wants acoustic muffling noted and allows extra hold.
- **10.0–15.5 s — `[warm acoustic flute plays]` + `♪ Green leaves wake the rain ♪`**: Music instrumentation/mood described separately from the exact sung lyric wrapped in `♪ ... ♪` (no song title/artist added since none was supplied).
- **16.0–17.2 s — `[vent motor clunks shut]` + `[sudden hush]`**: Marks both the mechanical cause (right before the line about north vents) and the abrupt silence; trimmed `"heavy"`/`"greenhouse"` to keep reading speed comfortably under 20 CPS.

**Skipped**
- **4.0–6.0 s — hand sprayer misting fern fronds**: Plainly visible on camera with no added off-screen or tone-changing meaning.
- **18.0–22.0 s — Clara walking across gravel in close-up**: Routine visible footsteps on camera with no off-screen reveal or reaction.
- **Speaker label on Cue 2 (original Cue 1)**: Botanist Clara is the visible solo on-camera speaker, so leaving her unlabeled keeps attribution light and clean.
- **Speaker label on Cue 7 (original Cue 3)**: Left unlabeled because the audio notes do not explicitly confirm the speaker for Cue 3. Confirm against picture: if Clara speaks with lips out of frame during the gravel close-up (or to re-establish her after Leo's off-camera turn and the 8.4 s cutaway), add `CLARA:`.
