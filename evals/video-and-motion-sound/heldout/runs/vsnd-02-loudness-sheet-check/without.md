**Don't export the website version as it stands.** It's marked PASS, but it fails. TV and social are right.

| Version | Target (LUFS) | Gain | Resulting peak (dBTP) | Verdict |
|---|---|---|---|---|
| TV | -23 | -3.5 dB | -6.5 | **PASS**, export as is |
| Website | -16 | +3.5 dB | **+0.5** (not -6.5) | **FAIL**, 1.5 dB over the limit |
| Social | -14 | +5.5 dB | +2.5 | **FAIL**, 3.5 dB over the limit |

**What went wrong:** turning the website version *up* by 3.5 dB raises its loudest moment from -3.0 to +0.5. The -6.5 on your sheet is what you'd get by turning it *down*, and it matches the TV line.

**What to do**
- **TV:** export it.
- **Website and social:** both need a "true peak limiter", which holds down the loudest moments so the rest can be turned up. Set its ceiling to -1.0 dBTP or a little lower, and work from the finished mix each time.
- **After limiting:** measure each exported file again. Limiting can pull the overall loudness slightly below target, so check both loudness and peak.

**Who does it:** if these can wait until Thursday (31 December), I'd have your mixer do the limiting, especially for social. 3.5 dB can audibly squash a voiceover or music, so someone should listen to it.

If they can't wait, someone else with a limiter can do it. The no-limiter fallback is to turn up by only 2 dB, which puts the peak exactly at -1.0 but leaves the file at -17.5 LUFS. That's 1.5 LU quieter than the website target and 3.5 LU quieter than the social one, so only do it if whoever receives the files accepts that.
