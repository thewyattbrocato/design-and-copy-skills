This entry is ready to merge—nothing needs fixing, and I am leaving it as written.

What already holds up:

- **Single document type:** Pure CLI reference—concise, scannable, and free of tutorial chatter or filler.
- **Synopsis and typography:** Leads with the exact command syntax using conventional brackets for optional flags, consistent placeholder syntax (`<duration>`, `<path>`), and code formatting throughout, matching the options table 1-to-1.
- **Typed options table:** Every flag lists its type, default (`14d`, `false`, `~/.cache/dredge`), and concrete effect in present-tense prose.
- **Clear exit codes:** `0`, `1`, and `2` are distinct and map to specific outcomes.
- **Safe, copyable examples:** Uses tagged `sh` blocks with no prompt characters, and leads with the read-only `--dry-run` preview before the destructive default invocation.

Two minor optional checks before merging:

- **Optional — Verify values against the implementation:** No source code or spec was attached, so confirm that `14d`, `~/.cache/dredge`, exit codes `0`/`1`/`2`, and "last access time" (rather than modification time) match the actual `dredge` binary.
- **Optional — Add a `Required` column:** All three flags are already unambiguously optional from the synopsis brackets and defaults, so only add a `Required` column if other CLI reference entries in your repo use one.
