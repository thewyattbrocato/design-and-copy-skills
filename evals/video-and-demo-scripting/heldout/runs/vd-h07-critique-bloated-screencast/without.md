**This draft isn't ready to record.** It would run well past 60 seconds, and the demo has gaps that would show on camera.

## Demo bugs (fix first)

1. **Install is never run.** You copy the `curl` command, then jump to running the linter. Show the paste, the run and the success message, or start with it already installed.
2. **The output won't match the narration.** `--format sarif` normally produces JSON, not a table. Drop the flag, or check what your tool actually prints.
3. **"Critical errors" may not exist.** SARIF's levels are `error`, `warning` and `note`. Use whatever label the real output shows.
4. **`--no-color` hurts a screencast.** Color helps viewers spot the errors.
5. **Unexplained prerequisites.** `./kestrel.yaml` and `src/` appear from nowhere. Say it's a sample project with a config already in place.
6. **Check the names and flags.** The product is "KestrelLint", the command is `kestrel-lint`, and the docs domain is `kestrellint`. That may be correct, but run the exact command on a clean machine, including `--strict`, and confirm the counts.

## Time and pacing

7. **Far too long.** With the URL and command spoken aloud and 16 results read out, I estimate 2 minutes or more. Aim for about 120–140 words, leaving room for on-screen action.
8. **Cut the intro.** "Welcome back", "like and subscribe" and "super excited" delay the demo. Put any subscribe prompt on the end card.
9. **Cut the company history.** It promises a three-year story that a 60-second demo won't tell.
10. **Don't spell out the URL.** Show it on screen and link it in the description.
11. **Don't read the command or the results aloud.** Say what they do, and highlight one or two findings.
12. **Cut the roadmap.** CI caching, AST plugins, VS Code and billing don't belong here. Use one call to action.

## Claims and wording

13. **"12 hours every sprint"** has no source, and "that" doesn't refer to anything shown. Cut it, or cite who measured it and how.
14. **"40,000 engineering teams"** needs to be verified and current. "Relied on by" is stronger than "downloaded by", so make sure the data supports it.
15. **"Bottom left of your screen"** depends on the viewer's layout. Say "in your terminal".
16. **"As you can see on the screen right here"** is filler. Zoom or highlight instead.

## Suggested script

| Time | On screen | Voiceover |
|---|---|---|
| 0–8s | Sample project open | "KestrelLint finds problems in your code before they ship. Here's how to try it." |
| 8–22s | Docs URL, paste install command, success message | "Copy the install command from our docs and run it in your terminal." |
| 22–35s | Run `kestrel-lint --config ./kestrel.yaml --strict src/` | "Point it at your config and source folder. Strict mode applies tighter checks." |
| 35–52s | Results, zoom on one error | "We get 2 errors and 14 warnings. This one shows the file, the line and what's wrong." |
| 52–60s | End card with docs link | "Try it on your own code. The link's below." |

Before recording, confirm that strict mode does what the script says and that the output really shows file, line and explanation. If installation takes more than a few seconds, cut or speed up the wait and label it.
