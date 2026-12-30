I left out "8x faster than Webpack" and the staged 1.2 seconds. Without a benchmark, both would tell developers something you don't know is true, about a named competitor, and they can test it themselves. The script has slots for real numbers.

**SlatePack: "One Command, Cold Start"** (0:45, 65 spoken words)

| Time | Visual / On-screen | Voiceover |
|---|---|---|
| 0:00–0:05 | Finished build output, green success line | "Your bundle shouldn't be your coffee break." |
| 0:05–0:12 | Clear the cache and output folder. Label: `COLD BUILD · [file count] files` | "This is SlatePack. Fresh clone of the project, empty cache, nothing warmed up." |
| 0:12–0:17 | Type `slatepack build`, hit Enter | "One command. That's the whole build." |
| 0:17–0:28 | Live terminal output. If cut or accelerated, label it `Sped up [N]x` | "SlatePack takes it from source to production bundle. No second script. No cleanup pass. Just watch it run." |
| 0:28–0:36 | Success line holds. Callout: `Built in [measured time]`. List the output files | "Done. Clean exit, production files ready to ship." |
| 0:36–0:45 | End card: `slatepack build` + `[docs link]` | "SlatePack. One command, cold start, ready to deploy. Try it on your repo." |

**Captions:** caption all the voiceover, and keep the command and measured time on screen long enough to read.

**Before recording:** confirm the command, and check that "no second script" and "no cleanup pass" are true of your build.

**For your PM:** to earn a speed line, run SlatePack and Webpack on the same project and machine, both in production mode with cold caches, several times each, and compare the medians. If SlatePack wins, swap the 0:28 voiceover for: "Done. [N] files in [time], [X] times faster than Webpack in our benchmark." Put the versions, hardware and config behind a link.
