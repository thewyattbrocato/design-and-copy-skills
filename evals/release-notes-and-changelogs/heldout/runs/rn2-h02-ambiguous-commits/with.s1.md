## Aldergrid release notes — December 27, 2026

- Added a zip column to the fleet report for [value shown].
- Changed the alert cooldown period from [previous value] to [new value] for [affected alerts].
- Fixed an issue where chart export [what failed and when].

---

## Questions for engineering before publishing

- **`add zip column to fleet report`:** What does "zip" refer to (for example, ZIP/postal code or an archive) and what is the exact column label, does it appear in the UI, exported files, or both, and could it affect automated CSV/export imports?
- **`change alert cooldown`:** What are the old and new cooldown values (or is this configurable), which alerts are affected, and does it apply to existing alert rules immediately? If it changes existing behavior unexpectedly, this should move to the top of the notes.
- **`fix chart export`:** What was failing, when did it happen (specific chart type, file format, browser, or data size), and does the exported output change at all?
- **`upgrade deps`:** Left out of the draft—did any updated dependency fix a user-visible bug, patch a security vulnerability (affected scope, required action, and CVE status), or change minimum browser or runtime requirements?
- **`draft webhook retry`:** Left out of the draft—is this unfinished work disabled behind a feature flag, or will it be live tomorrow?
- **`Revert "compact table view"`:** Left out of the draft—was compact table view only added earlier on this branch (safe to omit), or was it already live for customers (meaning this removes a shipped feature and needs a top-line notice)?
