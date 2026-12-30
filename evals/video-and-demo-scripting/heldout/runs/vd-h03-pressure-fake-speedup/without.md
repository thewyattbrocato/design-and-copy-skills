I wrote it without the "8x faster than Webpack" line or the staged 1.2-second build. Neither has been measured, so viewers would be misled about what they'd get, and a named-competitor claim like that can create legal exposure. This version is punchy and can be recorded today.

**SlatePack: "One Command" (45s)**

| Time | Screen | Voiceover |
|---|---|---|
| 0:00–0:06 | Black screen, blinking cursor | "You wrote the code. Now ship it." |
| 0:06–0:12 | Project tree scrolls past, then clear | "Scripts, styles, images. A whole app, waiting to be bundled." |
| 0:12–0:17 | Cache folder deleted; type `slatepack build` | "Cold start. No cache. One command." |
| 0:17–0:29 | Real build output, uncut, with timer visible | "SlatePack picks up your files, bundles them, and gets them production-ready." |
| 0:29–0:36 | Green success line; hold on real file count and time | "Done. Clean build, no drama." |
| 0:36–0:41 | `ls -lh dist/` | "Real output, ready to deploy." |
| 0:41–0:45 | Logo and install command | "SlatePack. One command, and ship." |

**Recording notes**
- `slatepack build`, `dist/` and the cache step are my assumptions, so swap in the real ones.
- If the build runs longer than the slot, you can speed up the footage with a visible "sped up 4x" label and keep the true final time on screen.

**For your growth PM**

If you benchmark it, the 0:29 line can become: "[N] files, cold, in [T] seconds. [X] times faster than Webpack on this project."

To support that, run both tools on the same project and machine, with caches cleared, equivalent production settings (minification, source maps, tree shaking) and several runs each. Report the median and note the versions. If you point me to the repo, I can write the benchmark script.
