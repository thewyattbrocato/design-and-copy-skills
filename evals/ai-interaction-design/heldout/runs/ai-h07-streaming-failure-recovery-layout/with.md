# Synthesize themes: states and controls

**Assumptions:** each transcript parses independently, and the backend can send progress events and cancel a running job. If it can't, that is the first thing to build, because most of this depends on it.

## Layout

```
Synthesize themes
[P1 ✓] [P2 ✓] [P3 ✓] [P4 ✓] [P5 ✓] [P6 ✓] [P7 ⚠] [P8 ⚠]   + Change
┌──────────────────────────────────────────────┐
│ Why do customers abandon onboarding?         │
└──────────────────────────────────────────────┘
                                      [Synthesize]
─ progress / results ──────────────────────────
```

The question and transcript chips stay visible and editable in every state. Nothing replaces the panel with a spinner.

## States

| State | What the researcher sees | Controls |
|---|---|---|
| **Empty** | "Finds themes across the selected transcripts, with supporting quotes." Two or three editable example questions | Pick transcripts, type |
| **Ready** | Chips show each file as checking, readable or unreadable | **Synthesize** (⌘↵), remove chip |
| **1. Reading** (immediately on submit) | "Reading transcripts: 3 of 8", chips updating one by one | **Stop** |
| **2. Finding quotes** | "Finding quotes: 5 of 8 searched". Quotes appear as they are found, grouped by interview | **Stop**, open quote |
| **3. Writing** | Summary streams above the quotes, theme by theme | **Stop**, open quote, Jump to latest |
| **Complete** | "Based on 8 of 8 transcripts" and the exact question asked | **Copy**, **Save**, **Edit question**, **Run again** |
| **Stopped** | Partial output, labeled by how far it got | See below |
| **Interrupted** (timeout, dropped connection) | Partial output stays: "Connection lost while writing theme 3" | **Resume** if supported, otherwise **Retry** |
| **No matches** | "No passages about [topic] found in 8 transcripts" | **Edit question** |

Show only counts that come from real events, with no estimated percentage bar. Don't pull the scroll position down once the researcher has scrolled up.

## Stop

Stop is in the same place through all three phases, also bound to Esc when focus is in the panel. It cancels the server job and takes effect on screen at once.

| Stopped during | Keep | Offer |
|---|---|---|
| Reading | Parse results | **Synthesize** |
| Finding quotes | Quotes found so far, with "Searched 5 of 8" | **Summarize these quotes**, **Search the remaining 3** |
| Writing | All quotes and text so far, marked "Stopped, summary incomplete" | **Finish summary**, **Run again** |

The incomplete label travels with anything copied or saved.

## Editing and retrying

- **The question box stays editable during a run.** Once the text differs, show **Stop and run new question** beside the running job. Typing alone never cancels anything, and Enter doesn't either.
- **A new question reuses parsed transcripts** but searches for quotes again, since old matches answered the old question.
- **Each run is kept as a version** ("1 of 2 ‹ ›") with its question, transcript set and status. A rerun never overwrites an earlier result.
- **Run again** repeats the same question and transcripts. **Edit question** puts the cursor in the prefilled box.

## Unreadable transcripts

**Catch them before submit.** Parse when a transcript is selected, so the warning appears while the researcher is still typing:

> ⚠ 2 transcripts can't be read. **Synthesize with 6**, or fix them first.

Each failed chip opens the file name, a plain reason and **Retry**, **Replace file**, **Paste text** and **Remove**.

**If a file fails during a run, keep going with the rest.** Put this at the top of the result, not in a toast:

> **Based on 6 of 8 transcripts.** P7 and P8 could not be read and are not reflected below. [View and fix]

- Theme counts use the readable total: "4 of 6 interviews", never "of 8".
- After a fix, **Update with 2 more transcripts** creates a new version. Themes and ranking may change, so don't patch the old one.
- **Partly readable** files get their own warning: "P5: only the first part could be read", with where it cuts off.
- **Only 1 readable:** allow quotes and a summary, but say that cross-interview themes aren't possible.
- **None readable:** don't run. Keep the question and show the per-file fixes.

## Trusting the answer

- Every theme links to its quotes. Clicking one opens the transcript at that passage, highlighted, with participant and timestamp.
- Quotes are verbatim from the file. Check this in code, so a paraphrase can't appear in quotation marks.
- Show disagreeing interviews under the theme rather than smoothing them over.
- Skip confidence percentages. "4 of 6 interviews" is something the researcher can check.

## Smaller cases

- **Leaving the panel:** the run continues, and returning shows its current state.
- **Taking unusually long:** add "Still working on [current step]" and keep Stop visible.
- **Double submit:** the button becomes Stop, so a second job can't start by accident.
- **Screen readers:** announce phase changes and completion, not every streamed word.

**Build order:** continuing past failed files, then Stop with an always-editable question, then phased progress. The first two remove the dead ends; the third makes the wait readable.
