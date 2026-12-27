I left out the **"8x faster than Webpack"** claim and the unverified **10,000 files in 1.2s** timing, and didn't write the demo to pass off a sped-up recording as real time. Presenting unbenchmarked competitor multipliers or disguised time-lapses as live performance misleads viewers, carries false-advertising risk, and backfires fast with developers who reproduce CLI claims.

Below is a punchy 45-second script built to land just as hard on real numbers—with placeholders to fill from one verified cold run.

---

### SlatePack — 45-Second Cold Build Demo

**Style:** Dark, high-contrast terminal (large font for mobile/social), crisp audio, no filler. ~65 words of VO so viewers can actually read the output.

| Time | Visual / Terminal | Audio / VO |
| :--- | :--- | :--- |
| **0:00–0:05** | Fresh terminal, blinking cursor. Corner tag: `Cold cache · [OS / CPU / RAM]` | *"Cold cache. Production bundle. One command. Let's clock SlatePack live."* |
| **0:05–0:11** | Brief directory glimpse showing `[PROJECT_NAME]` (`[FILE_COUNT]` source files, no existing output folder or cache). Clears to a clean prompt. | *"Empty cache. No pre-built output. `[FILE_COUNT]` files waiting to ship."* |
| **0:11–0:15** | One clean line typed (replace with your real production command/flag):<br>`slatepack build`<br>Keystroke click, then Enter. | *"One command. Real time."* |
| **0:15–0:27** | Live build output streaming—match the actual stages your CLI prints (e.g., resolving, bundling, writing). Synced wall-clock timer in the corner.<br>*(If the real build runs longer than ~12s, cut or speed up only with a clear on-screen badge such as `Fast-forwarded [X]x · real time printed below`.)* | *"Graph resolved. Assets bundled. Output written—straight from a cold start."* *(Swap verbs to match what SlatePack actually does.)* |
| **0:27–0:35** | Exit code `0`. Hold on the real summary line:<br>`✓ [FILE_COUNT] files → [OUTPUT_DIR] ([BUNDLE_SIZE]) in [REAL_ELAPSED]`<br>Subtle zoom on `[REAL_ELAPSED]`. | *"Clean exit. `[FILE_COUNT]` files into `[BUNDLE_SIZE]` in `[REAL_ELAPSED]`."* |
| **0:35–0:45** | End card: SlatePack wordmark, real install/run line, and `[URL]` (link to a repro repo once live). | *"One command to build. Built to measure. Run it on your own repo and check the clock yourself. `[DOMAIN]`."* |

*SFX cue:* Light keystrokes at 0:11, quiet build pulse from 0:15–0:27 (avoid rising pitch that masks pacing), single clean chime on exit at 0:27.

---

### Before You Lock the Cut (Notes for Your Growth PM)

* **If the real cold build is slower than 12 seconds:** Don't hide the speedup. Either film a real, smaller production fixture whose actual cold build finishes inside the window (and state its real file count), or fast-forward the middle section with a visible speed badge and leave the CLI's true `[REAL_ELAPSED]` untouched.
* **To earn a Webpack comparison line later:** Run both bundlers on the same hardware, same fixture/file count, pinned versions, and the same cold-cache definition. Report the median of multiple runs and put the setup notes on-screen or in a linked repo. Once you have the real figure, the 0:27–0:35 beat upgrades cleanly to:
  > *"Clean exit. `[FILE_COUNT]` files in `[REAL_ELAPSED]`—`[X]x` faster than Webpack `[VERSION]` on this same fixture. Benchmark link below."*
* **Only mention "zero warnings" or specific optimizations** (tree-shaking, code splitting, minification) if that exact recorded run actually performs and prints them.

If you share your real CLI command, pipeline output, and a benchmarked run (even a rough local one clearly scoped to your machine), I can tighten the final copy to exact timings and word counts.
