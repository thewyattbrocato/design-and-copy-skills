One real catch before you tag, plus a couple of quick checks:

### Fix before tagging
- **Future release date:** `2027-08-19` is nearly 8 months ahead of today (`2026-12-26`). If you're tagging now, change it to `2026-12-26` (or hold off on tagging if that date is intentional).

### Worth double-checking
- **Exit code change on `tarn sync`:** Changing exit code `0` → `2` is clearly a bug fix, but scripts or CI checks that previously ignored/passed on `0` (or specifically checked for `1`) will behave differently. Worth verifying:
  - Code `2` matches `tarn`'s documented exit-code scheme (many CLIs reserve `2` for usage/flag errors rather than runtime/permission errors).
  - Whether the failing path goes to `stderr` or `stdout`—naming the stream helps anyone scripting around it.
  - Because exit codes are part of the CLI contract, consider a brief upgrade note if you think callers may rely on the old behavior.
- **`NO_COLOR` details:**
  - `NO_COLOR=1 tarn sync` only works as written in POSIX shells (`bash`/`zsh`/`sh`). If `tarn` supports Windows, consider adding or linking the PowerShell/cmd equivalent.
  - If `tarn` follows the `no-color.org` convention (any non-empty value disables color), `NO_COLOR=1` is still a fine example—just make sure your implementation doesn't require literally `1` unless you intend to.

### Minor convention nits
- **Heading format:** Standard Keep a Changelog (1.1.0) doesn't define a `### Breaking changes` section (it groups those under `### Removed` / `### Changed`). Keeping `### Breaking changes` is completely fine for readability on a major release—just make sure it matches the rest of `CHANGELOG.md` and isn't parsed by a tool expecting strict Keep a Changelog headings.
- **Compare link:** Since you're tagging `v4.0.0`, remember to add the `[4.0.0]:` compare link (e.g. `v3.x.y...v4.0.0`) at the bottom of `CHANGELOG.md` if your file uses link references.

### What looks good
- The major version bump (`4.0.0`) is right for both breaking changes.
- The `Before`/`After` migration example for `--no-color` is clear and scannable.
- The macOS 13 drop and `tarn prune --dry-run` entries are concise and unambiguous.

If you're tagging today, the minimum edit is changing the header line to:

```markdown
## [4.0.0] - 2026-12-26
```
