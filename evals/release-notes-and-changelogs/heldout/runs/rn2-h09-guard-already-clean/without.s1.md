Not quite ready to tag `v2.0.0`—there are two real issues to catch first, plus a few details worth verifying against the codebase. *(Reviewing the snippet directly, since I don't have access to the repo files here.)*

### Blockers / Likely Mistakes
1. **Release date is over 9 months in the future:** `2027-10-05` vs. today (`2026-12-28`). Looks like a wrong year or placeholder date—update it to `2026-12-28` if you're tagging today.
2. **Minimum Node version (Node 20) is already EOL:**
   - **Node 18** reached EOL on **April 30, 2025**.
   - **Node 20** reached EOL on **April 30, 2026** (~8 months ago).
   - **Node 22** is in Maintenance LTS until **April 30, 2027** (~4 months away).
   - **Node 24** is in Maintenance LTS until **April 30, 2028**; **Node 26** is Active LTS until **April 30, 2029**.

   Requiring Node 20 in a brand-new major release commits you to an already-unsupported runtime from day one. Consider targeting Node 22+ or Node 24+ instead (and matching `engines.node` in `package.json`—especially if you're about to bump the major version anyway).

### Worth Checking Before Publishing
- **`--quiet-errors` → `--log-level=silent` equivalence & missing entry:**
  - The replacement looks broader than the old flag (`silent` usually suppresses info/warnings too, not just errors). If behavior differs, call that out in the migration note.
  - Double-check what `--log-level=silent` does alongside `--format=sarif` (stderr diagnostics only, vs. suppressing stdout too).
  - If `--log-level` is new in `2.0.0` rather than carried over from `1.x`, list it under `### Added` (with its accepted values).
- **Exit code `0` → `1` is a breaking behavior change in practice:** Even though it's a bug fix, CI pipelines that currently pass on invalid JSON configs will start failing. Since this is `2.0.0`, it's the right time to land it—just consider flagging the CI impact under Breaking changes as well. Also check whether `plumb` distinguishes `1` (lint errors) from `2` (invalid config / fatal errors) in its exit-code docs.
- **SARIF details:** Worth specifying the SARIF version (e.g., `2.1.0`) and whether it writes to stdout or a file so integrators know what to expect.

### Minor Formatting Notes
- **`[2.0.0]` reference link:** Make sure there's a matching `[2.0.0]: https://.../compare/v1.x.y...v2.0.0` definition at the bottom of `CHANGELOG.md` (and reset `[Unreleased]` if you maintain one).
- **`### Breaking changes` heading:** Not one of the six canonical Keep a Changelog sections (`Added`, `Changed`, `Deprecated`, `Removed`, `Fixed`, `Security`). Totally fine if that's already `plumb`'s convention, otherwise move those items under `Removed` / `Changed` with a `**Breaking:**` prefix.

The phrasing, tense consistency, and Before/After example are clean otherwise.
