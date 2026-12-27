# Copperbin Release Notes — [Version] (December 27, 2026)

[Optional: Deploy time and time zone, plus whether users should expect downtime or no interruption.]

### Updated
- **[Report name] CSV export** *(2e50a44)* — Added `[column name(s)]` to the `[report name]` CSV export. `[If column order changed or scripts/formulas may break, note where the new columns appear and what users need to update.]`

### Changed
- **Authentication timeout** *(4d8b20e)* — Updated the timeout for `[web sessions / API tokens / SSO / other]` from `[old value]` to `[new value]`. `[If active users will be signed out or need to re-authenticate, state that clearly here.]`

### Fixed
- **[Export name/type]** *(9a3f1c2)* — Fixed an issue where `[brief symptom of what broke before]`. `[If previously generated or failed exports need to be re-run, note that here.]`

### Include only if previously shipped or announced
- **Webhook retries rolled back** *(6b77d10)* — Removed `[webhook retry behavior]` that was `[added in version/date]`. `[State how failed webhooks are handled now and whether users need to retry manually.]`

---

*Intentionally left out of the draft above pending dev answers: `f019c88` (`wip billing hook`) and `7c11e9a` (`bump deps`).*

## Questions to ask the devs before publishing

### Deploy blocker — confirm first
- **`f019c88 wip billing hook`** — Should this actually ship tomorrow? Is it incomplete, dead code, or gated behind a flag? Could it trigger, skip, or double-run anything in live billing or webhooks? If it's unfinished and unflagged, confirm whether it's being pulled before deploy (and definitely keep it out of public notes).
- **Full diff check** — Is this 6-commit list everything going to production since the last release, or are commits/PRs missing?

### Details needed per commit
- **`9a3f1c2 fix export`** — Which export? What was broken (crash, timeout, missing rows, wrong format, permissions), and who was hit? Do users need to re-run exports made before the deploy?
- **`4d8b20e update auth timeout`** — Did the timeout increase or decrease, from what value to what value? What does it apply to (web sessions, mobile, API tokens, OAuth, SSO)? Will existing logged-in users be signed out on deploy?
- **`2e50a44 add csv cols to report`** — Which report, and what are the exact column names and meanings? Were they appended at the end or inserted mid-file (could fixed-position parsers, scripts, or spreadsheet formulas break)? Are existing scheduled/saved reports affected?
- **`6b77d10 Revert "add webhook retry"`** — Was `"add webhook retry"` ever deployed to production or announced? If yes, why was it reverted, what happens to failed deliveries now, and is there a plan to re-ship it? (If it never shipped, omit it from the notes.)
- **`7c11e9a bump deps`** — Routine maintenance, or a security fix / breaking change? Are there any CVEs, changed minimum browser/runtime versions, or SDK/API impacts users need to know about? (If routine with no user impact, omit or summarize as general maintenance only if you normally list that.)

### Release logistics
- What is the release version/tag, deploy window (with time zone), and expected downtime?
- Do any help docs, CSV schemas, or API docs need updating when this goes live?
- Is there a rollback or support contact to mention if `[auth timeout / CSV columns / webhook revert]` breaks a customer workflow?

*Drafted notes contain placeholders only — do not publish until the devs confirm `f019c88` and fill every `[bracketed]` item.*
