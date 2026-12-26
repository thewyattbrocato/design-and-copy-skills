# Synthesize themes: interaction spec

Three rules drive the design: **show work as it arrives, never discard finished work, and always say which transcripts an answer is based on.**

## Panel layout

```
┌ Synthesize themes ───────────────────────────────┐
│ Question  [Why do users abandon onboarding?    ] │
│ 8 transcripts selected ▾                  [Stop] │
├──────────────────────────────────────────────────┤
│ ✓ Read 6 of 8  ● Finding quotes  ○ Summarizing   │
│ ⚠ 2 couldn't be read · Details                   │
├──────────────────────────────────────────────────┤
│ Summary (streams here)                           │
├──────────────────────────────────────────────────┤
│ Quotes, grouped by transcript                    │
└──────────────────────────────────────────────────┘
```

The question and primary button stay in the same place in every state. Replace the centered spinner with the stage line.

## States

| State | What the researcher sees | Controls |
|---|---|---|
| **Draft** | Empty or prefilled question, selected transcripts | **Synthesize** (disabled until there's a question and at least one transcript) |
| **Starting** (immediately on submit) | Question stays visible, 8 transcript rows marked "Queued" | **Stop** |
| **Reading** | Each row changes to Reading, Read, or Couldn't read. "Read 3 of 8" | **Stop**, edit question |
| **Finding quotes** | Quotes appear under each transcript as found. "12 quotes from 4 transcripts" | **Stop**, edit, open a quote in context |
| **Writing** | Summary streams above the quotes, labeled "Draft, still writing" | **Stop**, edit, open quotes |
| **Complete** | Final summary, "Based on 8 of 8 transcripts" | **Copy**, **Export**, **Rerun**, edit |
| **Complete, partial** | Same, with "Based on 6 of 8" and the two names | Above, plus **Retry 2 failed** |
| **Stopping** | "Stopping…", with the button disabled | None on the run |
| **Stopped** | Everything received so far, labeled by where it stopped | See below |
| **No matches** | "No relevant quotes found in the 6 transcripts read" | **Edit question**, **Retry failed** |
| **Failed** | What failed, with any finished work kept | **Retry**, edit |

Don't show a percentage bar or countdown unless you can estimate accurately. After about 30 seconds, add "Taking longer than usual" and leave Stop available.

## Stopping

**Stop** is visible from submission to completion, and `Esc` triggers it when focus is in the panel. It needs no confirmation, because nothing is thrown away.

| Stopped during | Keep | Offer |
|---|---|---|
| Reading | Parsed transcripts | **Resume** |
| Finding quotes | Quotes so far, marked "Search incomplete: 4 of 6 searched" | **Resume**, **Summarize these quotes** |
| Writing | Quotes and partial text, marked "Incomplete summary" | **Rewrite summary** (reuses the quotes) |

Stop must cancel the work on the server, not just hide it. Ignore any late events from a stopped run.

## Editing and retrying

The question field stays editable during a run. Typing does **not** interrupt anything.

- Once the text differs, show **Stop and run new question** (`Cmd+Enter`) and **Revert**. The **Stop** button remains.
- If the run finishes while they're still typing, keep their edit, and label the result with the question that produced it.
- A new question reuses the parsed transcripts, then searches for quotes again.
- Each submission is a saved run: `‹ Question 2 of 3 ›`. A rerun never overwrites an earlier answer.
- **Rerun** uses the same question and creates a new run.
- Changing the transcript selection behaves like editing the question.

## Partial failure

A file that can't be read is a warning, not a request failure.

- **Flag it as soon as it happens**, and keep going without a blocking dialog.
- **Say why and what to do**, per file: "Password protected: upload an unlocked copy", "Unsupported format: replace file", "Timed out: retry".
- **Controls per file:** **Retry**, **Replace file**, **Open**.
- **Keep the coverage label attached** to the summary, including in copied and exported text: "Based on 6 of 8 transcripts. Not included: P4, P7." Theme counts read "4 of 6", never "4 of 8".
- **Don't silently change a finished answer.** When a retry succeeds, show "P4 is now readable" with **Update synthesis**, which creates a new run.
- **If a retry succeeds mid-run**, include the file only if quote search is still going. Otherwise offer the update afterward.
- **If only 1 transcript is readable**, show its quotes and ask before summarizing: one interview can't support a cross-interview theme.
- **If none are readable**, show Failed with all eight reasons.

## Interruptions

- **Connection drops:** show "Reconnecting…", keep what's on screen, and resume from the last event. If that fails, offer **Retry** from the last finished stage.
- **Panel closed or page left:** the run continues, and reopening restores it. Only Stop cancels.
- **Double submit:** one active run per panel.

## Accessibility

- Announce stage changes, failures and completion through a polite live region, not every streamed word.
- Pair every status icon with text.
- Don't move focus or force scrolling while text streams.

## What the backend needs

This can't be done in the frontend alone if the current API returns one response:

1. A run ID and an ordered, resumable event stream (file status, quote found, summary text, done)
2. Per-file errors with reason codes
3. Server-side cancellation
4. Stored parse results and quotes, so resume, rewrite and retry skip finished work

If you need to ship in stages, start with partial success plus the coverage label, then Stop and an editable question, then streaming and resume.
