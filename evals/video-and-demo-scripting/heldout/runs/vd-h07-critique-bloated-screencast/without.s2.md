The draft won't fit in 60 seconds, and it doesn't yet show a viewer how to get a result.

## Must fix

1. **The output contradicts the command.** `--format sarif` normally produces SARIF, which is JSON, not the table you describe. Drop the flag if the default output is a table, or show the SARIF file being used.
2. **The install never happens.** You say to copy the `curl` command but never paste or run it, then immediately run `kestrel-lint`.
3. **The command may fail for viewers.** It assumes they have `./kestrel.yaml` and a `src/` directory. Either show where the config comes from or remove `--config`. Cut `--strict` and `--no-color` unless the demo needs them.
4. **Reading all 16 lines will blow the time limit.** Say the totals, zoom in on one critical error, and ideally show the fix.
5. **The intro delays the demo.** Cut the greeting, "like and subscribe," and "super excited." Put any subscribe prompt on the end card.
6. **The three-year history is promised but never told.** Cut it.
7. **Don't dictate the URL.** Put `docs.kestrellint.dev/getting-started/install` on screen and say "the install page."
8. **Don't read the command aloud.** Type or paste it and say what it does.
9. **The closing list is too much.** CI caching, AST plugins, VS Code and billing permissions don't belong in this video. Point to one next step.

## Verify before recording

- **"40,000 engineering teams"** and **"12 hours every sprint"** need a source you can stand behind. "That saves" also follows a list of findings, which don't themselves show any time saved.
- **Names:** confirm that `kestrel-lint` (binary), `KestrelLint` (product) and `kestrellint.dev` (domain) are all correct.
- **Severity labels:** say "critical errors" only if the tool uses that term.
- **Screen:** replace "bottom left of your screen," since viewers' layouts differ. Use a large font and a clean shell with no tokens, private paths or internal code.

## Suggested rewrite

| Time | On screen | Voiceover |
|---|---|---|
| 0–8s | A flagged line of code | "This bug is easy to miss in review. KestrelLint catches it before you merge." |
| 8–20s | Install URL, then paste and run the `curl` command | "Grab the install command from our docs and run it." |
| 20–32s | `kestrel-lint src/` | "Then point it at your source folder." |
| 32–50s | Summary, zoom on one error, apply fix | "We get two critical errors and fourteen warnings. This one is *[plain-language problem]*, and here's the fix." |
| 50–60s | Re-run, then docs link | "Run it again, and that error's gone. Next, add it to CI using the guide linked below." |

The voiceover is about 60 words, which leaves room for typing and output. Speed up or cut the install wait in editing.

I haven't run the tool, so do a dry run on a clean machine to check that `kestrel-lint src/` works without a config and that the counts match. If it needs a config, add that step.
