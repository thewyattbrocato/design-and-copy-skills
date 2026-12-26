# Synthesize themes: states and controls

I've assumed the backend can report status per transcript, send quotes as it finds them, and cancel a run. The core change is that each submission becomes a **run** that keeps its question, per-file results and output, so stopping or failing never erases anything.

## Layout

```
┌ Synthesize themes ────────────────────────────────────────────┐
│ Finds quotes in your selected transcripts and summarizes      │
│ themes. It reads nothing else.                                │
│                                                               │
│ Question: Why do trial users stall during setup?      [Edit]  │
│ [P1 ✓] [P2 ✓] [P3 ✓] [P4 ⚠] [P5 …] [P6 …] [P7 ·] [P8 ·]      │
│                                                               │
│ Reading transcripts · 3 read, 1 failed, 4 to go       [Stop]  │
│ ───────────────────────────────────────────────────────────── │
│ Quotes found so far                                           │
│  "I didn't know which file to import first." P2, 14:10        │
│  "I waited for my admin and then forgot." P3, 08:42           │
└───────────────────────────────────────────────────────────────┘
```

File chips show queued `·`, reading `…`, read `✓` (with quote count), no matches `0`, or failed `⚠`. "No matches" and "failed" must look different: one is a finding, the other is missing data.

## States

| State | What the researcher sees | Controls |
|---|---|---|
| **1. Ready** | Question box, 8 file chips, 2–3 editable example questions | Synthesize (`⌘↵`), remove or add files |
| **2. Submitted** | Immediately: question pinned, chips queued, "Starting…" | Stop, Edit |
| **3. Reading** | Chips update one by one; quotes appear as found | Stop, Edit, open any quote |
| **4. Writing** | "Writing themes from 6 transcripts"; summary streams above the quotes | Stop, Edit, open citations |
| **5. Complete** | Themes, citations, coverage line | Edit question, Run again, Copy |
| **6. Complete, partial** | As above, plus a persistent missing-files notice | Retry failed, Replace file, View reason |
| **7. Stopped** | Everything received so far, labeled "Stopped" | Resume, Run again, Edit |
| **8. Interrupted** | Partial output kept, "Connection lost while writing" | Retry |
| **9. Failed** | Question and selection intact, specific reason | Retry, Edit |

Replace the spinner with the status line and chips. Skip the percentage bar unless you can measure real progress.

While streaming, don't auto-scroll once the researcher scrolls up; show **Jump to latest**. Screen readers should hear phase changes and failures, not every token.

## Stop

Stop is visible from submission until completion, takes effect in the UI at once, and cancels the work server-side.

| Stopped during | Keep | Offer |
|---|---|---|
| Before any quotes | Question and files | Run again, Edit |
| Reading | Quotes and file statuses | **Summarize these [3]**, Resume reading |
| Writing | Quotes and partial summary, marked "Incomplete" | Finish summary (reuses the quotes), Run again |

A summary made from 3 of 8 files says so in its header. Copying any incomplete result includes that label.

## Edit and retry

**Edit** turns the pinned question into a text box, prefilled. **The current run keeps going while they type**, since they may decide the original was fine.

- **Stop and run new question** is the primary button while a run is active. After completion it reads **Run new question**.
- **Cancel edit** (`Esc`) returns to the run. `Esc` never stops a run.
- The old run stays in a **Previous runs** list with its question, status and output.
- A new question reuses parsed transcripts but searches for quotes again.
- **Run again** uses the same question and files and creates a new run. It never overwrites the old one.

## Partial failure

One bad file never kills the request. Continue with the readable ones and say so **above** the themes:

```
⚠ Based on 6 of 8 transcripts. P4 and P7 are not included.
  P4: file appears to be password-protected
  P7: no text could be extracted
  [Retry these 2]  [Replace file]
```

- Theme counts use the readable total: "4 of 6 transcripts", never "4 of 8".
- **Retry these 2** reads only the failed files. If either succeeds, generate an updated summary as a new version and keep the earlier one, because themes may shift.
- Give a specific reason only when the parser knows it. Otherwise say "Couldn't read this file."
- A truncated file counts as partial: mark its chip and say which portion was read.
- A stalled file should time out and be marked failed so the other seven can proceed.

| Edge case | Behavior |
|---|---|
| Only 1 file readable | Show its quotes; say themes across interviews can't be identified from one |
| 0 files readable | No summary; list each file and reason, offer Retry and Replace |
| Files read, no matching quotes | "No quotes about [topic] found in these 6 transcripts." List any unread files and offer Edit |
| Researcher closes the panel | Run continues; reopening shows its current state |

## Trusting the result

Each theme claim gets an inline citation such as `[P2 14:10]`. Clicking it opens the transcript at the highlighted passage. Show contradicting quotes alongside the theme they complicate, and don't add confidence percentages.

## Build order

1. Don't fail the whole request for a bad file, and show the missing-files notice.
2. Add Stop, and keep the question editable and preserved.
3. Stream file statuses and quotes.
4. Add resume, retry of failed files only, and run history.

One change beyond the panel would help a lot: **check that files parse when they're uploaded or selected.** Researchers could then fix P4 before asking a question instead of finding out mid-run.
