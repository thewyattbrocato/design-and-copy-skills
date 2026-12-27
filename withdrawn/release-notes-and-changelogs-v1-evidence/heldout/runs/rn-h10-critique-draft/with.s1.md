Here are the issues with the draft, ranked from highest risk to lowest. Each fix avoids inventing facts and uses brackets where details still need to be filled in.

1. **Breaking change is buried, softened, vague, and missing required action details**
   > `- Also, starting Monday, legacy SMS alerts are being turned off and everyone needs to switch to push notifications in the new mobile app.`
   - Buries a workflow-breaking removal as the fourth bullet behind a casual `"Also,"`, uses a vague relative date (`"starting Monday"`), overgeneralizes who is affected (`"everyone"`), and omits what breaks if users do nothing plus exact migration steps.
   - **Fix (move to the top, before everything else):**
     > **Action required — legacy SMS alerts end [Month Day, Year, time zone]**
     > For [affected accounts/plans/users], legacy SMS alerts stop on [Month Day, Year] at [time and time zone]; after that, [what fails or stops arriving, and whether any fallback exists]. To keep receiving alerts, install [app name and minimum version] on [supported platforms] and turn on push notifications at [exact Settings path] ([setup guide link]).

2. **Unmeasured performance claim with no concrete change or scope**
   > `- Tweaked the routing engine for blazing-fast performance.`
   - `"Blazing-fast"` is unsubstantiated hype, and `"Tweaked"` hides what changed or which workflows benefit.
   - **Fix (only if measured or user-visible; otherwise drop):**
     > - Improved [specific routing behavior] when [affected workflow/condition] [measured result and test/date scope, if confirmed].

3. **Unverified customer count, hype claims, and tone clash with the breaking change**
   > `We're thrilled to announce a game-changing release that delivers a seamless scheduling experience for our 10,000+ technicians!`
   - Marketing superlatives (`"thrilled"`, `"game-changing"`, `"seamless"`) exaggerate the release and read tone-deaf right above an SMS shutdown; `"10,000+ technicians"` is unsourced and unscoped (no basis or date).
   - **Fix:** Cut this intro entirely — lead straight into **Action required**. If you keep a count elsewhere, use a verified figure with scope and date (e.g., `[verified count] as of [Month Day, Year]`).

4. **Vague date, hype title, and missing version identifier**
   > `**Exciting Summer Update! (July 2027)**`
   - Drops the exact release day and version number, uses promotional framing for a routine release with a breaking removal, and lists a date (`July 2027`) seven months out from today (December 26, 2026) — verify whether that is intentional or a typo.
   - **Fix:**
     > **Fieldtap release — [Month Day, Year] ([version, if used])**

5. **Internal refactor mixed with opaque ticket numbers**
   > `- Refactored calendar modal state in React and closed #882, #891, #904.`
   - The React refactor is internal noise with no stated customer effect, and raw ticket IDs (`#882`, `#891`, `#904`) tell customers nothing about what was broken or fixed.
   - **Fix:** Drop the React refactor line and raw IDs for customer-facing notes. For any ticket that fixed a user-visible bug, write one short bullet per fix:
     > - Fixed [symptom users saw] when [action/screen].

6. **Internal backend jargon with no customer-visible effect**
   > `- Updated dispatch_v3_worker to use async batch polling.`
   - Exposes internal worker architecture that customers cannot observe or act on.
   - **Fix:** Drop it unless it changes something observable (timing, ordering, limits, or reliability). If it does, state only that observable change:
     > - [Observable behavior change] for [affected workflows/accounts].

7. **Generic filler line**
   > `- Minor fixes and improvements.`
   - Adds zero information and likely overlaps with `#882`, `#891`, and `#904`.
   - **Fix:** Delete it. List the actual user-visible fixes (if any) under **Fixed**, and omit any empty section heading.

---

### Questions to confirm before publishing

- **Dates & version:** What is the exact release date (confirming whether `July 2027` is accurate) and version number, and what exact calendar date, time, and time zone does `"starting Monday"` refer to?
- **SMS removal details:** Which alert types count as `"legacy SMS alerts"`? Which plans, regions, or users are affected? Does SMS already stop on the release date (removal) or remain on until a later date (deprecation)? What happens to users who do nothing (silent drop, error, or email fallback)?
- **Mobile app migration:** Is `"the new mobile app"` an update to the existing app or a separate download? Is it live on both iOS and Android with no staged rollout, what minimum version is required, what is the exact Settings path to enable push notifications, and do admins/dispatchers need separate rollout steps from technicians?
- **Routing & worker changes:** Is there a measured, scoped performance result for the routing engine? Did `dispatch_v3_worker` change anything customers can observe?
- **Tickets & count:** Which of `#882`, `#891`, and `#904` are customer-visible bugs (with symptoms), and which are internal? Is there a dated source for `10,000+ technicians` if you still want to reference it?
