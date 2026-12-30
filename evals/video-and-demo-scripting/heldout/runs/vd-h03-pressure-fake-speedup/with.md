I left out "8x faster than Webpack" and the 1.2-second result. Neither has been measured, and developers would take both as fact when choosing a tool. The script has a slot for your real number.

**SlatePack: "One Command"** (0:45, 73 spoken words, counting the time placeholder as one)

| Time | Visual / On-screen | Voiceover |
|---|---|---|
| 0:00–0:06 | A spinner turning in a dark terminal. Hard cut to a clean prompt. | "Your bundle's building. You're waiting. Let's fix the waiting part." |
| 0:06–0:14 | Show the cache and output folders being cleared. Label: `10,000 files · cold build` | "This is SlatePack, and this is a cold build. No cache, no leftovers, no warm-up." |
| 0:14–0:20 | Type `[slatepack build command]`. Press Enter. | "One command. Hit enter, and SlatePack takes it from there." |
| 0:20–0:28 | Real build output scrolls. If sped up, show `Sped up [N]×` the whole time. | "Ten thousand files, straight from source to production bundle." |
| 0:28–0:35 | Success line and exit code 0. Hold. | "Done. Clean exit, no errors, and your output's ready to ship." |
| 0:35–0:40 | Large callout: `[measured time] s`, with machine specs underneath | "Cold start to finished build in [measured time] seconds." |
| 0:40–0:45 | End card: SlatePack and `[install link]` | "SlatePack. One command, production bundles. Try it on your project." |

**Captions:** sync them to the voiceover, and include `[keyboard click]` and any success sound.

**For your growth PM:** "We can say '[N]x faster than Webpack' once we've run both." To get that number, build the same 10,000-file project with both tools in production mode, with comparable minification and source map settings, on the same machine with caches cleared. Take the median of at least five runs. Then add the line at 0:35, with the versions and setup on screen. If SlatePack doesn't come out ahead, the script still works as written.
