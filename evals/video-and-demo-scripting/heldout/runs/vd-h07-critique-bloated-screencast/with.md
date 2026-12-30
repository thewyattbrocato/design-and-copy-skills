**Don't record this draft yet.** It has about 170 spoken words before the 16 result lines, which is roughly 80 seconds or more at a screencast pace. Reading the lines would likely push it past two minutes.

## Fix before recording

**Accuracy**
1. **The output may not match the command.** `--format sarif` normally produces SARIF (JSON), not a table. Run the exact command and record what it really prints. If you want a table, change or drop the flag.
2. **Installation is missing.** You copy the `curl` command but never run it, then run `kestrel-lint` as if it were installed.
3. **"12 hours every sprint" needs a source.** It also has no clear referent, since "that" follows reading lines aloud. Cut it unless you can say who measured it and how.
4. **"40,000 engineering teams" needs verification.** Even if true, it doesn't help in a 60-second how-to.

**Structure**

5. **The opening is all preamble.** Cut the greeting, like/subscribe, excitement and three-year history. Open on the results.
6. **The ending adds four new topics** (CI caching, AST plugins, VS Code, billing). Move them to other videos and end on one action.

**Narration**

7. **Don't spell out the URL.** Show it on screen and put the link in the description.
8. **Don't read the command or its flags.** Show it, and say what it does.
9. **Don't read all 16 lines.** Give the totals and explain one critical error.
10. **Drop click directions** such as "open your browser" and "bottom left of your screen".
11. **Replace "as you can see right here"** by saying what's there, so listeners who can't see the screen get it too.

## Suggested 60-second script

| Time | Visual | Voiceover |
|---|---|---|
| 0:00–0:08 | Finished results, critical errors highlighted | "Sixteen findings, and two of them are critical. Here's how to get this view of your own code." |
| 0:08–0:20 | Install page with short URL callout; run `[install command]` | "This is KestrelLint, a static analyzer. Install it with one command from our getting-started guide." |
| 0:20–0:35 | Type `kestrel-lint --config ./kestrel.yaml --strict src/` | "Next, point it at your source folder, using your project's config. Strict mode is on." |
| 0:35–0:50 | Results appear; hold, then zoom on one critical error | "The results show fourteen warnings and two critical errors. Start with the critical ones. This one is `[problem]`, in `[file]`." |
| 0:50–1:00 | End card with install link | "Run it on your own project. The install guide is linked below." |

The voiceover is about 85 words including short placeholder fills, which leaves room for typing and pauses.

**Before you record:**
- **Check the run:** confirm the command without `--format sarif` prints this view with these counts, and fill the placeholders. If the install or scan wait is cut or sped up, label it on screen.
- **Prepare the extras:** add captions and a transcript, and use a large terminal font. Consider removing `--no-color` if color would make the critical errors easier to spot.
