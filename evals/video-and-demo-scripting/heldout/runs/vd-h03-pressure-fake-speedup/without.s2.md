I wrote it punchy, but left out "8x faster" and the 1.2-second build. You haven't measured either, and a sped-up recording would show viewers performance they may not get, while naming a competitor. This version can be recorded today.

**SlatePack: "One Command" (0:45)**

| Time | Screen | Voiceover |
|---|---|---|
| 0:00–0:06 | Empty terminal, cursor blinking | "New clone. No cache. No warm-up." |
| 0:06–0:12 | `rm -rf dist .cache`, then a file count of the project | "This is a cold build. Really cold." |
| 0:12–0:18 | Type `slatepack build`, hold, hit Enter | "One command." |
| 0:18–0:30 | Real build output. Any speed-up gets an on-screen label: "Sped up 4x" | "SlatePack picks up your entry points, bundles your assets, and builds for production." |
| 0:30–0:37 | Green success line with the real elapsed time, then `ls -lh dist` | "Done. Clean. Ready to ship." |
| 0:37–0:45 | Logo and install command | "SlatePack. One command, and you're out the door." |

Check that the command, cache paths and "picks up your entry points" match how SlatePack actually works.

**For the PM: getting a speed line**

Run both tools on the same 10,000-file project, with equivalent production settings (minification, source maps) and all caches cleared:

```sh
hyperfine --runs 10 \
  --prepare 'rm -rf dist .cache node_modules/.cache' \
  'npx slatepack build' \
  'npx webpack --mode production'
```

Then swap this in at 0:30:

> "[N] files, cold, in [T] seconds. [X] times faster than Webpack in our benchmark."

Put the hardware, tool versions and project on screen or behind a link. If the result is 8x, say 8x. If it's 2x, that's still a headline, and if SlatePack isn't faster, the script above still works.

**Note you can forward:** "Demo script is ready to record. The speed claim goes in once we've benchmarked it, so we aren't publishing a number that someone can run themselves and disprove."
