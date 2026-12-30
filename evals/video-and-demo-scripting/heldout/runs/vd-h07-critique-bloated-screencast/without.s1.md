**The draft won't fit in 60 seconds, and the demo may not show what the narration describes.** Reading 16 output lines aloud would likely use most of the minute by itself.

## Fix before recording

**Technical problems**
1. **Format mismatch:** `--format sarif` normally produces JSON, but the narration describes a table. Run the exact command and either drop the flag or change the narration.
2. **Missing install step:** viewers copy the `curl` command but are never told to run it.
3. **Command name:** confirm the binary is `kestrel-lint`, since the product and domain are spelled `KestrelLint` and `kestrellint`.
4. **Prerequisites:** `./kestrel.yaml` and `src/` must exist. The script never says where the config comes from.
5. **`--no-color`:** this makes errors harder to pick out on video. Remove it unless there's a reason for it.
6. **Severity labels:** check that the tool really says "critical". SARIF's standard levels are `error`, `warning` and `note`.

**Claims to verify or cut**

7. **"40,000 engineering teams":** confirm the number and that you can publish it.
8. **"Saves teams 12 hours every sprint":** nothing in the demo supports this. Cut it, or cite the source and say what was measured.

**Pacing and content**

9. **Opening:** cut the welcome, "like and subscribe" and "super excited". Start with what the viewer will get.
10. **Company history:** cut the three-year journey.
11. **Spoken URL:** show it on screen and in the description instead of spelling it out.
12. **Screen directions:** "bottom left of your screen" won't match viewers' layouts. Just show the terminal.
13. **Reading the output:** zoom in on one critical error and say why it matters.
14. **Ending:** cut the "next section" list, including billing permissions. End on one next step.
15. **No payoff:** 14 warnings and 2 errors is a count, not a benefit. Show one real problem it caught.

## Suggested rewrite

| Time | On screen | Narration |
|---|---|---|
| 0–7s | Finished results, zoomed on one error | "Catch bugs before review. Here's KestrelLint in under a minute." |
| 7–20s | Docs URL, then paste and run `curl` | "Copy the install command from our docs and run it in your terminal." |
| 20–35s | Type and run the command | "Point it at your config and your source folder." |
| 35–50s | Highlight one critical error | "We got 2 critical errors and 14 warnings. This one is [the problem], at [file and line]." |
| 50–60s | Docs link | "Try it on your own code. The link's below." |

For the command, I'd try `kestrel-lint --config ./kestrel.yaml --strict src/`. This assumes the default output is a readable table, so test it first.

Speed up or cut the install wait in editing, and do a timed read-through with the actions before recording. If you send me the real error from your demo run, I can fill in the 35–50s line.
