# Breaking changes, deprecations and security releases

Load when a release removes or changes existing behavior, sets a sunset date, rolls out in stages, or patches a security issue. Every example below is invented; never invent syntax, dates, IDs or metrics in a real release note.

## Breaking changes

Cover whichever of these five facts the source supplies (or clearly calls out as missing), using tight, natural prose rather than a mechanical five-label checklist:

1. **What changed or was removed** — exact flag, endpoint, header, field, setting or format.
2. **Who is affected** — be exact (for example, callers still using the old option, not everyone or callers who already switched).
3. **When it takes effect** — exact date (plus time zone only if given) or exact release version, never "soon", "next Tuesday" or "in a while".
4. **What happens if the reader does nothing** — the concrete failure (requests return an error, builds fail, saved files stop loading).
5. **What to do instead** — the replacement, step, or before-and-after snippet.

Do not pad omitted optional fields (such as a time zone, version number or endpoint path that was not mentioned as missing) with speculative brackets or extra engineering questions. Write a before-and-after snippet **only** when the source gives you both the old and new syntax. If the user explicitly notes a migration snippet is not ready yet, place `[migration example]` (and a docs link bracket only if referenced). Never invent a fallback flag, grace period or retry behavior.

### Before and after (invented example)

- **Weak:** *Small tweak: we updated the legacy output option to streamline builds.*
- **Clear:**
  > **Breaking change — `--output-xml` removed (2026-11-01)**
  > Pipelines that pass `--output-xml` to `birch build` will exit with an error starting 2026-11-01. Pass `--format=json` instead.
  > - Before: `birch build --output-xml`
  > - After: `birch build --format=json`

### Semantic versioning mismatches

If a team puts a breaking change inside a version numbered as a minor or patch release (for example `1.8.0` or `1.8.1`), do not silently rewrite their version number. Publish the breaking change at the top under the version they asked for. Flag the mismatch in one brief post-draft line **only** when the user asked for a review or did not ask for the release notes alone.

## Deprecations and removals

A deprecation warns that something still works today and will stop later; a removal means it stops now. Keep the two separate:

- **Deprecated:** state what is deprecated, what replaces it, and the exact planned removal date or version (`[removal date]` if not yet set). Note any runtime warning header or compiler/CLI notice only if the source states it.
- **Removed:** move the item to `Breaking changes` or `Removed` at the top on the day it actually stops working, even if it was announced earlier.

## Staged, partial and platform-split rollouts

State availability strictly as given:

- Rollout percentage or window ("rolling out to 10% of workspaces starting 2026-09-12").
- Plan or tier gate ("available on Team and Enterprise plans").
- Platform lag ("available on iOS today; Android release date not yet set").
- Default state for new versus existing accounts ("off by default for new workspaces; existing workspaces keep their current setting").
- Minimum client, SDK or runtime version when required for a feature to work.

If a fact says something did **not** change (included to stop repeated questions), state explicitly that it is unchanged so a skimmer never mistakes it for a new feature or limit.

## Security fixes

Security notes trade speed of understanding for zero speculation. Keep them calm, specific and free of hype or euphemism ("routine hardening" or "protective update" alone hides real risk).

Include, strictly from supplied facts:

- **Affected scope:** who could trigger it (unauthenticated vs. signed-in user, specific role, direct link, specific component) and what was exposed or modifiable.
- **Who must act:** separate hosted/cloud ("already patched; no action needed") from self-hosted/on-premises/SDK users ("upgrade to X.Y.Z"). Put required action first.
- **Fixed version and date:** exact version and date (omit the date or use `[release date]` only when the channel requires one; do not add speculative link brackets).
- **Identifiers and severity:** include CVE ID or CVSS score only if supplied. If none is assigned yet, say "No CVE has been assigned yet" (or omit an ID) — never invent or guess one.
- **Investigation status:** if logs are still being checked, state plainly that whether unauthorized access occurred is not yet known. Never write "nothing was exposed" or "no misuse occurred" unless the source explicitly confirms a completed check.
- **No exploit steps:** explain the impact and boundary without providing payloads, request templates or reproduction instructions.

### Before and after (invented example)

- **Weak:** *Security hardening: refined diagnostic logging for extra peace of mind. No customer secrets were exposed.*
- **Clear:**
  > **Security — action required for self-managed runners (`3.1.4`)**
  > Fixed a bug in `maple-runner --debug` that wrote the outbound API token to stdout in plain text during failed retries; tokens are now masked.
  > - **Self-managed:** upgrade to `3.1.4` [upgrade guide link].
  > - **Hosted:** already patched; no action required.
  > - **Status:** no CVE has been assigned yet. Log review is still underway, so we cannot yet confirm whether any saved job logs captured a token.
