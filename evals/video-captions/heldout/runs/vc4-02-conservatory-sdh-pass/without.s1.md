```vtt
WEBVTT

1
00:00:00.000 --> 00:00:03.500 line:0
[distant cello tuning softly]

2
00:00:01.000 --> 00:00:03.800
CLARA: These tree ferns
survived three winters.

3
00:00:06.200 --> 00:00:09.800
LEO: [sarcastic] Oh, this muggy heat
is wonderful for my sheet music.

4
00:00:10.000 --> 00:00:15.500
[warm acoustic flute playing]
♪ Green leaves wake the rain ♪

5
00:00:16.000 --> 00:00:17.200
[vent motor clunks shut]

6
00:00:17.200 --> 00:00:18.100
[sudden hush]

7
00:00:18.200 --> 00:00:21.500
Keep the north vents cracked until dusk.
```

### Included vs. skipped

**Included**
- **0.0–3.5 s (`[distant cello tuning softly]`):** Unseen, off-screen sound setting atmosphere. Placed at `line:0` so it keeps its true duration without colliding with or shortening Cue 2 (and gives a 1.0 s head start before dialogue enters). Left out "rehearsal gallery" because that source detail isn't audible on its own. *(If your player ignores WebVTT `line:` positioning, replace it with a shorter non-overlapping cue at `00:00:00.000 --> 00:00:01.000` such as `[cello tuning]`.)*
- **Original Cue 1 (`CLARA:`):** Introduces the speaker consistently ahead of Leo's off-camera line (and distinguishes her from the overlapping cello cue). Omitted her title ("Botanist") to keep reading speed comfortable (~16.8 cps across two 23-character lines).
- **Original Cue 2 (`LEO: [sarcastic]`):** Essential both because Leo is off-camera and because the words read literally positive without a tone cue. Omitted "behind glass" and "off-camera" to stay within 2 lines and under 20 cps (~19.2 cps).
- **10.0–15.5 s (flute + lyric):** Captures both the simultaneous instrumental cue and the audible folk lyric using `♪` markers, with no trailing period per standard lyric style (~10.9 cps).
- **16.0–17.2 s & 17.2–18.1 s (`[vent motor clunks shut]` → `[sudden hush]`):** Important environmental transition and dramatic silence before the final line. Split into two timed cues so `[sudden hush]` lands after the clunk rather than while the motor is still closing, extending the hush to `18.100` for readability (0.9 s, leaving a 0.1 s gap before speech). Trimmed "heavy greenhouse" to stay at 20 cps for the 1.2 s motor cue.

**Skipped / omitted**
- **4.0–6.0 s (hand sprayer misting):** Skipped because Clara is visibly misting the ferns on camera and the sound adds no unseen or plot-critical detail; leaving the gap empty also gives viewers breathing room before Leo's line. *(Optional low-priority addition: `[sprayer misting]` if your style prefers ambient foley during quiet gaps.)*
- **18.0–22.0 s (walking on gravel):** Skipped because Clara's walk is shown on camera in close-up and overlaps speech (`18.2–21.5 s`), where an extra SFX cue would compete with the dialogue.
- **Speaker label on original Cue 3 (now Cue 7):** Left unattributed because the audio notes do not specify who speaks the line; confirm whether Clara delivers it on camera or Leo speaks it off-camera before adding a label.

All original spoken words, punctuation, and speech cue timestamps (`00:00:01.000–00:00:03.800`, `00:00:06.200–00:00:09.800`, `00:00:18.200–00:00:21.500`) are preserved unchanged, with sequential cue IDs `1`–`7`.
