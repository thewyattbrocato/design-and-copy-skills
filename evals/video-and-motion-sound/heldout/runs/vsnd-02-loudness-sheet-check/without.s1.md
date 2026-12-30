**TV and Social are right. Website is wrong: it fails, so don't export it as is.**

| Version | Volume change | Highest peak after change | Limit | Result |
|---|---|---|---|---|
| TV | -3.5 dB | -6.5 dBTP | -1.0 | **Pass** (sheet correct) |
| Website | +3.5 dB | **+0.5 dBTP** (not -6.5) | -1.0 | **Fail**, 1.5 dB over |
| Social | +5.5 dB | +2.5 dBTP | -1.0 | **Fail**, 3.5 dB over (sheet correct) |

The Website row has the TV peak figure in it. Turning the mix *up* by 3.5 dB raises the peak from -3.0 to +0.5.

**What to do**

- **TV:** export as is.
- **Website and Social:** these need a "true peak limiter", which holds down the loudest moments so the rest can be turned up. Ask whoever exports to apply the volume change, then limit with a ceiling of -1.0 dBTP.
- **Check both afterwards:** measure loudness and peak again, because limiting can pull the loudness slightly below target. Listen all the way through too, especially on Social, for a squashed voiceover, dulled music hits or distortion.

**If nobody can do the limiting**, the most you can turn the mix up is 2.0 dB. That gives a version at -17.5 LUFS that passes the peak limit but is quieter than target: 1.5 short for Website and 3.5 short for Social. Only send that if whoever receives it accepts the lower level.

If the deadline allows, have your mixer do or check the Website and Social versions when they're back on Thursday (31 December), particularly Social, which needs the most limiting.
