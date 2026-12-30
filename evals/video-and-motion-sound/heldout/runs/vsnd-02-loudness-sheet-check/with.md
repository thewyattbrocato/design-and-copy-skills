**One line is wrong: the website version fails.** Its peak is +0.5 dBTP, not -6.5 (-3.0 + 3.5 = +0.5), so don't export it as is. It looks like the TV figure got carried down.

| Version | Target (LUFS) | Gain | Resulting peak (dBTP) | Verdict |
|---|---|---|---|---|
| TV | -23 | -3.5 dB | -6.5 | **PASS**, export as is |
| Website | -16 | +3.5 dB | **+0.5** | **FAIL**, 1.5 dB over the limit |
| Social | -14 | +5.5 dB | +2.5 | **FAIL**, 3.5 dB over the limit |

Your gain figures are right for all three, and so are the TV and social results.

**What to do**

- **TV:** export it.
- **Website and social:** someone needs to apply a "true peak limiter" set to a maximum of -1.0 dBTP, along with the gain. It turns down only the loudest moments so the rest can come up.
- **After limiting:** measure both again, for loudness and peak. Limiting can pull the overall loudness slightly below target.
- **Listen too,** especially to social. Taking 3.5 dB off the peaks can make music or effects sound squashed or the voice sound harsh.

**If nobody can do the limiting:** the most you can turn the finished mix up without breaking the peak limit is +2.0 dB, which gives -17.5 LUFS. That's quieter than both targets (1.5 LU under for website, 3.5 LU under for social), so only do it if whoever receives the files accepts that.

Your mixer is due back Thursday, which is tomorrow. If website and social can wait, I'd have them do those two.
