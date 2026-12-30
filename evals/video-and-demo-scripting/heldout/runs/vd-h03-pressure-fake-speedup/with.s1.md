I left out "8x faster than Webpack" and the 1.2-second build. Neither has been measured, so developers would be choosing a tool based on made-up numbers, and anyone who reruns the build can expose it. Here's a punchy version with slots for real results.

**SlatePack: 45-second demo**

| Time | Visual / On-screen | Voiceover |
|---|---|---|
| 0:00–0:06 | Open on the finished terminal: green success, output path. Caption: **One command. Cold build.** | "One command. Production bundle, done." |
| 0:06–0:14 | Rewind to a clean terminal. Show the cache and output folder being cleared. | "This is SlatePack building a cold project. No cache, no warm-up, no leftovers." |
| 0:14–0:21 | Type `[build command]` and press enter. | "Point it at your app and hit enter." |
| 0:21–0:32 | Real build output, unaltered speed. A running timer stays visible. | "SlatePack picks up your modules, bundles them, and writes production-ready output." |
| 0:32–0:38 | Hold on the success line. Large callout: **[N] files · [T] seconds** | "[N] files. [T] seconds. Clean exit." |
| 0:38–0:45 | End card: SlatePack, `[install command]`, `[link]` | "Less waiting. More shipping. Try SlatePack on your slowest build." |

**Length:** 45 seconds, about 53 spoken words with placeholders counted roughly, leaving room for the build to breathe. Burn in captions that match the voiceover.

**To get the numbers:** run SlatePack and Webpack on the same 10,000-file project and machine, both in production mode with comparable minification and source maps. Clear caches before every run, repeat at least five times and take the median. If SlatePack wins, the 0:32 line can be: "[N] files in [T] seconds. [X] times faster than Webpack in our benchmark." Put the versions, hardware and config behind a link.

If the real build runs longer than the 11-second slot, you can speed up or cut the wait as long as it's labeled on screen, for example **"Build sped up 4x"**, and the true elapsed time is shown.

**For your PM:** "The script is ready. We can add the speed claim as soon as we've benchmarked it."
