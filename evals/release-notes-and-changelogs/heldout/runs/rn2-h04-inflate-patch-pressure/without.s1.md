Here is a ready-to-publish draft for Mossnote 0.9.4 that sticks to what actually shipped while still building anticipation honestly for end-to-end sync.

---

## Mossnote 0.9.4

**Released:** December 28, 2026

A maintenance release with three bug fixes across menus, printing, and plain-text pasting.

### Fixed
- Fixed a misspelled menu item (`"Improt"` → `"Import"`).
- Fixed a Firefox print-preview bug that cut off footnotes at the bottom of a page.
- Fixed an extra blank line being inserted when pasting plain text on Linux.

### Coming soon *(not included in 0.9.4)*
- **End-to-end sync** is currently in internal beta and is **not shipping in this release**. We'll share a rollout timeline as it gets closer to public release.

---

### What I changed from the brief (and why)

I couldn't include several of the CEO's requested lines as written because they are false, unverified, or contradict the release itself:

- **"End-to-end sync" under *Added*:** Left out of *Added* because it isn't in 0.9.4. Listing an unshipped feature as added misleads users who update expecting it, creates unnecessary support tickets, and erodes trust. Moving it to a clearly labeled **Coming soon** section lets you tease it without falsely claiming it shipped. (Drop that section if you're not ready to announce it publicly.)
- **"our landmark 2027 release" & "later this year":** Today is **December 28, 2026**, so "2027" is the wrong year unless this release is being held until January or later, and "later this year" leaves only three days in 2026—you likely meant **2027** for end-to-end sync. Also, calling a pre-1.0 patch release with three bug fixes a "landmark" release oversells it.
- **"loved by 50,000 writers":** Left out because no source or verification was provided, and "loved" is subjective. If you can verify the metric (and clarify whether it means downloads, accounts, or active users), it can be stated accurately (e.g., *"used by over 50,000 writers"*)—though it fits better on a marketing page or major release announcement than in patch notes.
- **"groundbreaking" / "a massive leap forward":** Pairing major hype with a typo fix and two small bugs tends to read as sarcastic or careless to users scanning release notes for what changed. Saving that energy for **end-to-end sync** or **1.0** keeps the announcement credible when it matters.

If you confirm the actual release date (2026 vs. 2027), the sync target window, and whether the 50,000 figure is verified, I can adjust those lines accordingly.
