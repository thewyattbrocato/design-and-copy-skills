One clear blocker before you tag, plus a few quick sanity checks:

### Fix before tagging
- **Future release date:** `2027-08-19` is nearly 8 months in the future (today is `2026-12-26`). If you're tagging today, update it to `2026-12-26`.

### Worth checking / tightening
- **Exit-code change under `Fixed`:** Changing `tarn sync` from exit code `0` to `2` on a read-only destination is a bug fix, *and* a breaking behavior change for scripts/CI that previously treated that case as success. Consider noting or cross-referencing it under `Breaking changes` (and double-check that `2` matches `tarn`'s exit-code conventions rather than colliding with CLI usage errors, and whether the path goes to `stderr`). Minor tense tweak: `is read-only` instead of `was read-only`.
- **`NO_COLOR` wording & scope:**
  - If `tarn` follows the `NO_COLOR` convention (any non-empty value disables color), wording it as *"Set the `NO_COLOR` environment variable (for example, `NO_COLOR=1`)"* is more accurate than implying only `1` works.
  - `NO_COLOR=1 tarn sync` is POSIX shell syntax—if `tarn` supports Windows, consider adding or linking PowerShell/`cmd` syntax.
  - If `--no-color` was a global flag across subcommands rather than `sync`-only, say so explicitly so users don't assume it's only removed on `sync`.
- **macOS 13 drop:** Optionally mention the last version line that still supports macOS 13 (e.g., `3.x`) so users pinned to Ventura know what to stay on.

### Minor conventions check
- **Section heading:** The rest of the entry follows Keep a Changelog format (`## [4.0.0] - YYYY-MM-DD`, `### Added`, `### Fixed`), which uses `### Changed` / `### Removed` rather than `### Breaking changes`. Totally fine to keep `Breaking changes` for visibility in a major release—just verify it matches your existing `CHANGELOG.md` headings, and remember to add the `[4.0.0]` link reference at the bottom if the file uses comparison links.
- **`--dry-run` entry:** Clear and ready as written.

### Minimal tweaked draft
```markdown
## [4.0.0] - 2026-12-26

### Breaking changes
- Removed the `--no-color` flag. Set the `NO_COLOR` environment variable instead (for example, `NO_COLOR=1`).
  - Before: `tarn sync --no-color`
  - After: `NO_COLOR=1 tarn sync`
- Dropped support for macOS 13. macOS 14 or newer is now required.
- `tarn sync` now exits with code 2 (previously 0) when a destination directory is read-only. See **Fixed** below.

### Added
- Added `--dry-run` to `tarn prune` so you can preview files scheduled for deletion without removing them.

### Fixed
- Fixed `tarn sync` exiting with code 0 when a destination directory is read-only; it now exits with code 2 and prints the failing path.
```

*(Only adopt the `NO_COLOR` phrasing if `tarn` treats any non-empty value as disabling color; otherwise keep `NO_COLOR=1`.)*
