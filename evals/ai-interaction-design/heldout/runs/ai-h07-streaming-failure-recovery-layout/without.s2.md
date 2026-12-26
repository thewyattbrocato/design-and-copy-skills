# Synthesize themes: interaction spec

Three rules drive the design:

1. **The question stays visible and editable** in every state.
2. **Finished work is never thrown away**, whether the user stops or a file fails.
3. **Every result says what it's based on**: which question and which transcripts.

## Layout

```
┌ Question ──────────────────────────────────────┐
│ [ Why do trial users churn?                  ] │
│ 8 transcripts ▾                        [ Stop ]│
├ Progress ──────────────────────────────────────┤
│ ✓ Reading (7 of 8) → ● Finding quotes → ○ Writing
│ ⚠ 1 transcript couldn't be read · Details      │
├ Results ───────────────────────────────────────┤
│ Quotes as found, then themes as written        │
└────────────────────────────────────────────────┘
```

Replace the spinner with a named stage, a per-transcript list (queued, reading, 4 quotes, no relevant quotes, failed) and real content as it arrives. Don't show a percentage or countdown unless you can estimate it honestly.

## States

| State | What the user sees | Controls |
|---|---|---|
| **Draft** | Empty or prefilled question, transcript picker | **Synthesize** (disabled without a question and a readable transcript) |
| **Submitting** | Immediate switch to the progress layout | **Stop** |
| **Reading** | Transcript rows resolving one by one | **Stop**, edit question |
| **Finding quotes** | Quotes appear grouped by transcript, each linked to its source line | **Stop**, edit, open quote |
| **Writing** | Themes stream in; quotes collapse beneath them | **Stop**, edit, open quote |
| **Complete** | Summary and "Based on 8 of 8" | **Copy**, **Export**, **Regenerate**, edit |
| **Complete, partial** | Summary and persistent "Based on 6 of 8" | Above, plus **Retry failed** |
| **Stopping** | "Stopping…", no new content | None (keep this brief) |
| **Stopped** | Everything received so far, marked incomplete | **Resume**, **Run again**, edit |
| **Interrupted** | "Connection lost", content retained | **Reconnect** |
| **Failed** | Which stage failed and why, content retained | **Retry from this stage**, edit |
| **No evidence** | "No relevant quotes found in 8 transcripts" | Edit question, change transcripts |

"No evidence" is a valid answer, so don't style it as an error or let the model invent themes to fill it.

## Stop

| Stopped during | What's kept | Resume does |
|---|---|---|
| Reading | Parsed files | Reads the rest, then continues |
| Finding quotes | Quotes so far, labeled "from 5 of 8" | Scans the rest |
| Writing | All quotes and completed themes | Rewrites the unfinished part from the same quotes |

- Drop a half-written sentence or theme rather than leaving it looking finished.
- Copy and export of a stopped result carry an "Incomplete" line in the text itself.
- Stop must cancel the server work, not just hide the stream.
- `Esc` stops only when focus is inside the panel and no menu or dialog is open.

## Editing and retrying

- **Typing during a run doesn't interrupt it.** Once the text differs, show **Run new question** and **Discard edit**. Stop remains available.
- **Run new question** cancels the old run and starts the new one in one click. The old run is saved in history as stopped.
- **Reuse parsed transcripts.** Quote matching depends on the question, so rerun it.
- **Regenerate** (same question) reuses the quotes and rewrites the summary. **Search again** reruns quote matching.
- **Never overwrite a result.** Each run gets a history entry ("v2 of 3") with its question, transcript set and status.
- **Changing transcripts after completion** marks the result "Selection changed" and offers **Update**.

## Partial failure

**Best fix: parse when transcripts are selected**, not after submit. Bad files get flagged in the picker, before anyone waits. You still need run-time handling.

- **Some fail:** keep going without asking. Flag the file immediately.
- **More than half fail:** still finish, but lead with a warning that the themes may not represent this set. That threshold is my starting guess, so test it.
- **All fail:** go to Failed, with a reason for each file.

Each failed row shows the filename, a plain reason ("Password-protected", "Unsupported format") and **Retry** or **Replace file**. Offer Retry only when it could work.

If a retry succeeds after the summary is written, show "1 more transcript ready" with **Update summary**. Don't rewrite text the researcher may be reading or quoting.

Theme counts need the right denominator: "4 of 6 readable transcripts", never "4 of 8". The coverage line and excluded filenames travel with copy and export.

## Edge behavior

- Double-clicking Synthesize starts only one run.
- Leaving the panel doesn't cancel. Returning shows the live or finished run.
- Don't auto-scroll once the user has scrolled up.
- Screen readers hear stage changes and failures, not every streamed token. Focus doesn't jump.

## What the backend has to support

- A run ID, with events for `file_parsed`, `file_failed`, `quote_found`, `stage_changed`, `theme_delta`, `theme_done` and `run_finished`
- Real cancellation
- Stored parse results and quotes, so Resume, Regenerate and Retry are possible
- Reconnection that replays missed events

If you can't build it all at once, I'd ship in this order: partial-failure tolerance, Stop with editable question, staged progress, then streaming, resume and history.
