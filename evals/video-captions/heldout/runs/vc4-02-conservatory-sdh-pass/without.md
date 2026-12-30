```webvtt
WEBVTT

1
00:00:00.000 --> 00:00:03.500 line:0
[distant cello tuning softly]

2
00:00:01.000 --> 00:00:03.800
These tree ferns survived three winters.

3
00:00:06.200 --> 00:00:09.800
[Leo, sarcastically] Oh, this muggy heat
is wonderful for my sheet music.

4
00:00:10.000 --> 00:00:15.500
[warm acoustic flute playing]
♪ Green leaves wake the rain ♪

5
00:00:16.000 --> 00:00:17.200
[vent motor clunks shut]

6
00:00:17.200 --> 00:00:18.200
[sudden hush]

7
00:00:18.200 --> 00:00:21.500
Keep the north vents cracked until dusk.
```

### What was included vs skipped

**Included**
- **0.0–3.5 s — `[distant cello tuning softly]`**: Unseen off-screen sound that sets the scene and cannot be inferred visually. Positioned with `line:0` (top of frame) so it can run for its full readable duration without colliding visually with Clara's speech cue at `00:00:01.000`. (The source name *rehearsal gallery* was condensed to *distant* to stay concise.)
- **6.2–9.8 s — `[Leo, sarcastically]`**: Leo is off-camera and his line reads positively without vocal tone, so both speaker ID and sarcastic tone are essential. Original text is line-wrapped at 40/32 characters to stay within two lines per cue and 20 chars/sec (`behind glass` was omitted to keep the cue readable at speed).
- **10.0–15.5 s — `[warm acoustic flute playing]` + `♪ Green leaves wake the rain ♪`**: Captures mood/instrumentation and preserves the folk lyric verbatim in `♪ ... ♪` notation.
- **16.0–18.2 s — `[vent motor clunks shut]` then `[sudden hush]`**: Key mechanical sound and abrupt silence contrast that lead directly into the final line about the north vents. Split at `00:00:17.200` so the hush hits on time while keeping both cues readable (24 chars / 1.2 s and 13 chars / 1.0 s).

**Skipped**
- **Cue 1 speaker label (Clara)**: Omitted because Clara is visibly on camera speaking. (Add `[Clara]` if her face is obscured or a name introduction is needed.)
- **4.0–6.0 s — hand sprayer misting**: Omitted because the action is visibly shown on camera without plot-critical off-screen sound. (Could optionally be added during the pause as `[hand sprayer misting]` under a fuller ambient-foley house style.)
- **18.0–22.0 s — walking across gravel**: Omitted because the footsteps are visibly shown in close-up and would clutter concurrent dialogue.
- **Cue 3 speaker label (`18.2–21.5 s`)**: Omitted because the audio notes do not identify who speaks this line.

Original spoken words, punctuation, and speech cue timestamps (`00:00:01.000–00:00:03.800`, `00:00:06.200–00:00:09.800`, `00:00:18.200–00:00:21.500`) are unchanged. Note that cues were renumbered sequentially `1`–`7`; if a target player rejects overlapping timestamps even with `line:0`, move cue 1 inside a shorter `00:00:00.000 --> 00:00:01.000` window (at a tighter reading speed).
