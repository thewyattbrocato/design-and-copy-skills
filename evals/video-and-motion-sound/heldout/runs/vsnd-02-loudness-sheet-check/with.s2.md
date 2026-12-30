**The website line is wrong: it fails, so don't export it as is.** TV and social are right.

| Version | Volume change | Highest peak after change | Verdict |
|---|---|---|---|
| TV | -3.5 dB | -6.5 dBTP | **Pass.** Export as is. |
| Website | +3.5 dB | **+0.5 dBTP** (not -6.5) | **Fail.** 1.5 dB over the limit. |
| Social | +5.5 dB | +2.5 dBTP | **Fail.** 3.5 dB over the limit. |

The website peak should be -3.0 **plus** 3.5, which is +0.5. The -6.5 looks like it was carried down from the TV line. Exported like that, the loudest moments could distort.

**What to do**

Website and social both need a **true peak limiter**, which holds down the loudest moments so the rest can be turned up. For each one:

1. Start from the finished mix.
2. Apply the volume change in the table.
3. Set the limiter's maximum ("ceiling") to -1.0 dBTP, with true peak mode on.
4. Measure the exported file again. It should peak no higher than -1.0 and still be close to -16 (website) or -14 (social). Limiting can pull the loudness down a little.
5. Listen all the way through, especially to social. Check that the voice still sounds natural and the music and effects haven't gone flat or harsh.

**If you'd rather not use a limiter**, the most you can turn the mix up is 2 dB. That puts both website and social at -17.5 LUFS: clean, but quieter than your targets (by 1.5 and 3.5 dB). Only do that if whoever receives the files accepts it.

**Timing:** today is Wednesday, so if your mixer is back this Thursday, that's tomorrow. If the deadline allows, send TV now and have them do or check the other two.

I checked the sums against the figures you gave. I haven't heard or measured the audio, or checked your targets against each outlet's delivery specs.
