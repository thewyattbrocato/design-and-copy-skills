I left out the "8x faster than Webpack" claim, the unverified 10,000-file / 1.2-second result, and any undisclosed speedup. Developers benchmark CLI bundlers directly, so unverified rival multipliers and disguised edits break trust and invite legal risk—the script below keeps the pace punchy using honest placeholders and labels accelerated playback plainly.

**Target runtime:** 45 seconds | **Spoken word count:** 68 fixed words (~76–79 once placeholders are filled); ~120–125 WPM during speech with ~7 seconds of visual holds.

| Time | Visual / On-Screen | Audio / Voiceover |
|---|---|---|
| 0:00–0:07 | Pre-opened, zoomed-in terminal inside `[sample project]`; `[output dir]` is empty. Top-corner title: `SlatePack — Cold build`. | Cold builds shouldn't stall your release. SlatePack bundles your project assets from scratch in one command. |
| 0:07–0:15 | Type `[cold-build command]` and press Enter (skip setup chores). Corner label: `Cold start — no cache`. | Nothing's cached here. One command turns `[file count]` source files into a production bundle. |
| 0:15–0:26 | Build output streams and settles on the final summary line (skip reading rows aloud; highlight the summary). *If sped up or trimmed in post, show persistent label:* `Playback accelerated — real duration: [measured build time]`. Hold still 0:23–0:26 on the summary line. | The build finishes cleanly in `[measured build time]`, with zero errors from a cold start. *(3-second hold.)* |
| 0:26–0:36 | Cut to or split-pane `[output dir]` showing the generated files alongside the terminal summary (`[output summary]`). Hold still 0:34–0:36. | `[output summary]` lands in your output folder, ready to inspect, all from one run. *(2-second hold.)* |
| 0:36–0:45 | End card with the finished terminal scaled beside it. On-screen text: `SlatePack` · `[install command or docs URL]`. Hold final frame 0:43–0:45. | Run it on your own repo and clock the cold build. Install details are on screen. *(2-second hold.)* |

**Follow-up notes:**
- **Confirm before recording:** Replace `[sample project]`, `[cold-build command]`, `[file count]`, `[measured build time]`, `[output dir]`, `[output summary]`, and `[install command or docs URL]` from one real cold run—and confirm zero errors and warnings before keeping that line. If you accelerate the recording in post, keep the disclosure label on screen throughout the sped-up segment.
- **Accessibility and future benchmark:** Include synchronized closed captions (single narrator label plus any sound cue such as a completion chime, kept clear of the bottom terminal line) and a descriptive transcript pairing the spoken lines with bracketed visual actions; key figures and statuses are already voiced above. Once you run a repeatable Webpack comparison (same machine, repo, cache state, and published method), swap the verified result into a follow-up clip.
