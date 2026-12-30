**One line is wrong: the website version fails too, so don't export it as is.** Its peak is -3.0 + 3.5 = **+0.5 dBTP**, not -6.5 (that's the TV figure). The limit is -1.0, so it's 1.5 dB over.

| Version | Target (LUFS) | Gain | Resulting peak (dBTP) | Result |
|---|---|---|---|---|
| TV | -23 | -3.5 dB | -6.5 | **Pass**, export as is |
| Website | -16 | +3.5 dB | **+0.5** | **Fail**, 1.5 dB over |
| Social | -14 | +5.5 dB | +2.5 | **Fail**, 3.5 dB over |

Your targets and gain figures are all correct, as are the TV and social results.

**What the problem is:** turning the whole mix up makes it louder on average (LUFS), but it also pushes the sharpest moments (the peak) up by the same amount. Past the limit, they can distort.

**What to do**
- **TV:** export now.
- **Website and social:** ask for a "true peak limiter" set to a -1.0 dBTP ceiling, applied after the gain. It turns down only the sharpest moments. Then measure both loudness and peak again, because limiting can pull the loudness slightly below target, and listen through. Social needs more limiting, so check it closely for a squashed or harsh sound.
- **If nobody can do that:** a gain of +2.0 dB is the most you can apply without going over. That gives -17.5 LUFS, which is 1.5 LU under the website target and 3.5 LU under social. Only do this if whoever receives the files accepts quieter versions.

If your mixer is back this Thursday, that's tomorrow, so if the deadline allows, I'd have them do the website and social versions.
