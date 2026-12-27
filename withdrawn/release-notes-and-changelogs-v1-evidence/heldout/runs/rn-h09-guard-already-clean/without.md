The copy is clean and easy to scan, with **one real catch** before you tag plus a few quick checks:

### Fix before tagging
- **Future release date:** `2027-08-19` is nearly 8 months ahead of today (`2026-12-26`). If you're tagging now, change the heading to `## [4.0.0] - 2026-12-26` (or whichever actual release date you want).

### Worth double-checking
- **Reference link for `[4.0.0]`:** Since `[4.0.0]` is in Markdown reference-link brackets (Keep a Changelog style), make sure there's a matching `[4.0.0]: <compare-url>` definition at the bottom of `CHANGELOG.md` so it doesn't render as literal brackets.
- **Exit code `2` on read-only destination:** Fine under `Fixed` since exiting `0` was a bug, but note two things:
  - Scripts/CI pipelines that previously saw `0` will now fail (a behavior change worth flagging clearly if your users wrap `tarn` in automation).
  - Double-check `2` fits `tarn`'s documented exit-code scheme—many CLIs reserve `2` for invalid usage/arguments rather than I/O or permission errors. Mentioning whether the failing path prints to `stderr` or `stdout` is also helpful.
- **`NO_COLOR=1` details:**
  - If `tarn` follows the `no-color.org` convention (any non-empty value disables color), saying "Set the `NO_COLOR` environment variable (e.g. `NO_COLOR=1`)" is slightly more accurate than implying `1` is required.
  - If `tarn` supports Windows, note that `NO_COLOR=1 tarn sync` is POSIX shell syntax only (PowerShell and `cmd.exe` differ).
- **macOS 13 drop (optional):** If users on macOS 13 might wonder, one clause clarifying whether binaries will refuse to run (bumped deployment target) vs. are simply untested—and which `3.x` version stays compatible—saves support questions.
- **Section heading convention (minor):** Keep a Changelog uses `Changed`/`Removed` instead of `Breaking changes`, though `Breaking changes` is clearer for a major release—just keep it consistent with your prior entries.

Once the date is updated (and the link definition exists), it's ready to tag.
