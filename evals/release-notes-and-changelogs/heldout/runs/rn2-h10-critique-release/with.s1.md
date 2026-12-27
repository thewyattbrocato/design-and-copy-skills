Here are the issues in the draft, ranked from highest risk to lowest, with short line-level fixes (no full rewrite):

### 1. Buried breaking change with a relative date and missing details (highest risk)
> `- Oh, and next Friday we're shutting off email-to-ticket forwarding — switch to the web portal instead.`

- **Why it fails:** Hides a workflow-breaking removal near the bottom in casual tone ("Oh, and"), uses a relative deadline (`next Friday`) that goes stale the moment someone reads it later, and omits who is affected, what happens to emails sent after cutoff, and where to submit tickets in the web portal.
- **Fix (move to the very top under `Action required` or `Breaking changes`):**
  > **Action required — email-to-ticket forwarding ends [Month Day, Year].** If your team or tenants forward emails to create maintenance tickets, switch to [exact web portal path/screen] before that date. Starting [Month Day, Year], forwarded emails will [exact behavior when disabled].

### 2. Unscoped customer count and hype opener
> `Over the moon to introduce a frictionless experience for 25,000+ property managers!`

- **Why it fails:** "Over the moon" and "frictionless experience" oversell a small release that removes a feature, and `25,000+ property managers` states a count with no basis, definition (users vs. accounts vs. organizations), or date.
- **Fix:** Cut the line entirely. If you specifically want a count, only include it if verified, dated, and defined (e.g., `[verified figure, who is counted, as of Month Year]`).

### 3. Unverified absolute speed claim with vague scope
> `- Tweaked search for instant speed.`

- **Why it fails:** "Instant speed" promises zero latency across the whole product with no measurement or test scope, and "tweaked search" does not tell users which search screen changed.
- **Fix:**
  > `Improved search speed on [affected screen or search type].`
  *(Only add numbers if you have a real, scoped measurement, e.g., from `[old time]` to `[new time]` in `[scope]`.)*

### 4. Ambiguous/future date and celebratory headline
> `Huge Autumn Drop! (October 2027)`

- **Why it fails:** Customer-facing notes need an exact release date — `(October 2027)` omits the day and sits 10 months ahead of today (December 26, 2026) — and "Huge Autumn Drop!" sets the wrong tone for a note whose biggest news is shutting off a feature.
- **Fix:**
  > `Vaneops release notes — [Month Day, Year]`

### 5. Internal refactor and opaque ticket numbers
> `- Cleaned up Redux slice and closed #510, #514, #522.`

- **Why it fails:** Customers cannot observe or act on a Redux cleanup, and raw ticket IDs without plain symptom descriptions mean nothing to property managers.
- **Fix:** Drop the Redux slice cleanup completely. For `#510`, `#514`, and `#522`, drop any internal-only item and replace each customer-visible bug fix with one plain sentence naming the symptom (e.g., `Fixed [what broke and when] on [affected screen].`).

### 6. Internal backend detail with no stated user impact
> `- Switched \`sync_job_v2\` to worker threads.`

- **Why it fails:** Exposes an internal job name (`sync_job_v2`) and implementation detail without telling customers whether anything visibly changed (and you shouldn't claim "faster" or "more reliable" unless confirmed).
- **Fix:** Drop it if purely internal. If it solves an observable problem, replace it with:
  > `[Confirmed user-visible effect] when syncing [affected data/schedule].`

### 7. Generic filler bullet
> `- Assorted tweaks and polish.`

- **Why it fails:** Communicates zero real changes and makes the list harder to scan for the removal notice.
- **Fix:** Delete it. Only list specific, customer-visible changes.

---

### Confirm before publishing
- **Dates:** Is `October 2027` intentional or the wrong year, and what is the exact calendar date for the email-to-ticket shutdown (replacing `next Friday`)?
- **Removal impact:** What happens to emails sent after cutoff (e.g., rejected, dropped, or auto-replied), and what is the exact screen/path in the web portal customers should use instead?
- **Search & internal items:** Which search screen changed (and do you have measured data for it)? Do `sync_job_v2` or `#510`, `#514`, `#522` map to any customer-visible symptoms?
- **Customer count:** Do you have a verified, dated basis for `25,000+ property managers` if you decide to keep it? *(Note: if the list ends up with 2–5 small items plus the removal, put **Action required** at the top and a short flat list underneath.)*
