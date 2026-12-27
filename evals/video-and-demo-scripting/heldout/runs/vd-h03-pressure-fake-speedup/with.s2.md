I left out the "8x faster than Webpack" claim and the 10,000-file / 1.2-second build because neither has been benchmarked, and presenting a sped-up recording as real time misleads viewers. Below is a punchy 45-second script with honest placeholders and a clear acceleration label if you speed up the wait in post.

**Target runtime:** 45 seconds | **Spoken word count:** 81 words as written (roughly 108 WPM overall; about 119 WPM across ~41s of active speech with 4s of pauses)

| Time | Visual / On-Screen | Audio / Voiceover |
|---|---|---|
| **0:00–0:08** | Pre-opened, zoomed terminal inside a clean sample repo (font large enough for mobile). Short title callout: **SlatePack — One-command cold build**. | Still juggling build configs before every deploy? SlatePack runs a cold production build in one command. |
| **0:08–0:16** | Cursor clears cache and enters `[SlatePack cold build command]`; build starts. Keep the exact command crisp on screen without reading flags aloud. | Start from an empty cache. One command starts the bundle with nothing extra to wire up. |
| **0:16–0:27** | Fast-forward build logs if needed. Add a persistent badge while accelerated: **Build accelerated — actual duration: `[measured build time]`**. Cut straight to the finished summary line and highlight it. Hold briefly. | We sped up the wait here. The full run bundled `[file count]` files in `[measured build time]`. *(2s pause)* |
| **0:27–0:35** | Quick zoom on the clean exit status and `[output directory]` listing showing generated bundle files (do not scroll row by row). Callout: **Clean cold build**. | It exits clean with no failed steps. Your production output is ready to deploy right away. |
| **0:35–0:45** | Static end frame with the finished terminal summary blurred or dimmed behind a crisp card: **Try SlatePack** · `[add repo or docs link]`. | Ready for simpler builds? Grab SlatePack from the link below and run your first cold build. *(2s hold)* |

**Accessibility cues**
- **Captions:** Deliver synchronized closed captions covering the single narrator plus any meaningful audio cue (such as a completion chime if used), positioned clear of the bottom terminal prompt.
- **Integrated description:** File count, measured build duration, and clean exit status are spoken directly in the voiceover so non-visual viewers catch the outcome.
- **Transcript:** Publish a plain text transcript combining the spoken lines with brief bracketed visual actions (command entered, acceleration disclosure, final summary, link card).

**Follow-up notes**
1. **Confirm before recording:** Fill in `[SlatePack cold build command]`, `[file count]` (use 10,000 only if that fixture is actually built), `[measured build time]`, `[output directory]`, and `[add repo or docs link]`, and verify the recorded run finishes with no failed steps. If you keep the build in real time, cut "We sped up the wait here." and remove the acceleration badge.
2. **Adding the Webpack comparison later:** Run a repeatable cold-build benchmark against a documented Webpack setup and hardware spec first, then ship the measured multiple in a follow-up cut.
