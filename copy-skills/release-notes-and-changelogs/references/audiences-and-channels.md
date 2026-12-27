# Audiences, channels and commit filtering

Load when splitting one release across different readers, formatting for a specific channel, or triaging a raw git log or pull-request list.

## Splitting by audience

When a single release touches different roles, give each group its own clearly labeled section containing only the items that affect them, written in their words. Do not duplicate an API endpoint inside an end-user section or a UI button tweak inside a developer changelog unless that audience actually needs it.

| Audience | What they care about | Vocabulary and detail |
|---|---|---|
| **Developers / API / SDK** | Breaking changes, deprecations, deadlines, endpoints, query params, flags, defaults, limits, exit codes, minimum runtime | Exact identifiers in code spans, before/after syntax when supplied, no UI fluff |
| **Admins / IT / Security** | Required upgrades, security patches, permissions, auth defaults (new vs. existing), retention policies, billing or rollout toggles, fleet deployment | Exact Settings paths, exact defaults, unchanged policies stated plainly when asked |
| **End users** | What they can do now, what looks or behaves differently, bugs that interrupted them, whether they must update an app | Product's visible UI terms, plain verbs, no backend service names, schema keys or HTTP details |

Keep every fact a reader needs to use a feature (such as a minimum app version and where it is installed) directly inside that reader's own section — do not strip it out and move it into another role's section. Never invent or assign an unstated duty to a role (for example, do not label a client update "Action required" for admins unless the source explicitly says admins must perform that update). If a single requirement is explicitly assigned to two roles, state each role's stated part with consistent version numbers.

## Channel patterns

- **`CHANGELOG.md` (repository file):** reverse chronological, `## [X.Y.Z] - YYYY-MM-DD` (plus `## [Unreleased]` if used), standard headings in impact order: `Breaking changes` (when present), `Security`, `Deprecated`, `Added`, `Changed`, `Removed`, `Fixed`. Omit empty headings. Keep lines scannable and free of marketing openers.
- **GitHub / package release page:** same impact order; lead with an `Action required` or `Breaking changes` callout when needed; include install/upgrade line only if supplied; keep `#PR` or contributor credit only from the source (never guess handles).
- **Web changelog / in-app feed:** plain date (month day, year), version if users recognize it, short bullets leading with what changed for the user, grouped under `Action required`, `Security`, `New`, `Improved`, `Fixed`.
- **Mobile store update text (iOS and Android):** plain consumer wording in a flat list of complete, natural sentences (skip category subheadings unless there is a breaking change or security fix), zero generic filler ("bug fixes and improvements"), strictly inside the stated character cap (counting spaces and line breaks). Always verify exact length before returning, and put any character count outside the pasted block.

## Commit and PR filtering matrix

| Source item | Action | Rule |
|---|---|---|
| New shipped feature | **Keep** | State what the user can do and any required setting, plan or platform limit. |
| Breaking change / removal | **Keep (top)** | Lead the release; include all five breaking-change elements (see `breaking-changes-and-deprecations.md`). |
| Deprecation | **Keep (near top)** | Name replacement and exact removal date or `[removal date]`. |
| Security fix | **Keep (top/near top)** | State scope, action by deployment type, CVE/log status honestly. |
| User-visible bug fix | **Keep** | Describe the broken symptom and when it occurred so affected users recognize it. |
| Add commit + matching Revert | **Drop both** | Never list a reverted feature as shipped. |
| Work in progress (`wip`, draft, half-built) | **Hold / drop** | Keep out of shipped notes; ask engineering whether it is behind a flag or merged by mistake. |
| Internal refactor, rename, formatting, lint, test fix, CI/CD, internal docs | **Drop** | No observable user change. Never translate into "improved stability" or "faster performance" without evidence. |
| Dependency or toolchain bump | **Drop (or ask)** | Omit unless the source names a user-visible or security fix; on terse commits, add one engineering question. |
| Terse or ambiguous commit (`fix sync`, `update limit`) | **Placeholder + ask** | Keep a short draft line with brackets for the missing specifics, and add a targeted question in the engineering block below the draft. |
| Performance change | **Keep only if measured/stated** | State the exact supplied measurement and scope; never invent percentages or adjectives like "lightning-fast". |

## Short before-and-after pairs (invented examples)

- **Raw commit:** `refactor: split search tokenizer helper into two modules (no behavior change)`
  - **Result:** *Drop completely.*
- **Raw commit:** `fix: date picker crashed when year < 1900 in Firefox`
  - **Result (end user):** *Fixed a crash in Firefox when entering a year earlier than 1900 in the date picker.*
- **Raw commit:** `change thumbnail width`
  - **Result (draft line):** *Updated image thumbnail width to `[new size]` (previously `[old size]`).*
  - **Result (engineering question):** *`change thumbnail width`: what are the old and new dimensions, which views are affected, and are existing uploads regenerated?*
- **Raw pair:** `feat: keyboard shortcuts for inbox` followed by `Revert "feat: keyboard shortcuts for inbox"`
  - **Result:** *Drop both; do not announce keyboard shortcuts.*
