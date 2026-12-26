# Synthesize themes: interaction spec

**Assumptions:** the backend can report progress per transcript, send quotes before the summary is written, and cancel a run. The 8 transcripts are fixed once a run starts.

The core change is to replace the spinner with real intermediate results. Parsed transcripts and matching quotes are useful before the summary exists, and keeping them makes stop, edit and retry cheap.

## Layout

The order stays the same in every state, so nothing jumps around.

```
┌ Question ─────────────────────────────── [Edit] ┐
│ "Why do trial users stall during setup?"        │
├ Transcripts (8) ───────────────────────────────-┤
│ [P1 ✓] [P2 ✓] [P3 ⚠] [P4 ✓] [P5 …] ...         │
├ Status line ─────────────────────────── [Stop] ─┤
│ Finding quotes · 5 of 8 read · 1 couldn't be read
├ Results ───────────────────────────────────────-┤
│ Themes (fills in)          │ Quotes (fills in)  │
└─────────────────────────────────────────────────┘
```

(Sample data.)

## States

| State | What the researcher sees | Controls |
|---|---|---|
| **Draft** | Question box, 8 transcript chips, "Answers use only these transcripts." Unreadable files are flagged here if already known. | **Synthesize** (⌘↵), remove or add chips |
| **Starting** (immediately on submit) | Question locks into its header. All chips show as queued. | **Stop**, **Edit** |
| **Reading** | Each chip turns ✓ or ⚠. "Reading transcripts · 3 of 8." | **Stop**, **Edit** |
| **Finding quotes** | Quotes appear in the quote column as found, each with participant and timestamp. | **Stop**, **Edit**, open a quote in its transcript |
| **Writing** | Themes stream in one at a time, each linked to its quotes. | **Stop**, **Edit**, open quotes |
| **Complete** | "Based on 8 of 8 transcripts." | **Copy**, **Edit question**, **Run again** |
| **Complete, partial** | "Based on 6 of 8 transcripts," with the two named. | **Retry 2 failed**, **Copy**, **Edit question** |
| **Stopped** | Everything received so far, labelled "Stopped. Incomplete." | **Finish**, **Edit question**, **Discard** |
| **Interrupted** (network, timeout, server error) | Partial results stay. "Connection lost while writing themes." | **Resume**, **Edit question** |
| **No matches** | "No relevant passages found in the 6 transcripts read." | **Edit question**, **Change transcripts** |
| **Nothing readable** | Each file with its reason. The question is preserved. | **Retry**, **Replace files** |

While running:
- **Slow runs:** past about 45 seconds, add "Taking longer than usual." Keep Stop available and don't fake progress.
- **Scrolling:** auto-scroll only if the researcher is already at the bottom. Otherwise show **Jump to latest**.
- **Theme counts:** show "4 of 6 interviews" only once a theme is finished, so the number doesn't change under the reader.

## Stop

Stop takes effect on screen at once and cancels the work on the server. It needs no confirmation, because nothing is thrown away.

| Stopped during | What is kept | **Finish** does |
|---|---|---|
| Reading | Parsed transcripts | Reads the rest, then continues |
| Finding quotes | Parsed transcripts and quotes so far | Searches the rest, then writes |
| Writing | Quotes and finished themes; a half-written theme is marked "unfinished" | Writes the remaining themes from the same quotes |

**Discard** returns to Draft with the question and transcripts filled in, and offers **Undo**.

## Edit and retry

**Editing mid-run does not stop the run.**
1. **Edit** opens the question in place, prefilled. The current run keeps going underneath.
2. The buttons are **Run revised question** (⌘↵) and **Keep original** (Esc).
3. Only **Run revised question** cancels the old run. It reuses the parsed transcripts and searches for quotes again.
4. The old run, finished or not, is saved as **Version 1** in a switcher. The new one is **Version 2**. Each keeps its own question and coverage.

**Run again** repeats the same question and creates a new version. It never overwrites a result the researcher may already have copied from.

Esc stops a run only when focus is in the results. Inside the question editor it only closes the editor.

## Partial failure

**A failed transcript never ends the run.** Continue with the others.

- The chip shows ⚠ as soon as parsing fails. Clicking it gives the filename, a plain reason ("File is password-protected"), and **Retry**, **Replace file** or **Remove**.
- A persistent line sits above the themes and travels with **Copy** and export: *"Based on 6 of 8 interviews. Not included: P3, P7."*
- Theme counts use readable transcripts as the denominator: "4 of 6", never "4 of 8".
- **Retry 2 failed** parses only those two. If either succeeds, it rebuilds the themes as a new version, since new evidence can change them.
- If only one transcript is readable, show its quotes and say "Comparing themes needs at least 2 interviews."
- If a file is only partly parsed, mark it "partly read" and say which portion is missing. Don't count it as fully covered.

## Edge behavior

- **Leaving the panel** doesn't cancel the run. Returning shows its current state.
- **Double submit:** the Synthesize button is replaced by Stop, so one question can't launch twice.
- **Late events** from a cancelled run are ignored, so old text never appears in a new version.
- **Screen readers:** announce phase changes, failures and completion, not every streamed word.

## What engineering needs to provide

- A run ID, with events for transcript parsed or failed (with reason), quote found, theme started and finished, and run complete.
- Server-side cancel.
- Saved parse results and quotes per run, for Finish, Resume and edit. Without this, label the button **Restart**, not Finish or Resume.
- A check that each displayed quote matches the transcript text exactly. For research findings, a paraphrase shown as a quote is a serious error.

If you have to ship in stages, start with **partial completion**, then **Stop and Edit with the question preserved**, then **streaming quotes and themes**. The first two remove the worst dead ends without waiting for streaming.
