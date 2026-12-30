Here is what to fix before publishing, ordered from publish-blockers to polish:

### 1. Publish-blockers (dates & breaking change)

- **Wrong/future release date (`October 2027`):** Since it's currently late December 2026, October 2027 is 10 months out — almost certainly a typo. Replace it with the actual release month/year (and drop the seasonal label `Autumn`, which doesn't fit late December or Southern Hemisphere customers).
- **Ambiguous relative date (`next Friday`):** It conflicts with `October 2027`, ages poorly once sent or forwarded, and right now could be read as either Friday, Jan 1, 2027 (New Year's Day) or Friday, Jan 8, 2027. Always use an exact date, cutoff time, and timezone.
- **Burying a breaking change with no notice or migration path:** Shutting off `email-to-ticket forwarding` is the highest-impact change in the note, yet it's buried as bullet #4 behind `"Oh, and..."`. If the cutoff is truly in days (especially over a holiday week), that's far too short for property managers who rely on forwarded tenant/vendor emails — consider extending the window and sending a separate heads-up email.
  - **What to add:** Move it to the top in its own **Action Required / Deprecation** section. State:
    - Exact shutoff date, time, and timezone.
    - What happens to emails sent after shutoff (bounced, silently dropped, or auto-replied?).
    - Whether existing email-created tickets stay intact.
    - Step-by-step link to the web portal (and whether tenants/vendors without accounts can still submit requests).
    - Where to contact support if teams need help migrating.
  - *Short fix:* `**Action required:** Email-to-ticket forwarding will be retired on [Month Day, Year at Time TZ]. After that date, forwarded emails will [bounce/not create tickets]. Use the [web portal] instead — [migration guide].`

### 2. Internal jargon & unactionable ticket IDs

- **`Switched sync_job_v2 to worker threads.`:** Internal code name and architecture detail with no stated benefit. Customers care about what changed for them — fewer timeouts, faster updates, or less lag — not how it's built. If there's no noticeable impact, cut it.
  - *Short fix:* `Background syncing now runs without slowing down your dashboard.` *(only if accurate)*
- **`Cleaned up Redux slice and closed #510, #514, #522.`:** `Redux slice` is pure frontend noise and bare issue numbers mean nothing to customers (and look like a pasted commit log). Cut the refactor mention entirely; replace the numbers with plain-language descriptions of any real customer-facing bug fixes, or omit them if they were internal.
  - *Short fix:* `Fixed [specific bug #1 in plain English], [bug #2], and [bug #3].`

### 3. Overhyped, unsubstantiated, or vague claims

- **`Huge Autumn Drop!` / `Over the moon to introduce a frictionless experience...`:** Heavy hype doesn't match a thin changelog — busy property managers will feel misled, and `"frictionless experience"` says nothing concrete. Dial back the tone to direct and practical.
- **`25,000+ property managers`:** Sounds like marketing copy rather than a release note, and needs fact-checking before publication. Cut it unless there's a specific reason to cite it (and confirm the number is current and approved).
- **`Tweaked search for instant speed.`:** `"Instant"` is an absolute claim that large-portfolio users or slow connections will immediately disprove, and `"Tweaked"` is sloppy. Specify *which* search (work orders, assets, vendors, etc.) and describe a realistic, verifiable improvement (or a measured number, if you have one).
  - *Short fix:* `Work order search now returns results faster, especially across larger property portfolios.` *(adjust scope/claim to what's verified)*
- **`Assorted tweaks and polish.`:** Empty filler that wastes a bullet and can mask minor UI shifts that confuse users. Name the concrete changes worth knowing or delete the line.

### 4. Structure & missing basics

- **Tone whiplash:** Breathless promo copy (`Huge Drop!`, `Over the moon!`), dev jargon (`sync_job_v2`, `Redux slice`), and a casual shrug on a breaking change (`Oh, and...`) clash. Aim for one consistent, matter-of-fact customer-facing voice.
- **No grouping:** Split the flat list into clear sections (e.g., **Action Required**, **Improvements**, **Bug Fixes**) so readers can scan for what affects them.
- **Missing standard release-note essentials:** Add a link to full release notes/help docs, clarify whether users need to refresh/update (if there's a mobile app), and include a support contact for questions.

### Pre-publish checklist
1. Confirm the actual release date, cutoff date/time/timezone, and whether customers have enough notice for the forwarding shutoff.
2. Verify every number and performance claim (`25,000+`, `"instant"` search speed).
3. Strip all internal identifiers (`sync_job_v2`, `Redux slice`, `#510`/`#514`/`#522`) and translate user-visible items into plain outcomes.
4. Confirm exact post-shutoff behavior for email-to-ticket forwarding and link the migration path and support contact.
