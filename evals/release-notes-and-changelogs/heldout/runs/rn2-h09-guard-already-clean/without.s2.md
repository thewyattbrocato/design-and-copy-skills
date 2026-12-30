Hold off on tagging — a couple of things jump out right away, plus a few clarifications worth making for upgraders.

### Fix before tagging
- **Future release date (`2027-10-05`):** Today is `2026-12-28`, so that date is over 9 months in the future (probably meant `2026-12-28` if you're tagging today).
- **Node 20 is already EOL:** You're dropping Node 18 (EOL `2025-04-30`), but **Node 20 also hit EOL on `2026-04-30`**. For a fresh major release, consider bumping the floor to a supported LTS line — **Node 22** (Maintenance LTS, EOL `2027-04-30`, though that's only ~4 months away), **Node 24** (Maintenance LTS, EOL `2028-04-30`), or **Node 26** (Active LTS, EOL `2029-04-30`). If requiring Node 20+ is intentional, it's worth knowing you're pinning the minimum to an EOL version (and make sure `engines.node` and CI match).

### Worth clarifying for upgraders
- **Exit code `0` → `1` on invalid JSON config (`### Fixed`):** It's a genuine bug fix, *and* it's a breaking behavior change for any CI job currently passing with a malformed config file. Consider noting that impact (or cross-referencing it under Breaking changes). Also double-check whether `1` is intentional for config errors if your CLI uses `1` for lint failures (`2` is a common convention for config/runtime errors).
- **`--quiet-errors` → `--log-level=silent`:** Double-check semantic equivalence — the names imply `--quiet-errors` only silenced errors, while `--log-level=silent` likely suppresses warnings/info/summaries too. Clarify whether `--log-level=silent` leaves structured output (e.g., `--format=sarif`) intact, and add `--log-level` under `### Added` if it didn't exist in `1.x`.
- **`--format=sarif`:** Consider naming the SARIF spec version (e.g., `2.1.0`) and confirming it writes to stdout, which helps CI integrators.

### Minor polish
- **Reference link:** `[2.0.0]` uses markdown link syntax — make sure you have `[2.0.0]: <repo>/compare/v1.x.y...v2.0.0` at the bottom of the file, or drop the brackets.
- **Section naming:** `### Breaking changes` is totally readable for a major release, though if you follow strict Keep a Changelog conventions the sections are `### Changed` and `### Removed`.
- **Tense:** "when the config file **contains** invalid JSON" matches the tense of the other entries slightly better than "contained."

*(Note: I only reviewed the snippet — double-check `package.json`, CI Node matrices, and CLI help text match what's written here before tagging.)*
