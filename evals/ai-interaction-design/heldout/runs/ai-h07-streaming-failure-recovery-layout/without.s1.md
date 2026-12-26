# Synthesize themes: interaction spec

The core change is to treat each request as a **run**: a saved object with its own question, transcript set, per-transcript results and output. Stop, edit, retry and partial failure all act on that object.

## Panel layout

```
┌ Synthesize themes ──────────────────────────────┐
│ Question  "Why do trial users churn?"    [Edit] │
│ 8 transcripts ▾                                 │
├─────────────────────────────────────────────────┤
│ Finding quotes · 5 of 8 read              [Stop]│
│  ✓ P01 Interview      4 quotes                  │
│  ⟳ P02 Interview      reading…                  │
│  ✕ P03 Interview      couldn't parse   [Fix ▾]  │
├─────────────────────────────────────────────────┤
│ Quotes, then themes, appear here                │
└─────────────────────────────────────────────────┘
```

The question and transcript set stay visible in every state. Nothing replaces the panel with a spinner.

## States

| State | What the researcher sees | Controls |
|---|---|---|
| **Draft** | Question field, selected transcripts | Synthesize (⌘↵), add/remove transcripts |
| **Starting** (on submit) | Question locks into the header, all 8 rows show "queued". Appears immediately | Stop, Edit |
| **Reading** | Rows update one by one with quote counts. Quotes appear as they're found | Stop, Edit, open any quote in context |
| **Writing** | "Writing themes from 27 quotes in 8 transcripts". Summary streams below, and the transcript list collapses | Stop, Edit |
| **Complete** | Themes, each with supporting quotes and participant count | Copy/export, Edit, Run again |
| **Complete, partial** | Same, plus a persistent coverage notice | Above, plus Retry failed, Replace file |
| **Stopped** | Whatever had arrived, labeled "Stopped" | Resume, Edit, Discard |
| **Interrupted** (network or server) | Partial results kept, "Connection lost" | Reconnect/Resume, Edit |
| **Failed** | Specific cause, question preserved | Retry, Edit |

Show counts ("5 of 8 read") rather than a percentage or countdown, since writing time isn't predictable from reading progress.

## Stop

One button, same position throughout, also bound to Esc when focus is in the panel. It acts immediately with no confirmation, because nothing is lost.

| Stopped during | Kept | Primary action |
|---|---|---|
| Reading | Quotes from finished transcripts | **Resume** (reads only the rest), or **Write themes from these 5** |
| Writing | All quotes and the partial summary, marked "Incomplete" | **Finish summary** (reuses quotes) |

If the model can't continue a partial summary reliably, label that button **Rewrite summary**. Stop must cancel the server work too, not just hide the stream.

## Edit and retry

- **Edit** opens the question inline, prefilled. The current run **keeps going** while they type.
- The submit button reads **Stop and run new question**. Cancel or Esc closes the editor without affecting the run.
- The old run is saved in a history switcher ("Run 1 · stopped / Run 2 · current"). Never overwrite results.
- A changed question means quotes are extracted again. Reuse parsed transcripts.
- **Run again** (same question) creates a new run, so the earlier answer isn't lost.
- Changing the transcript selection also creates a new run.

## Partial failure

**Continue with the readable transcripts.** Don't stop to ask. Show the failure on its row as soon as it happens, so the researcher can stop if that interview matters.

Each failed row gives a plain reason and matching actions:

| Reason | Actions |
|---|---|
| Temporary error or timeout | Retry (after one automatic retry) |
| Unsupported or corrupt file | Replace file |
| No text (empty, or a scan) | Replace file |
| No access | Request access |

The coverage notice sits **above the themes** and travels with copy and export:

> Based on 6 of 8 transcripts. P03 and P07 couldn't be read. [Retry] [Details]

- Theme counts use the readable total: "4 of 6 participants", never "of 8".
- When a failed transcript is recovered, extract its quotes, then offer **Update themes with 7 transcripts**. Don't silently rewrite a summary they may already be quoting; the update is a new run.
- **Readable but no matching quotes** is not a failure. Show "0 relevant quotes" and include it in the denominator.
- **Only 1 readable:** allow it, but say "Single interview, not a cross-interview theme".
- **0 readable:** skip writing and go to Failed with per-file reasons.
- **No quotes anywhere:** say so and offer Edit. Don't generate themes.

## Details that are easy to miss

- **Leaving the panel** doesn't cancel the run. Returning shows its current state.
- **Double submit:** disable Synthesize as soon as it's pressed.
- **Streaming scroll:** follow new text only if the researcher is already at the bottom; otherwise show "Jump to latest".
- **Citations:** make a theme's quote links clickable only once they resolve to a real extracted quote.
- **Accessibility:** announce stage changes and failures through a live region, not every token. Keep focus where it is.

## What the backend needs

- A run ID, with events such as `transcript_started`, `transcript_done`, `transcript_failed`, `quote_found`, `summary_delta`, `run_done`
- Cancel by run ID
- Per-transcript results saved as they finish
- Reconnect that replays missed events
- Retry for individual transcripts

If you have to ship in stages, start with per-transcript failure handling and Stop with the question preserved. Those remove the two dead ends; streaming and run history can follow.
