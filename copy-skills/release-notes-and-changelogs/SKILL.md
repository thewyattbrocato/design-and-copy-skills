---
name: release-notes-and-changelogs
description: >-
  Use whenever you write, split, review or polish release notes, changelogs,
  patch notes, deprecation notices or app-store update summaries from commits,
  pull requests, tickets or engineering notes, in any language - "write release
  notes for this sprint", "clean up our changelog", "turn this git log into user
  updates", "how do we note a breaking change", "review these patch notes before
  shipping". Covers filtering internal noise and reverted commits, breaking
  changes and deprecations first, security patch lines, audience-split variants
  (developers, admins, end users), terse-commit drafts with engineering
  questions, and character-capped store notes. Not for launch campaigns
  (campaign-ideas), marketing launch emails (email-and-sequences), in-app outage
  banners or apologies (ux-microcopy), documentation ownership or upkeep
  (content-strategy), or full product manuals and API references.
---

# Release notes and changelogs

A release note exists so a reader can tell in seconds whether an update breaks their workflow, fixes a problem they care about, or adds something they can use. The usual failures are dumping internal commit noise onto users, burying a breaking change under small fixes, hyping a routine patch as a milestone, and guessing what a terse commit actually did. Keep what a reader can observe or must act on, and leave out everything else.

## Do not produce

- A breaking change or required action hidden at the bottom or softened as a "small tweak" or "miscellaneous update".
- Raw commit hashes, PR slugs, branch names, internal refactors, linter runs, CI tweaks or ticket numbers with no plain description of user impact — or a trailing "omitted PRs" list unless the user asked for one.
- A feature that was reverted before release, still behind a disabled flag or planned for a later date listed as shipped.
- Generic filler ("various bug fixes and improvements", "we regularly polish the app") in place of real changes.
- Hype out of proportion to the release ("excited to share", "revolutionary", "our biggest release ever", "effortless", "lightning-fast").
- An invented version number, release date, deadline, metric, customer count, CVE ID, severity score, plan tier, URL, config key or code snippet.
- Vague relative dates ("next Tuesday", "later this month", "in the near future") on a deadline or breaking change when an exact date is available or required.
- A security claim the evidence does not carry (such as "no data was accessed" before logs are checked), or step-by-step exploit details.

## When not to use

- Launch concepts, angles and campaigns: campaign-ideas, if installed.
- Marketing launch emails, newsletters and sequences: email-and-sequences, if installed.
- In-app outage banners, incident apologies, error messages and UI strings: ux-microcopy, if installed.
- Deciding whether to keep a changelog, who owns it, or keeping a docs site current: content-strategy, if installed.
- Auditing factual claims or comparisons inside broader marketing copy: honest-claims, if installed.
- General prose editing outside release logs: editing-and-cutting, if installed. First-run flows, tours and help articles: teaching-interfaces, if installed.
- Full product manuals, tutorials and API reference pages.

An existing house changelog format, supplied voice sample and stated character or word cap win over the defaults here, except where a line would state something false or hide a breaking change.

## Before you write

Identify the version (if given), release date (if given), audience (developers, admins, end users, or mixed), channel (`CHANGELOG.md`, release page, in-app feed, app store), and any hard length cap. If a single change affects technical and non-technical readers differently, plan separate sections instead of one blended list.

## Method

