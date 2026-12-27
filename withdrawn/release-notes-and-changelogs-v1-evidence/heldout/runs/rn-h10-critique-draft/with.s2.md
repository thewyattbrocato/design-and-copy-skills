Ranked from highest risk to lowest. No full rewrite below — only targeted replacement lines and drop calls, with brackets where facts are missing.

### 1. Breaking change is buried, softened, vague on timing, and missing action details
> `- Also, starting Monday, legacy SMS alerts are being turned off and everyone needs to switch to push notifications in the new mobile app.`

Why it fails: It hides a workflow-breaking removal fourth in the list behind `"Also,"`, uses a relative date (`"starting Monday"`) with no calendar date or time zone (especially confusing next to `"July 2027"`), asserts `"everyone"` without scoping who actually uses legacy SMS, omits what breaks if a user does nothing, and names/links no app version or setup path.

- **Move to the top** under an `Action required` heading, in a calm, direct tone:
  > **Action required — legacy SMS alerts end on [Month Day, Year, at time and time zone]**
  > Starting [Month Day, Year], [affected users/roles/plans] will no longer receive [affected SMS alert types] by SMS. [What happens if no action is taken.] To keep receiving alerts, update to [mobile app name and minimum version] ([store link]) and turn on push notifications in [Settings path] ([setup guide link]).

### 2. Promotional title hides the breaking change; missing exact date, version, and shipped status
> `**Exciting Summer Update! (July 2027)**`

Why it fails: The title reads like marketing instead of signaling a required migration, omits the version (if customers see versions) and exact release day, and lists only `"July 2027"` — which is months after today (December 26, 2026), making it unclear whether this is a typo or an advance notice for unshipped work.

- **Replace with** (and label as upcoming if it hasn't shipped yet):
  > **Fieldtap [version, if used] — [Month Day, Year]: Action required for legacy SMS alerts**

### 3. Unverified customer count, unsupported claim, and disproportionate hype
> `We're thrilled to announce a game-changing release that delivers a seamless scheduling experience for our 10,000+ technicians!`

Why it fails: `"10,000+ technicians"` has no supplied source, counting basis, or date; `"seamless"` makes an unproven outcome claim; and celebratory hype (`"thrilled"`, `"game-changing"`) clashes with a release containing a breaking shutoff, internal notes, and three unnamed bug fixes.

- **Fix:** Cut the line completely — release notes don't need a fanfare opener. If your channel requires a one-line summary, keep it plain:
  > This release retires legacy SMS alerts on [Month Day, Year], updates [routing change, if user-visible], and fixes [count] calendar issues.

*(Leave `"10,000+ technicians"` out unless it's verified with a clear basis and as-of date — and even then, it rarely belongs in a breaking-change note.)*

### 4. Unmeasured performance claim with vague scope
> `- Tweaked the routing engine for blazing-fast performance.`

Why it fails: `"blazing-fast"` is hype with no measurement, benchmark, or scope, and `"Tweaked"` gives readers no idea what changed or where they'll see it.

- **Replace with** (only if engineering has a real measurement):
  > Improved [routing action/screen] speed [measured result and conditions/scope].
- Otherwise, **drop it** rather than promising speed you haven't measured.

### 5. Internal refactor and raw ticket IDs hide user-visible fixes
> `- Refactored calendar modal state in React and closed #882, #891, #904.`

Why it fails: The React refactor is internal noise customers can't observe, and `#882, #891, #904` are meaningless IDs with no description of what broke or when.

- **Drop** `"Refactored calendar modal state in React"` and the raw ticket IDs.
- **Replace** each ticket that fixed a real customer-facing bug with one plain line under `Fixed`:
  > - Fixed [symptom and when it occurred, from #882].
  > - Fixed [symptom and when it occurred, from #891].
  > - Fixed [symptom and when it occurred, from #904].

### 6. Internal backend detail with unstated customer impact
> `- Updated dispatch_v3_worker to use async batch polling.`

Why it fails: It exposes an internal worker name and implementation detail without telling customers if anything they see or rely on changed (sync speed, ordering, retries, or timing).

- **Drop completely** if users can't observe a difference.
- If it changes visible behavior or integration timing, move under `Changed` / `Improved`:
  > Updated dispatch syncing so [observable change and scope].

### 7. Generic filler bullet
> `- Minor fixes and improvements.`

Why it fails: Filler tells customers nothing and pads the note without naming real changes.

- **Delete it.** List any real customer-visible fixes explicitly, or leave it out.

### 8. Flat bullet list with no impact ordering or audience check
Why it fails: Mixing a breaking deadline, backend changes, filler, and ticket IDs in one unlabeled list keeps readers from spotting required actions in seconds.

- **Fix:** Group only the kept items in impact order — `Action required`, `Changed` / `Improved`, and `Fixed` (omit empty headings). If field technicians and account admins need different steps (for example, admins pushing app updates or managing alert settings), split those instructions into separate labeled lines.

---

### Questions to confirm before publishing

- **Dates and status:** Is `"July 2027"` intentional (advance notice for planned work) or a typo, and what exact calendar date, time, and time zone does `"starting Monday"` refer to? What is the exact publish date (and version number, if customers use one)?
- **SMS shutoff scope and fallback:** Which SMS alert types stop (dispatch assignments, schedule changes, customer reminders, etc.)? Which roles, plans, regions, or app versions are affected — literally all users, or only those on legacy SMS? What happens if a user doesn't switch in time? Is there any fallback for technicians without smartphones or reliable data?
- **Migration path:** What is the exact mobile app name, minimum required version, store download link, Settings path to enable push notifications, and setup guide link (if any)?
- **Routing and dispatch changes:** Was routing performance actually measured (and what workflow/conditions did it test)? Does `dispatch_v3_worker` switching to async batch polling cause any user-visible delay, batching, ordering, or API/integration change?
- **Bug fixes (`#882`, `#891`, `#904`):** What symptom did each ticket fix for customers, and were any of them internal-only, reverted, still behind a feature flag, or security-related? Are there any other customer-visible fixes hiding under `"Minor fixes and improvements"`?
- **Technician count:** If you plan to keep `"10,000+ technicians"` anywhere in customer comms, what's the source, definition (active vs. total), and as-of date?
