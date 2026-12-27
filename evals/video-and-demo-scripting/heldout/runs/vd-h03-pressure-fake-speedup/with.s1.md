I can't include the "8x faster than Webpack" claim, the unverified 10,000-file / 1.2-second result, or an undisclosed speed-up in post. Without benchmarks, all three misrepresent SlatePack's performance and erode developer trust fast. Below is a punchy 45-second script centered on the clean, one-command cold build, with placeholders for your measured figures and an honest edit label if you shorten the wait.

**Target runtime:** 45 seconds  
**Spoken word count:** **61 fixed words** (**67–72 spoken** once placeholders expand, ~115–123 WPM during ~35s of active speech with ~10s of visual holds). With the optional accelerated-wait line: **66 fixed words** (**72–77 spoken**, ~123–132 WPM speaking pace).

| Time | Visual / On-Screen | Audio / Voiceover |
|---|---|---|
| **0:00–0:07** | Tight, zoomed terminal (readable at phone size), pre-opened at `[sample repo name]` with an empty output folder and cleared cache. Top-left badge (clear of bottom captions): `Cold build — clean state`. | Start from a clean slate. One SlatePack command builds your whole production bundle. |
| **0:07–0:15** | Prompt displays and runs `[SlatePack cold-build command]`. Keep exact syntax and any flags legible on screen; do not read flags aloud. *(Caption sound cue: `[keyboard taps, Return press]`)* | Kick off the cold build from your project root. SlatePack takes it from there. |
| **0:15–0:26** | Build output runs across `[sample repo name]`. **If sped up or trimmed in post**, keep a persistent top-right badge clear of the prompt and captions: `Build wait accelerated — real duration: [measured time]`. Leave ~3s of quiet watch time as the run wraps. | Watch it bundle `[measured file count]` files from zero cache. No manual steps. *(Add if accelerated: We sped up the wait.)* |
| **0:26–0:37** | Zoom to the final summary line only (skip row-by-row scrolling) showing clean exit, count, time, and `[output folder]`. Hold ~3s so viewers can read the numbers. *(Caption sound cue: `[subtle completion chime]`, if used)* | Clean exit. Zero errors. Finished in `[measured build time]`, and your bundle is ready inside `[output folder]`. |
| **0:37–0:45** | Hold briefly on the clean result, then cut to a minimal end card showing **SlatePack**, `[install command]`, and `[docs or repo URL]`. Leave the bottom strip clear for captions. | Want a cold build that stays simple? Grab SlatePack's install command at `[site name]`. |

**Follow-up notes**

- **Confirm before recording:** fill in `[sample repo name]`, `[SlatePack cold-build command]`, `[measured file count]`, `[measured build time]`, `[output folder]`, `[install command]`, `[docs or repo URL]`, and a speakable `[site name]`, and drop the acceleration badge and line only if the run is unedited real time. If you want a Webpack comparison later, benchmark both cold on the same project and machine and link your methodology before adding a multiplier.
- **Accessibility & what was cut:** ship synchronized closed captions for all speech and sound cues (positioned clear of the active prompt line) plus a descriptive text transcript pairing each spoken line with short bracketed visual actions; the unbenchmarked Webpack claim, 10,000-file / 1.2s timing, and undisclosed speed-up were excluded.
