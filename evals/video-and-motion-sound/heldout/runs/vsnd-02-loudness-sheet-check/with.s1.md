**The Website line is wrong: it says PASS, but it fails.** TV and Social are right.

| Version | Target (loudness) | Volume change | Highest peak after change | Result |
|---|---|---|---|---|
| TV | -23 LUFS | -3.5 dB | -6.5 dBTP | **PASS**, export as is |
| Website | -16 LUFS | +3.5 dB | **+0.5 dBTP** (not -6.5) | **FAIL**, needs limiting |
| Social | -14 LUFS | +5.5 dB | +2.5 dBTP | **FAIL**, needs limiting |

Turning the whole mix up raises its loudest moments by the same amount. For Website, -3.0 plus 3.5 is +0.5, which is 1.5 dB over your -1.0 limit. The -6.5 looks like it was copied from the TV line.

**What to do**

- **TV:** export it.
- **Website and Social:** have someone apply a "true peak limiter", which turns down only the brief loudest moments. Set its ceiling to -1.0 dBTP. Website needs up to 1.5 dB taken off those peaks, and Social up to 3.5 dB.
- **Start each from the finished mix**, not from another exported version.
- **Measure both files again afterwards.** Limiting can pull the overall loudness slightly below target, and the peaks need confirming. If the export is a compressed format such as MP3 or AAC, measure that final file, because compression can push peaks back up.
- **Listen to them, especially Social.** Heavier limiting can make a voiceover or music sound squashed or harsh.

Thursday is tomorrow, so if Website and Social can wait, let your mixer do those two. If they can't and nobody can limit them, the most you can turn the mix up is 2.0 dB. That gives -17.5 LUFS with peaks at -1.0: within the peak limit, but quieter than target by 1.5 dB for Website and 3.5 dB for Social.

I checked the arithmetic from your figures; I haven't heard or measured the audio, and I've taken your targets as given.
