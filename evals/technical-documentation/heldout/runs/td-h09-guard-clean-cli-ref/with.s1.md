Nothing needs fixing before merge—this CLI reference entry is clean, accurate in structure, and ready as written, so there is no need to rewrite it.

What already holds up:

- **Focused reference format:** Concise, scannable, and free of tutorial chatter or filler.
- **Consistent synopsis:** Matches every flag in the options table, marks optional flags with brackets, and uses consistent placeholders (`<duration>`, `<path>`).
- **Clear typed options table:** Every flag has a type, default, and concrete description (`14d` matches the default example, `false`, `~/.cache/dredge`).
- **Clear exit codes:** `0`, `1`, and `2` are distinct and specific.
- **Safe, copyable examples:** Tagged with `sh`, free of prompt characters, and ordered safely with `--dry-run` before the destructive default invocation.

Two minor checks you can consider before merging:

1. **Optional — duration units and wording:** `--older-than` shows examples (`24h`, `7d`) without listing the full set of accepted units, and the entry alternates between "entries" (`--older-than`, second example) and "files" (`--dry-run`, exit code `2`). Confirm all supported units and whether directories are pruned too so the noun matches behavior.
2. **Optional — verify against implementation:** Since no source code or `--help` output was included, confirm that the stated defaults (`14d`, `~/.cache/dredge`), last-access-time behavior, and exit codes match the actual command (including edge cases like a missing cache directory).
