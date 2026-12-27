Do not publish this as written. It buries a breaking change under marketing fluff, gives a vague deadline without migration details, exposes internal engineering work, and contains unverified claims and filler.

### Issues (highest risk to lowest)

1. **Buried breaking change with a vague deadline and missing migration details**
   > `Also, starting Monday, legacy SMS alerts are being turned off and everyone needs to switch to push notifications in the new mobile app.`
   - **Why it fails:** The only action-required change is tucked fourth in a flat list behind a casual `"Also,"` with no exact date, cutoff time, or time zone (`"starting Monday"` is unresolvable for readers in different time zones or viewing the note later), no statement of what breaks if a user does nothing, an unverified `"everyone"` scope, and no actionable upgrade path or exact UI location.
   - **Fix (place at the top, above all other items):**
     > **Action required — Legacy SMS alerts end on [Month DD, YYYY] at [time] [time zone]**
     > For [affected plans/regions/users], SMS alerts for [alert types] will stop after that date. If you do not switch, you will stop receiving [alert types] by text [and whether any fallback exists]. Update to [app name / minimum version] ([iOS/Android links or rollout status]) and enable push notifications in [exact Settings path] ([migration guide link]).

2. **Internal refactor and raw ticket IDs exposed with no user impact**
   > `Refactored calendar modal state in React and closed #882, #891, #904.`
   - **Why it fails:** Framework/state refactors are invisible to customers and should be omitted; raw ticket numbers with no plain description (or context) leave customers guessing whether real bugs were fixed.
   - **Fix:** Drop the React refactor line entirely. Keep `#882`, `#891`, and `#904` only if any of them fixed customer-visible bugs — list each plain symptom under a `Fixed` heading (and omit ticket IDs in end-user notes):
     > - Fixed [observable symptom] when [screen/action/condition].

3. **Unsubstantiated, vague performance claim**
   > `Tweaked the routing engine for blazing-fast performance.`
   - **Why it fails:** `"blazing-fast"` is unsupported hype with no measurement, baseline, or scope, and `"Tweaked"` does not tell readers what routing action changed or for whom.
   - **Fix:** State only what was measured and scoped — otherwise cut the line:
     > - Improved [specific routing action] speed for [affected workflows/conditions] [from X to Y, only if measured].

4. **Internal backend service name with no observable effect**
   > `Updated dispatch_v3_worker to use async batch polling.`
   - **Why it fails:** Exposes an internal worker name and implementation detail without telling customers whether dispatch behavior, speed, or limits changed.
   - **Fix:** Drop it if customers see no difference. If it changes observable behavior (or affects API/webhook consumers), split it for the right audience and describe the effect plainly:
     > - [Observable behavior change] when [condition/scope].

5. **Generic filler bullet**
   > `Minor fixes and improvements.`
   - **Why it fails:** Empty padding that communicates nothing and obscures real fixes customers may care about.
   - **Fix:** Delete this line. List specific user-visible fixes under `Fixed` instead.

6. **Overhyped opener and unverified customer count**
   > `We're thrilled to announce a game-changing release that delivers a seamless scheduling experience for our 10,000+ technicians!`
   - **Why it fails:** `"thrilled"`, `"game-changing"`, and `"seamless"` are unsupported superlatives out of proportion to a routine update — and jar badly with a breaking SMS shutdown; `"10,000+ technicians"` has no source, definition, or date supplied (and does not help readers see what changed).
   - **Fix:** Cut the hype line (and the technician count unless verified, scoped, and actually needed) so the release opens directly on `Action required`. If you want a one-line intro:
     > This update ends legacy SMS alerts and includes [brief summary of confirmed changes].

7. **Vague title, mismatched tone, missing structure and version**
   > `Exciting Summer Update! (July 2027)`
   - **Why it fails:** `"Exciting"` with an exclamation mark conflicts with a service shutdown; `"(July 2027)"` gives no exact publish day, no version number, and relies on a hemisphere-specific season; and the note lacks impact-ordered headings (`Action required`, `Improved`, `Fixed`).
   - **Fix:**
     > **Fieldtap Release Notes — [Month DD, YYYY] ([vX.Y.Z, if used])**

---

### Questions to confirm before publishing

- **SMS shutdown:** What is the exact cutoff date, time, and time zone? Which alert types, plans, or regions are affected (is it truly all users)? Does anything fall back to email or in-app alerts if a user does nothing? What is the minimum mobile app version required on iOS and Android (and are both available today), and what is the exact Settings path to turn on push notifications?
- **Legacy vs. removal timing:** Is SMS being turned off immediately on that date (list under `Action required` / `Breaking changes`), or will it stay on during a deprecation window first? (Consider a standalone advance notice as well, not just a release note.)
- **Tickets `#882`, `#891`, `#904`:** Which of these resolved customer-visible bugs, and what broke for users before each fix?
- **Routing & worker changes:** What exact routing behavior changed, and do you have a repeatable measurement (typical result and conditions) to back a speed claim? Does the `dispatch_v3_worker` change affect anything visible to customers or integrators (e.g., webhook timing, retries, rate limits)? If integrators are affected, split out a separate developer/admin section.
- **Release metadata & channel:** Confirm whether `July 2027` is intentional, supply the exact release date and web/mobile version number(s), and confirm where this ships (email, in-app feed, changelog page, or app store — app stores have strict character caps).
- **Technician count:** If you want to mention `10,000+ technicians` anywhere, confirm the source, what is counted (active vs. total), and the date of the count.
