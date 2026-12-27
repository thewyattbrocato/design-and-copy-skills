### Findings (ranked by severity)

1. **Blocker — Breaking change is buried, too casual, ambiguous, and incomplete**
   - **Where:** Bullet 4
   - **Quote:** `Oh, and next Friday we're shutting off email-to-ticket forwarding — switch to the web portal instead.`
   - **What goes wrong:** Burying a workflow-breaking removal under hype and internal bullets means busy property managers can easily miss it until resident or vendor requests stop arriving. `"Oh, and"` trivializes the disruption. `"next Friday"` is ambiguous and expires immediately in an email or archive — relative to today (Saturday, Dec 26, 2026), it could be read as **Friday, Jan 1, 2027** (New Year's Day, less than a week away) or **Friday, Jan 8, 2027**. It also omits why the change is happening, whether existing tickets stay safe, what happens to emails sent after cutoff, a link or steps to switch, and where to get help.
   - **Fix:** Move this out of the release note into a dedicated service/deprecation email (so customers who opted out of product updates still receive it) with real lead time — or, if it must stay here, put it first. Short fixed line:
     > **Action required: Email-to-ticket forwarding ends [Day, Month Date, Year] at [Time] [Time Zone].** [One-sentence reason.] Existing tickets will stay intact. After the cutoff, emailed requests will [bounce / no longer create tickets] — submit new requests in the [web portal link]. Need help migrating? [Guide link or support contact].

2. **Blocker — Headline date contradicts today's date and season**
   - **Where:** Title
   - **Quote:** `(October 2027)`
   - **What goes wrong:** Today is December 26, 2026, so October 2027 is 10 months in the future (and likely a typo for October 2026, or a stale placeholder). Sending the wrong date undermines trust and makes `"next Friday"` impossible to interpret accurately.
   - **Fix:** Replace with the actual release date (`[Month Date, Year]` or `[Month Year]`) and confirm it matches your send date and the forwarding cutoff.

3. **Blocker — Unsupported absolute performance claim**
   - **Where:** Bullet 2
   - **Quote:** `Tweaked search for instant speed.`
   - **What goes wrong:** `"instant"` is an absolute promise with no benchmark, dataset size, or scope — customers managing large portfolios will notice any delay. `"Tweaked"` is also vague about what improved.
   - **Fix:** State the measured gain with scope, or use a plain comparative claim without overpromising:
     > `Improved search speed across [tickets/properties/records] — [before] to [after] in [test scope].` (Or if unmeasured: `Search now loads results faster when filtering [what/where].`)

4. **Blocker — Unverified customer count**
   - **Where:** Intro line
   - **Quote:** `for 25,000+ property managers!`
   - **What goes wrong:** Needs a source on file (what is counted — active users, seats, or total signups — and as of what date). In an update sent to *existing* customers, a headcount also adds little practical value.
   - **Fix:** Cut it from the release note, or back it with a verified definition and date: `[verified count] active [property managers/accounts] as of [Month Year]`.

5. **Major — Internal engineering jargon and opaque ticket numbers**
   - **Where:** Bullets 1 and 5
   - **Quote:** `Switched \`sync_job_v2\` to worker threads.` / `Cleaned up Redux slice and closed #510, #514, #522.`
   - **What goes wrong:** Property managers do not know what `sync_job_v2`, worker threads, a Redux slice, or internal issue numbers (`#510`, `#514`, `#522`) mean. It forces readers to guess whether anything changed for them, creates dead-end references, and leaks internal identifier formatting.
   - **Fix:** Cut purely internal refactors (`sync_job_v2`, `Redux slice`) unless they fix a problem customers felt, and describe each user-visible fix plainly instead of listing ticket IDs:
     > `[Plain user-facing outcome of sync change — e.g., schedules sync more reliably in the background]`, or cut.
     > `Fixed [plain description of #510], [plain description of #514], and [plain description of #522].`

6. **Major — Hype title and opener promise more than the release delivers**
   - **Where:** Title and intro
   - **Quote:** `Huge Autumn Drop!` / `Over the moon to introduce a frictionless experience`
   - **What goes wrong:** `"Huge ... Drop!"` sets expectations for a major launch, then delivers minor tweaks, internal cleanup, and a **removed feature**. `"Over the moon"` centers company excitement rather than customer impact, `"frictionless experience"` is generic buzzword filler that says nothing specific about building maintenance scheduling, and stacked exclamation marks jar badly against a breaking-change notice. `"Autumn"` is also vague for any readers outside the Northern Hemisphere.
   - **Fix:** Match the headline and first line to what is actually shipping (no stacked hype):
     > **Vaneops product update — [Month Year]**
     > `This update covers [plain summary of the real user-visible changes].`

7. **Minor — Empty filler bullet**
   - **Where:** Bullet 3
   - **Quote:** `Assorted tweaks and polish.`
   - **What goes wrong:** Tells customers nothing and trains them to skim past future release notes.
   - **Fix:** Delete it, or name the 1–2 actual fixes customers would notice.

---

### What to keep

- Naming **`email-to-ticket forwarding`** and the **`web portal`** in plain customer language (unlike the jargon in bullets 1 and 5).
- Including a **date in the title** (good habit once the date is fixed).
- Using a **short bulleted list** — the length and scanability are right for a customer update once the fluff and jargon are gone.

---

### Fix order

1. **Pull the email-to-ticket shutdown into a dedicated service notice** with an exact date, cutoff time/time zone, reason, ticket safety, post-cutoff behavior, portal/migration links, and support contact — and confirm whether notice lead time is long enough. *(medium)*
2. **Fix the `(October 2027)` date** to match the real send/release date. *(small)*
3. **Cut or source `25,000+` and replace `instant speed`** with measured/scoped or plain wording. *(small)*
4. **Replace or drop `sync_job_v2`, `Redux slice`, and `#510/#514/#522`** with user-facing outcomes only, and cut `Assorted tweaks and polish.` *(small)*
5. **Tone down the title and intro** so the framing matches the actual scope of the release. *(small)*

---

**Not reviewed:** Subject line, preview text, sender name, target audience segmentation (e.g., whether all accounts or only forwarding users are affected), and any destination links/unsubscribe footer were not included in the draft.
**Before sending:** Check whether forwarding can stay on longer (or auto-redirect) if sending in late December, since a Jan 1 holiday cutoff gives under a week's notice.
