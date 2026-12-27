Not quite ready to tag — there is one clear error and one major runtime-support trap to check first (plus a few smaller items). Since this workspace is empty, I couldn't cross-check against `plumb`'s source or `package.json`.

### Fix or confirm before tagging
1. **Release date is in the future (`2027-10-05`)**: Today is `2026-12-26`, so `2027-10-05` is over nine months ahead. Update it to `2026-12-26` (or the actual tag date).
2. **Minimum Node version (Node 20) is already EOL**: Node.js 20 reached End-of-Life on **April 30, 2026**, so shipping `2.0.0` with "Node 20 or newer" sets your new major floor on an unmaintained runtime. (For context: **Node 22** hits EOL on **April 30, 2027**, **Node 24** on **April 30, 2028**, and **Node 26** on **April 30, 2029**.) Keeping Node 20 for wider compatibility is fine if intentional, just make sure it's a deliberate choice and matches `engines.node`.

### Worth double-checking
3. **Invalid-JSON exit code (`0` → `1`) can break CI**: It's fair to list a bug fix under `### Fixed`, and since this is already a major bump you're covered on SemVer, *but* pipelines with malformed JSON that were silently passing will now fail. Consider calling out the CI impact or moving it under `### Breaking changes`. Also verify `1` matches your exit-code contract (some CLI linters use `1` for lint failures and `2` for config/usage errors).
4. **`--quiet-errors` vs `--log-level=silent` equivalence**: `--log-level=silent` usually suppresses *all* output (info, warnings, and errors), whereas `--quiet-errors` sounds narrower. If their output differs, spell that out in the migration note. If `--log-level` is new in `2.0.0`, mention it under `### Added` too.

### Minor polish
5. **Keep a Changelog heading compatibility**: `### Breaking changes` reads well for humans, though strict Keep a Changelog parsers only recognize `Added`, `Changed`, `Deprecated`, `Removed`, `Fixed`, and `Security`. If automation parses `CHANGELOG.md`, split those entries into `### Removed` and `### Changed` (e.g., with a `**Breaking:**` prefix).
6. **Link reference for `[2.0.0]`**: Make sure there is a matching `[2.0.0]: <compare-url>` definition at the bottom of `CHANGELOG.md` so it renders as a link instead of literal brackets.
7. **`--format=sarif` wording**: If `plumb` already has another machine-readable format (like JSON), "for machine-readable output" reads as if SARIF is the first — naming the schema/use case (e.g., SARIF version or code-scanning/CI integration) is clearer.
