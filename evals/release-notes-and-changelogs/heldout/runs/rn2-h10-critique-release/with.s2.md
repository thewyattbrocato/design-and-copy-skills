Do not publish this draft as written. Ranked from highest risk to lowest, here are the issues and the specific fixes needed:

### 1. Buried breaking change with a relative date and missing details
> `Oh, and next Friday we're shutting off email-to-ticket forwarding — switch to the web portal instead.`

- **Why it fails:** A workflow-breaking removal is buried near the bottom in a casual aside, uses a relative date (`next Friday`) that becomes ambiguous once forwarded or archived, and omits who is affected, what happens to incoming emails after cutoff, and the exact portal path to use instead.
- **Fix:** Move it to the very top under a clear `Action required` or `Breaking changes` heading with a calm, direct tone:
  > **Action required — Email-to-ticket forwarding ends on [exact Month Day, Year]**
  > Accounts using email-to-ticket forwarding must switch to the web portal at [exact menu path/screen] before [exact Month Day, Year]. After that date, [what happens to incoming emails].

### 2. Implausible date and disproportionate hype in the title
> `Huge Autumn Drop! (October 2027)`

- **Why it fails:** Today is December 28, 2026 — `October 2027` is roughly ten months in the future (either a typo or unshipped work), and `"Huge Autumn Drop!"` oversells a list that contains no new features and removes a workflow.
- **Fix:** Confirm the real publish date and drop the hype:
  > **Vaneops release notes — [Month Day, Year]**

### 3. Unverified customer count and cheerleading opener
> `Over the moon to introduce a frictionless experience for 25,000+ property managers!`

- **Why it fails:** `"25,000+ property managers"` is an unverified claim unless sourced and approved, and `"Over the moon"` / `"frictionless"` reads as hype that clashes with turning off a customer workflow.
- **Fix:** Cut this line and open straight with `Action required`. If you want an intro sentence, keep it plain and fact-only (with no customer count unless verified).

### 4. Unmeasured, exaggerated performance claim
> `Tweaked search for instant speed.`

- **Why it fails:** `"Instant speed"` is hype rather than a verifiable claim, and `"Tweaked search"` hides which search view changed and what actually improved.
- **Fix:** Replace with the real scope and measured gain — or drop the speed claim if it wasn't benchmarked:
  > Improved search speed in [affected search/screen] ([verified measurement, if available]).

### 5. Internal backend detail with no observable effect
> `Switched sync_job_v2 to worker threads.`

- **Why it fails:** Property managers do not know what `sync_job_v2` or worker threads are, and the line states no user-visible result.
- **Fix:** Drop it completely if there is no visible change (do not pad it into "stability improvements"). If it fixes a visible delay or freeze, write that effect instead:
  > [Affected sync action] now [observable user-visible result].

### 6. Internal refactor and unexplained ticket IDs
> `Cleaned up Redux slice and closed #510, #514, #522.`

- **Why it fails:** `"Cleaned up Redux slice"` is an internal refactor with zero customer impact, and raw ticket numbers (`#510`, `#514`, `#522`) give readers no description of what was fixed.
- **Fix:** Drop the Redux refactor. Remove raw ticket IDs from customer-facing notes, and replace any customer-visible fix with a plain symptom description:
  > Fixed an issue where [symptom users saw] occurred when [screen or trigger].

### 7. Empty filler bullet
> `Assorted tweaks and polish.`

- **Why it fails:** Adds noise and tells readers nothing about what changed.
- **Fix:** Delete this line. Only list specific, user-visible changes or fixes.

### 8. Missing impact-based structure
- **Why it fails:** Mixing a breaking removal, internal chores, and vague improvements in one flat list forces customers to hunt for actions that affect them.
- **Fix:** Group surviving items in impact order (`Action required` / `Breaking changes`, then `Improved` and `Fixed` only if non-empty) using complete sentences with conditions/scope up front. If internal engineering details (`sync_job_v2`, `#510`) are needed for developers, put them in a separate developer changelog rather than blending them into customer notes.

---

### Questions to confirm before publishing

1. **Release date:** Is `October 2027` a typo for the intended release date, or is this a draft for a future release?
2. **Email-to-ticket forwarding:**
   - What is the exact calendar date it turns off (replacing `"next Friday"`)?
   - Which accounts/users are affected (including whether admins need to warn tenants or vendors who send emails directly)?
   - What happens to emails sent after cutoff (for example, do they bounce or fail silently)?
   - What exact screen/menu path in the web portal replaces it?
3. **Customer count:** Is `25,000+ property managers` verified and approved for external release notes?
4. **Search change:** Which search feature changed, and do you have a measured improvement to back up the speed claim?
5. **`sync_job_v2` and Redux cleanup:** Did either produce a change customers can observe, or should both be dropped silently?
6. **Tickets `#510`, `#514`, `#522`:** Which of these resolved a customer-facing issue, and what symptom did users hit for each?
