**The draft isn't ready to record: it runs well past 60 seconds and takes too long to show the product.** It's about 180 spoken words, counting the URL and command as read aloud. That's roughly 71–83 seconds at 130–150 words per minute, before the 16 result lines, typing or scan time.

## Fix before recording

1. **Opening:** Cut the greeting, like-and-subscribe and company history. Open on the scan results.
2. **URL:** Don't spell it out. Show it on screen and link it in the description.
3. **Missing install step:** You copy the `curl` command but never run it, then jump to running the linter.
4. **Output format:** `--format sarif` normally produces SARIF (JSON), not a table. Run the exact command and confirm what appears. I've assumed below that you drop the flag to get the table.
5. **Command narration:** Show the typing, and say what the command does instead of reading the flags.
6. **Results:** Don't read all 16 lines. Zoom in on one critical error and explain it.
7. **Screen directions:** Drop "open your browser" and "bottom left of your screen". Viewers can see your actions, and their layouts differ.
8. **Claims:** "40,000 engineering teams" and "12 hours every sprint" need a source. I've left both out.
9. **Ending:** Cut the four-topic preview and move those topics to other videos. End with one next step.
10. **Accessibility:** Add synced captions and a transcript, and make terminal text large enough to read on a phone.

## Suggested script (60 s, about 95 words)

| Time | Visual | Voiceover |
|---|---|---|
| 0–8 s | Finished results table, critical errors highlighted | "Two critical errors and fourteen warnings, all from one scan. Here's how to get this report." |
| 8–20 s | Paste and run the install command; short URL as a caption | "Start by installing KestrelLint. Copy the command from the install page, linked below, and run it in your terminal." |
| 20–35 s | Type `kestrel-lint --config ./kestrel.yaml --strict --no-color src/`, press Enter | "Now point it at your source folder. We're passing in our config file and turning on strict mode." |
| 35–52 s | Table appears; zoom on one critical error and hold | "Each finding appears in this table. Start with the critical ones. This one is [problem in plain words], in [file], so that's our first fix." |
| 52–60 s | Full table, then install link | "Run it on your own code. The install link is in the description." |

**Before the take:** fill in the two placeholders and check that the binary name, config path and docs domain are right. If you shorten the install or scan wait, label it on screen (for example, "sped up").
