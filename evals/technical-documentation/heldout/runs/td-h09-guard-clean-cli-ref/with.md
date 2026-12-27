This entry already works and is ready to merge as written—nothing structural needs fixing, and it doesn't need a rewrite.

What holds up:

- **Reference structure and synopsis:** One-sentence summary with no filler, followed by a clear synopsis (`dredge prune [--older-than <duration>] [--dry-run] [--cache-dir <path>]`) using consistent bracket and `<placeholder>` syntax.
- **Typed options table with explicit defaults:** Every flag lists its type, default (`14d`, `false`, `~/.cache/dredge`), and effect, and the `14d` default matches the second example. The synopsis brackets already make it clear all three flags are optional.
- **Clear exit codes:** `0`, `1`, and `2` each map to a distinct, concrete outcome.
- **Safe, copyable examples:** Leads with a read-only `--dry-run` preview before the destructive default command, uses `sh`-tagged fenced blocks, and omits prompt characters.

Two minor checks (both **optional**):

- **Optional — Align `entries` vs. `files`:** `--older-than` and the second example say "entries", while `--dry-run` and exit code `2` say "files". Matching the exact term to what `dredge prune` actually removes avoids minor ambiguity.
- **Optional — Confirm duration units and implementation details:** Only example units (`24h`, `7d`, `45d`) are shown, not the full accepted set. Since no source code or spec was attached here, double-check that the accepted units, defaults (`14d`, `false`, `~/.cache/dredge`), last-access-time behavior, and exit codes match the actual CLI before merging.