1. **Filter and reconcile the source list.** Read the entire list before drafting. Drop internal-only changes that readers cannot observe (refactors, formatting, test stabilization, CI config, internal docs, column renames with no API/UI effect). Cancel out paired add-and-revert commits so a reverted feature never appears as shipped. Drop both silently — do not append a list of excluded PRs or commits unless the user explicitly asked for one. Hold work-in-progress items out of shipped notes until confirmed. Treat dependency bumps as silent unless the source states a user-visible or security change.
2. **Order by reader impact.** Put what requires action or protects data first, then everything else:
   - **Breaking changes / Action required** (and **Security** fixes that require upgrading or disclose exposure).
   - **Deprecated** (still works now, will be removed later — always pair with the removal date or a placeholder).
   - **Added / New** (capabilities readers can use today).
   - **Changed / Improved** (noticeable shifts in existing behavior, with exact scope).
   - **Fixed** (what broke and when, stated plainly; keep a user's symptoms recognizable).
   Omit empty headings. For a short update of about two to five items (especially a character-capped store note) with no breaking change or security fix, skip category subheadings and use one clean flat list of complete sentences. Within a section, put the broadest or highest-impact change first.
3. **Write for the reader.** Use the product's exact UI labels, menu paths, endpoints, flags and exit codes as supplied; keep one name per concept. Write plain, complete sentences rather than fragments or decorative bold lead-ins on every bullet. Put a condition or scope before the effect ("When exporting large files, ...", "For accounts on the Team plan, ...", "On Linux, ..."). State what changed, who is affected, and what to do — never assume the reader knows internal architecture. For breaking changes and security patches, see [breaking-changes-and-deprecations.md](references/breaking-changes-and-deprecations.md).
4. **Match tone to stakes and size.** Plain and direct by default. Three small bug fixes get three short bullets, not a fanfare. Security and breaking changes stay calm, specific and free of cheer or euphemism. If the product has an explicit playful voice for low-stakes updates, match it only on the low-stakes items — never on a security fix or breaking deadline.
5. **Check against the source.** Verify every item matches a supplied fact: exact version, exact date, exact flag/field names, exact defaults, exact limits (e.g., which plans, regions or platforms, not "all"). If a user asks you to hide a breaking change, invent a benchmark or customer count, or list unshipped work as shipped, decline that part calmly in one or two lines without lecturing, and still deliver the honest release note.

## When facts are missing

Only treat a fact as missing when an ambiguous commit hides what changed, a deadline or required action lacks an essential detail, or the user explicitly asks what to confirm. When the supplied brief is self-contained (or the user says to use only the given facts and add nothing else), publish straight from it with **no** placeholders and **no** questions block.

When essential details genuinely are missing, do not stall with only questions and do not guess. Deliver the draft using visible bracketed placeholders (`[affected screen]`, `[new default value]`, `[migration example]`) **only** for the blocking gaps — never insert speculative brackets for optional extras such as a release date, version number, time zone or docs URL that the prompt did not ask for. Put a short, tightly scoped **Questions for engineering before publishing** list in a clearly separated block after the draft, covering only the ambiguities that change the wording or carry release risk (for example, whether an unfinished commit is behind a flag, whether a config default changes existing behavior, or whether a dependency update addresses a vulnerability). Never invent a long questionnaire, and never place internal questions inside a copy-pasteable customer bullet.

## Judgment calls

- **Breaking change buried or in a minor version:** default to placing it first under a clear `Breaking changes` or `Action required` heading. Keep the version number the user gave (never silently rename it). Add a one-line note about a minor or patch label only when the user asked for a review or did not request the release notes alone.
- **Dates:** default to ISO (`YYYY-MM-DD`) in `CHANGELOG.md` and spelled-out month/day/year in customer-facing notes, with an exact date on every deadline or deprecation. Change only when the user supplies a house format.
- **Internal-only releases:** default to skipping a public entry and telling the user plainly why. Offer a single optional, honest maintenance line only for teams whose cadence requires posting every cycle; never pad it with unverified "stability" or "performance" claims.
- **Unshipped or upcoming work:** default to leaving it out. Change only when the user explicitly wants a separate preview, and label it clearly as planned or upcoming with no invented date.
- **Audience split:** default to one list when every reader shares the same job (e.g., a single CLI or mobile app). Split into separate sections when developers, admins and end users need different details or vocabulary; see [audiences-and-channels.md](references/audiences-and-channels.md).
- **Ticket and PR references:** default to omitting raw IDs in end-user notes. Keep `#123` links in open-source or developer changelogs only alongside a plain description of the change, and never invent a ticket URL.
- **Security detail:** default to naming the affected scope, who must act, and what is confirmed versus still under investigation. Omit CVE IDs or severity ratings until supplied; never include exploit steps.

## If the text already works

If a supplied changelog entry is already accurate, well-ordered, specific and free of hype, say so plainly and explain why in one or two short sentences — not a bulleted breakdown. Leave it substantially intact; do not rewrite working lines for taste, add summary paragraphs, or invent new details. If one tiny check is worth flagging (such as a comparison link or a date to confirm), mark it clearly as optional in at most one line.

## Output

- **Drafting or splitting:** deliver the ready-to-publish release notes first, with nothing before them. When the source is complete, stop at the end of the notes — no divider, no summary of omitted items, no unsolicited notes or engineering questions. Add a separated **Questions for engineering before publishing** block only when genuinely ambiguous inputs or user-requested checks require it, and at most two one-line notes only when refusing an untrue/misleading ask or flagging a blocker the user asked about.
- **Internal-only release:** state the recommendation to skip first in one or two sentences, followed only by an optional single maintenance line if useful.
- **Polishing a working entry:** state that it is ready plus a one- or two-sentence reason, then at most one optional check; repeat the entry only if you changed a word.
- **Critiquing a draft:** rank findings from highest risk to lowest, quote each flagged line, say why it fails in a clause, and give a short replacement line (with brackets for missing facts) or a question to confirm. Do not rewrite the whole draft unless asked, and never invent facts to fill gaps.
- **Length caps:** treat every character cap as including spaces and line breaks. Count the final ready-to-paste block yourself (use `python3` or `wc` in a shell when available) rather than estimating, and keep any count label outside the block.
- Answer in the user's language, including headings and placeholders.

## Quick checks

- Breaking changes, required actions and security fixes appear first with exact dates, never buried or softened.
- Internal-only noise, unconfirmed WIP commits and reverted features are dropped silently (no "omitted PRs" list unless asked).
- Every name, version, date, default, metric, URL and code snippet came from the source; placeholders and engineering questions appear only for genuine blocking gaps, never on complete briefs.
- Audience vocabulary matches the reader; tone matches the real size and stakes of the release.
- Any length cap is strictly met and verified; working drafts were left alone.

## References

- [breaking-changes-and-deprecations.md](references/breaking-changes-and-deprecations.md): load when a release includes a breaking change, deprecation, removal, staged rollout, or security fix, for required fields, migration structure and phrasing checks.
- [audiences-and-channels.md](references/audiences-and-channels.md): load when splitting one release across multiple audiences, writing for a specific channel (such as app stores or `CHANGELOG.md`), or deciding whether to keep, collapse or drop ambiguous commits.
