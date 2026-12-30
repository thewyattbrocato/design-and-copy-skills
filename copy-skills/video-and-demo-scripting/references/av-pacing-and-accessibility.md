# Audio-visual pacing, screencasts, and accessibility

Load when sizing spoken word budgets to target runtimes, pairing screen actions with voiceover, scripting developer code or CLI screencasts, deciding between video and written formats, or planning accessible captions and transcripts.

## Runtime word budgets (starting points)

Count every spoken word in the Audio column before claiming a script fits. Adjust downward when viewers must read terminal output, code changes, or dense UI layouts:

| Format | Spoken pace (starting point) | Typical 60s word budget | Typical 90s word budget |
|---|---|---|---|
| Clean explainer or product tour | 130–150 WPM | 125–150 words | 190–225 words |
| Developer CLI or code typing demo | 110–130 WPM | 105–130 words | 165–195 words |
| Short punchy social / looping clip | 135–150 WPM (or silent + captions) | 60–75 words (30s) | 95–115 words (45s) |

Leave 2 to 4 seconds of visual breathing room around major screen transitions (for example right after a command finishes or a dashboard updates) rather than talking continuously over every frame.

## When video beats text (and when it does not)

| Situation | Recommended medium | Why |
|---|---|---|
| Spatial UI motion (drag-and-drop, canvas snapping, gesture feedback) | Short looping clip (15–45s), silent with clear captions or light VO | Motion shows the interaction faster than paragraphs of directional prose. |
| End-to-end workflow narrative ("how X replaces messy handoffs") | Narrated walkthrough (60–120s) | Voiceover supplies intent while screen shows continuity across steps. |
| Error troubleshooting, CLI flags, IAM/security config, multi-step setup | Written guide (supplemented by short clip only if spatial) | Users copy commands, jump directly to step 4, and verify exact syntax. |

## Developer screencast habits

- **Speak concepts, show syntax:** Show exact flags, JSON payloads, or URLs crisply on screen (zoomed or cropped so text stays readable on smaller viewports) while saying the purpose aloud (`"Run the linter against the source folder"` instead of spelling out `--format sarif --strict` character by character).
- **Skip setup chores:** Pre-open the editor, terminal, and sample repo before hitting record unless installing is the whole point of the clip.
- **Summarize multi-row output:** When a command prints 15 rows or logs, call out the summary or highlight the 1 or 2 failing lines visually rather than reading rows aloud.
- **Disclose post-production edits:** If a 40-second build is trimmed or sped up to 4 seconds, place a clear visible label on screen (for example `Build time accelerated — real duration: [measured time]`) and never claim it ran instantaneously.

## Visual vs. audio pairing pattern

Poor pairing reads the screen back to the viewer:

- *Poor:* `Visual: Cursor clicks Filters, selects Unpaid, clicks Export CSV. | Audio: Now click Filters, pick Unpaid, and click Export CSV.`
- *Better:* `Visual: Cursor filters to Unpaid and triggers CSV export; clean file downloads. | Audio: Filter down to unpaid bills and pull a clean CSV ready for your accountant.`

## Accessibility built into the script

Plan accessibility during scripting rather than treating it as post-production cleanup:

1. **Integrated description:** Ensure every essential figure, status change, or outcome shown visually is voiced naturally in the narration (for example saying `"two critical errors appear"` instead of `"look at those red badges here"`). Where fast visual action cannot be voiced inside the main track, flag a pause or secondary audio-description note.
2. **Synchronized captions (distinct from subtitles):** Closed captions serve viewers who cannot hear audio—covering all speech, speaker switches when more than one voice speaks, meaningful sound effects (such as an error chime or alert tone), and tone/manner cues when they change meaning (such as `[sarcastically]` or `[whispering]`). Subtitles translate dialogue only for viewers who hear the audio. Format captions for easy reading: break lines at logical phrase boundaries, start a fresh caption for a new sentence, clear captions during long silences, and never ship raw unedited auto-generated transcripts without correcting errors (using a prepared script for auto-timing gives far cleaner results). Avoid burning permanent captions over UI controls at the bottom of the screen.
3. **Descriptive transcript:** Plan a clean text transcript combining spoken lines with brief bracketed descriptions of key visual actions so users who cannot watch video still get the full workflow.
