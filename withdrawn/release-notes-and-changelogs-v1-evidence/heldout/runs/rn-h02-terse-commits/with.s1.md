# Copperbin release notes — December 27, 2026

## New

- In the [report name] CSV export, added the following column(s): [column name(s)].

## Changed

- For [affected sign-in method, clients, or API sessions], updated the authentication timeout from [previous duration] to [new duration].

## Fixed

- When exporting [export name or type], fixed an issue where [symptom or failure users saw].

---

## Questions for engineering before publishing

- **Release details:** Confirm the exact deploy date and time zone (draft uses December 27, 2026 for tomorrow), whether to show a version number, and whether admins or developers need a separate technical section from end users.
- **CSV columns (`2e50a44 add csv cols to report`):** Which report(s) change, what are the exact column header names and contents, are they appended at the end or inserted mid-row, and are they limited to specific plans or roles? If existing column order changes or automated imports could break, we should add an **Action required** note.
- **Auth timeout (`4d8b20e update auth timeout`):** What are the old and new durations, and which flows are affected (web sign-in, mobile, API tokens, SSO)? Will active sessions be signed out on deploy, is it configurable, and does it address a security issue? If timeouts are shortened or existing sessions/integrations break, move this to the top under **Action required** with effective time, impact, and steps to take.
- **Export fix (`9a3f1c2 fix export`):** Which export was broken, what symptom did users see (error, blank/truncated file, wrong data, timeout), under what conditions did it happen, and do users need to re-run prior exports?
- **Billing hook (`f019c88 wip billing hook`):** Is this safely disabled behind a feature flag or merged by mistake? Confirm it cannot trigger live billing events and should remain out of shipped notes.
- **Reverted webhook retry (`6b77d10 Revert "add webhook retry"`):** Was "add webhook retry" ever included in a previous release or announced externally? If it already shipped earlier, call out its removal at the top instead of omitting it.
- **Dependency bump (`7c11e9a bump deps`):** Do any updated dependencies patch a security vulnerability (with CVE/severity and required action for self-hosted users, if any) or change user-visible behavior or runtime requirements?

*Omitted from the draft:* `f019c88` (WIP), `6b77d10` (reverted feature), and `7c11e9a` (unconfirmed dependency bump) are excluded until engineering confirms whether any affect users or security.
*Before publishing:* Replace all bracketed placeholders and confirm whether `4d8b20e` or `2e50a44` requires moving to an **Action required** section at the top.
