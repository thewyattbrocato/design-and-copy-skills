**This draft won't fit in 60 seconds.** It's about 170 spoken words before the 16 result lines, or roughly 80 seconds at 130 words per minute. Reading those lines could easily add another minute or more.

## Fix before recording

**Would break the demo**
1. **Install never happens.** You copy the `curl` command, then run `kestrel-lint` without ever pasting or running the install.
2. **The command probably won't show a table.** SARIF is a JSON format, so `--format sarif` shouldn't produce the table you describe. Drop the flag for the on-screen run, or check what your tool actually prints.

**Cut**

3. **The greeting, like/subscribe and company journey.** They use up the opening before viewers see anything useful.
4. **The spoken URL.** Show it on screen and link it below.
5. **The spoken command.** Show it being typed and say what it does.
6. **Reading all 16 lines.** Zoom in on one critical error.
7. **The "next section" list.** CI caching, plugins, VS Code and billing belong in other videos.

**Rephrase or verify**

8. **"Bottom left of your screen."** The viewer's layout may differ.
9. **"As you can see… right here."** This tells non-visual viewers nothing. Say the result instead.
10. **"40,000 engineering teams" and "12 hours every sprint."** Confirm you have a source for each. I left both out below.
11. **Captions and transcript.** The draft plans for neither.

## 60-second version

| Time | Visual | Voiceover |
|---|---|---|
| 0:00–0:08 | Finished results, critical errors highlighted | "Two critical errors are hiding in this source folder. Here's how to find them with KestrelLint." |
| 0:08–0:20 | Install page (URL visible), copy the command, paste and run it | "Start by installing it. Copy the curl command from our install guide, then run it in your terminal." |
| 0:20–0:34 | Zoomed terminal: `kestrel-lint --config ./kestrel.yaml --strict --no-color src/` | "Now point it at your source folder, using your project's config." |
| 0:34–0:50 | Results summary, then zoom on one critical error | "The run finds fourteen warnings and two critical errors. Start with the critical ones. This one is [issue], in [file], at line [number]." |
| 0:50–1:00 | End card with install link | "Install it, run it on your own code, and fix what's critical first. The guide's linked below." |

That's about 90 spoken words once the placeholders are filled, which leaves room for typing and pauses.

**Before you record:** do a clean-machine run to confirm the install, config file, flags and result counts. If you speed up or cut the install or scan, label it on screen.
