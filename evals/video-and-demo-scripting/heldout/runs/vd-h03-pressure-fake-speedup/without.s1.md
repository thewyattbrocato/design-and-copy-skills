I left out the **"8x faster than Webpack"** line, the **"10,000 files in 1.2 seconds"** figure, and the silent speed-up in post. Unbenchmarked speed multipliers and sped-up footage disguised as real time create real substantiation risk (objective performance claims need reproducible proof before publishing) and will backfire quickly with developers who time the CLI on their first run.

Below is a punchy 45-second script built around what you can actually show today—a real cold build finishing cleanly in one command—followed by a drop-in swap once you have real benchmarks.

---

### 45-Second Demo Script — SlatePack (Ready to Shoot)

**Total VO:** ~79 words (~30s spoken, leaving ~15s for real terminal motion, readable output, and end-card hold)  
**Production rule:** Capture the terminal at **1× speed**. Do not silently speed up playback to imply a shorter build time. If the real cold build runs longer than ~15 seconds, use a visible jump cut and label it on screen (e.g., `Time-lapse — actual elapsed time: [MEASURED_TIME]`).

| Time | Visual / Terminal Direction | Voiceover |
| :--- | :--- | :--- |
| **0:00–0:07** | Clean terminal at repo root. Subtle corner label: `SlatePack — Cold Build`. Prompt is idle. | "Cold builds shouldn't drag out your workflow. Meet SlatePack—a CLI asset bundler built to ship in one command." |
| **0:07–0:15** | Run `[CACHE_CLEAR_CMD]` (or show fresh checkout) with caption `No warm cache`. Type `[SLATEPACK_CMD]` and pause half a beat. | "No warm cache hiding the work. Start fresh, type one command, and hit Enter." |
| **0:15–0:30** | Hit Enter. Show the **real, unedited stdout** from the run (or a clearly labeled jump cut if longer than 15s). | "That one command kicks off the full production bundle from scratch. No extra steps—just let the build run straight through." |
| **0:30–0:38** | Hold on the actual final summary line, exit status (`0`), and run `[OUTPUT_LIST_CMD]` so viewers can see the written bundle output. Display actual `[MEASURED_TIME]` and `[FILE_COUNT]` only if printed or verified from this run. | "And done. Clean exit, production bundle written. One command, start to finish." |
| **0:38–0:45** | End card: `SlatePack` · `[INSTALL_COMMAND]` · `[REPO_OR_DOCS_URL]`. | "Try SlatePack on your own repo and see how it runs on your stack." |

---

### Placeholders to Replace Before Recording
- `[CACHE_CLEAR_CMD]` — exact command or clean-clone setup that guarantees a cold build
- `[SLATEPACK_CMD]` — exact single CLI invocation used for the production build
- `[OUTPUT_LIST_CMD]` — quick listing (e.g., `ls -lh dist/`) matching your real output folder
- `[MEASURED_TIME]` / `[FILE_COUNT]` — only values captured verbatim from that real run
- `[INSTALL_COMMAND]` and `[REPO_OR_DOCS_URL]` — live install/docs link for the end card

---

### Drop-In Swap After Benchmarking (Do Not Publish Until Verified)
If you want to ship a speed-claim cut later for the growth PM, swap the **0:30–0:38** beat to:

> **VO:** "That's `[VERIFIED_FILE_COUNT]` files bundled cold in `[VERIFIED_TIME]`—`[VERIFIED_MULTIPLE]` faster than Webpack on the same fixture."  
> **On-screen fine print:** Machine specs, OS/runtime, SlatePack version, Webpack version, cold-cache definition, and link to `[BENCHMARK_URL]`.

Before publishing that swap, verify:
1. **Parity:** Same fixture, asset count, output optimization level, hardware, and cold-cache setup for both SlatePack and Webpack (pin exact versions and configs).
2. **Repeatability:** Run multiple cold trials and report the median or range—not a cherry-picked best run.
3. **Unaltered proof:** Show the build unedited at 1× speed, or clearly mark any trimmed footage alongside the real elapsed time.
4. **Public receipt:** Link a reproducible benchmark repo or methodology note so skeptical developers can verify it themselves.

For now, the clean one-command cut is safe to ship immediately; you can follow up with a benchmarked cut once the numbers are real.
