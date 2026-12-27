Ranked from highest risk to lowest. No full rewrite below — just each flagged line, why it fails, and the short fix or check needed before sending.

1. **Buried breaking change with a relative date and missing migration details**
   > "Oh, and next Friday we're shutting off email-to-ticket forwarding — switch to the web portal instead."
   - **Why it fails:** It sits fourth under internal noise, softens a workflow removal with "Oh, and," uses a relative date ("next Friday") that breaks the moment the note is sent or forwarded, and omits who is affected, what happens to emails sent after the cutoff, and where to go in the web portal. (Also keep deprecation vs. removal clear: if forwarding still works until that date, label it an upcoming removal / action required, then move it to Removed once shut off.)
   - **Fix (place first, at the top of the note):**
     > **Action required — Email-to-ticket forwarding ends [Month Day, Year]**
     > Starting [Month Day, Year], email-to-ticket forwarding will stop working for [affected accounts or users]. Emails sent after that date will [bounce / not create tickets — confirm behavior]. Submit maintenance requests in the web portal at [menu path or link] instead.
   - **Confirm:** Exact shutdown date, whether submitters without portal logins need new access, and whether queued or in-flight emails before cutoff are still processed.

2. **Unsupported performance claim**
   > "Tweaked search for instant speed."
   - **Why it fails:** "Instant" is an unverified exaggeration with no measurement or scope, and "tweaked" doesn't tell users which search improved or by how much.
   - **Fix:**
     > Improved [search screen name] speed [from X to Y / by X% — include only if measured; otherwise omit the claim or say what changed].
   - **Confirm:** Which search view changed and whether you have a measured before/after result. If it was a minor backend tweak with no noticeable change, drop the bullet.

3. **Unverified customer count and disproportionate hype**
   > "Over the moon to introduce a frictionless experience for 25,000+ property managers!"
   - **Why it fails:** "25,000+ property managers" carries no source, date, or definition (active accounts vs. all-time signups), and "over the moon" / "frictionless experience" overhypes a release that lists no new features and removes an intake channel.
   - **Fix:** Cut the opener and lead directly with the email-to-ticket notice. If you keep the count anywhere, confirm it is current, sourced, and accurately scoped first.

4. **Suspect, incomplete release date and hype headline**
   > "**Huge Autumn Drop! (October 2027)**"
   - **Why it fails:** "Huge Autumn Drop!" oversells a maintenance update with a removal, "October 2027" is ten months out from today (December 26, 2026) and conflicts with "next Friday," and customer-facing notes should give an exact month, day, and year.
   - **Fix:**
     > **Vaneops update — [Month Day, Year]**
   - **Confirm:** The real publish date (and version number, if customers recognize one).

5. **Bare ticket numbers with no user-facing descriptions**
   > "...and closed #510, #514, #522."
   - **Why it fails:** Raw ticket IDs tell property managers nothing about what broke or whether their bug was fixed, and don't belong in end-user notes without plain descriptions.
   - **Fix (one bullet per user-visible fix):**
     > Fixed [symptom and when it happened, e.g., screen or action affected].
   - **Confirm:** What each of `#510`, `#514`, and `#522` fixed for users; drop any that were internal-only.

6. **Internal backend detail with no observable impact**
   > "Switched `sync_job_v2` to worker threads."
   - **Why it fails:** Exposes internal job naming and threading architecture that customers cannot see or act on.
   - **Fix:** Drop it unless customers can observe a concrete change — if so, describe only that effect: `[What changed for users, e.g., schedule updates sync without timeouts — confirm before writing.]`

7. **Internal frontend refactor**
   > "Cleaned up Redux slice..."
   - **Why it fails:** Internal code cleanup with no observable customer change.
   - **Fix:** Drop it completely (do not rephrase as "stability" or "performance" improvements).

8. **Generic filler**
   > "Assorted tweaks and polish."
   - **Why it fails:** Communicates zero real changes and pads the list.
   - **Fix:** Delete it.

**Note before sending:** Once you drop the internal items, filler, and hype opener, check what is actually left — if `#510`/`#514`/`#522`, search, and `sync_job_v2` have no confirmed user-visible changes, send only the email-to-ticket forwarding notice instead of padding it into a "release drop."
