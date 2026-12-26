# Streaming, citations and honest uncertainty

Load when designing how an AI response arrives over time, how users stop, edit or retry a turn, how claims link back to source passages, or how the interface behaves when sources are missing, stale or contradictory.

## Streaming, stopping and recovery

Waiting on a blank screen feels broken; a viewport that yanks the reader down while they check an earlier paragraph feels hostile.

- **Immediate pending state.** Acknowledge submission right away with a brief, honest phase cue ("Searching 4 attached handbooks…", "Drafting answer…") rather than fake theatrical progress steps the system is not actually performing.
- **Respect scroll position.** Auto-scroll only while the reader is already at the bottom of the thread. The moment they scroll up to inspect earlier text or a source, stop auto-scrolling and show a quiet "Jump to latest" button.
- **Always provide a Stop control.** While generating, replace or pair the send button with an explicit **Stop** button (and keyboard shortcut such as `Esc` when focus is in the thread). Stopping keeps everything streamed so far rather than wiping the turn.
- **Preserve partial output on failure.** If the connection drops or times out mid-response, keep the partial text visibly marked as incomplete, name what happened in plain words, and offer **Retry** or **Continue** without erasing the user's prompt.
- **Edit and resend earlier prompts.** Let the person edit a previous prompt in place (or fork from that turn) instead of making them copy, paste and re-specify constraints. Show clearly when an edit replaces or branches the replies below it.

## Claim-level citations and source inspection

A plain "Sources:" list tacked onto the bottom of three paragraphs does not let anyone verify whether a specific number or rule came from the cited document or was invented in between.

- **Anchor citations to the claim.** Place compact inline markers (`[1]`, or a short clickable chip naming the file and page/section) directly at the end of the sentence or clause they support.
- **Inspect without losing place.** Clicking or focusing a citation opens the matching passage in an adjacent source pane or slide-over drawer, scrolled to the excerpt with the exact quoted lines highlighted—not a raw PDF download or page 1 of a 60-page file.
- **Show document metadata.** Inside the source view, display the file title, section or page number, and last-updated date when available so the reader can catch outdated documents immediately.
- **Separate cited text from synthesis.** When a paragraph draws a conclusion across three sources or adds general framing, keep markers strictly on the supported claims so unsupported text is visibly unanchored rather than wrapped under a blanket citation.
- **Keyboard and screen-reader reachability.** Citations are real buttons or links with descriptive labels ("Source 2: Expense handbook, page 14"), and closing the source drawer returns focus to the citation that opened it.

## Honest uncertainty and missing sources

Polished prose hides mistakes better than rough prose. Counter that bias structurally instead of adding decorative numbers.

- **No invented confidence meters.** Do not display badges like a percentage confidence score or `High accuracy` unless the number comes from a real, calibrated measurement whose meaning is explained beside it. Uncalibrated scores increase blind trust when the model is wrong.
- **State what was checked when nothing matches.** If the attached sources do not answer the question, say so in the first line ("Not found in the 3 attached files."), list the sources searched, and offer concrete next moves (add another file, widen scope to all workspace folders, or rephrase). Never fill the gap with plausible-sounding guesses presented as policy.
- **Surface conflicts instead of silently picking one.** When two sources disagree (for instance, an older memo and a newer handbook), quote both excerpts side by side with their dates and titles, flag the contradiction clearly, and let the person decide which governs.
- **Call out missing inputs and assumptions.** When a request cannot be answered cleanly without a missing fact (jurisdiction, currency, plan tier), state the assumption at the top of the answer and offer a one-click way to switch it rather than burying caveats in a fine-print footer.

## Verification friction sized to stakes

Match the review cues to the cost of being wrong:

- **Low stakes** (summarizing personal notes, brainstorming titles): quiet inline citations and easy regenerate are enough.
- **High stakes** (clinical, legal, financial, compliance or external customer commitments): show explicit "Check before sending" review cues, keep source passages one click away, highlight numbers and dates for verification, and never auto-send or auto-save without confirmation.
