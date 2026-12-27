This entry is ready to publish as written—no rewrites needed.

Why it works:
- **Version and order:** Breaking changes lead under a major version (`4.0.0`), followed by `Added` and `Fixed`, with no empty headings and a standard `## [X.Y.Z] - YYYY-MM-DD` header.
- **Actionable specifics:** Exact flags, subcommands, OS requirement, exit codes (`0` → `2`), and a clear before/after migration for `--no-color` → `NO_COLOR=1`.
- **Clean scope and tone:** One list matched to CLI users, free of internal noise, filler, and hype.

Optional checks before tagging:
- Confirm the release date `2027-08-19`—today is `2026-12-26`, so swap it if you're tagging now.
- Add a `[4.0.0]` compare link footer if the rest of your changelog uses them.
