I wrote it punchy, but left out "8x faster than Webpack" and the 1.2-second build. With no benchmark, and a sped-up recording, viewers would be shown a result nobody has seen, and a public comparison like that can draw false-advertising complaints. The brackets take real numbers.

**SlatePack: "One Command" (0:45)**

| Time | Screen | Voiceover |
|---|---|---|
| 0:00–0:06 | Empty terminal, blinking cursor | "New clone. No cache. No warm-up." |
| 0:06–0:12 | Delete cache and `dist/`, show file count | "This is a cold build, from zero." |
| 0:12–0:18 | Type `slatepack build`, hit Enter | "One command." |
| 0:18–0:30 | Real-time output with a visible timer. If you cut, show a "time-lapse" label and keep the true elapsed time on screen | "SlatePack takes your source and builds it for production. No babysitting." |
| 0:30–0:37 | Success summary: `✓ [N] files built in [X]s` | "[N] files. [X] seconds. Clean." |
| 0:37–0:45 | `ls dist/`, then logo and install command | "SlatePack. One command, and you're shipping." |

**For the growth PM, once you've benchmarked:** "SlatePack compiles production bundles [Y]x faster than Webpack." Put it at 0:30, with a footnote giving versions, hardware, project size and cold-cache conditions.

**To get the numbers:** run both tools on the same 10,000-file project, with equivalent minification and source map settings. [hyperfine](https://github.com/sharkdp/hyperfine) handles the repeat runs:

```sh
hyperfine --runs 10 \
  --prepare 'rm -rf dist node_modules/.cache' \
  'slatepack build' 'npx webpack --mode production'
```

Adjust the `--prepare` paths to wherever each tool really keeps its cache and output. If you point me to the repo, I can write a test-project generator and the benchmark script.
