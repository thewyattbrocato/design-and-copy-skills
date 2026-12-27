Assuming this goes to Fieldtap customers (dispatchers, admins, and/or technicians), not an internal engineering list, **do not send it as written.** Fix the blockers first.

### Findings (ranked by severity)

1. **Blocker — Breaking change is buried, undated, evasive, and missing a way to act**
   - Quote: `"Also, starting Monday, legacy SMS alerts are being turned off and everyone needs to switch to push notifications in the new mobile app."`
   - Why it fails: It sits at bullet 4 behind `"Also,"` under an `"Exciting"` header, so readers can easily miss it or resent the cheerful tone. `"starting Monday"` is ambiguous once forwarded or read later (no calendar date, time, or time zone). `"are being turned off"` hides who is making the change. Readers also get no link, setup steps, reason, fallback if a device cannot run the new app, or clarity on `"everyone"` (techs only, or dispatchers/customers too?), `"legacy"` (are any SMS alerts staying on?), or `"new mobile app"` (app name, update vs. separate download?).
   - Fix: Better yet, send this deprecation as its own notice. If it stays here, move it to the top and lead with the date and action:
     > **Action required by [Month Day, Year, HH:MM TZ]:** We are turning off [all / legacy] SMS alerts [brief reason]. To keep getting [alert types], install/update [app name + store link] and turn on push notifications ([steps link]). If [anyone on your team] cannot use the app, [fallback or support link].

2. **Blocker — Unsupported customer count (needs a source on file)**
   - Quote: `"for our 10,000+ technicians!"`
   - Why it fails: It states a round headcount with no basis, scope (active vs. all-time, paid vs. free), or date, and it tells existing customers nothing about this release.
   - Fix: Cut it. If you keep it and have a verified figure on file, round down and scope it:
     > `...for the [verified count] active technicians using Fieldtap (as of [Month Year]).`

3. **Major — Unbacked performance claim with no concrete outcome**
   - Quote: `"Tweaked the routing engine for blazing-fast performance."`
   - Why it fails: `"blazing-fast"` is an unsupported superlative with no metric or baseline, and `"Tweaked"` undercuts it. Readers cannot tell what got faster (building a route, refreshing after a cancellation, loading the map?).
   - Fix: Replace with what actually improved — add a number only if you measured it:
     > `Updated route calculation so [specific action] takes [measured time/improvement, under what conditions].` *(If unmeasured, describe the concrete change without `"blazing-fast"`.)*

4. **Major — Internal engineering details and ticket IDs leaked to customers**
   - Quotes: `"Updated \`dispatch_v3_worker\` to use async batch polling."` and `"Refactored calendar modal state in React and closed #882, #891, #904."`
   - Why it fails: Customers do not know your worker names, frontend framework, or internal issue numbers, so this reads like a raw commit log rather than answering what changed in their workflow.
   - Fix: Cut pure internal refactors (or move them to an internal dev changelog). Rewrite only items with a visible effect, without internal IDs unless customers use a public tracker:
     > `- Fixed [plain-language description of what broke and now works].`

5. **Major — Template hype hides the point and clashes with bad news**
   - Quotes: `"Exciting Summer Update! (July 2027)"` and `"We're thrilled to announce a game-changing release that delivers a seamless scheduling experience..."`
   - Why it fails: `"Exciting"`, `"thrilled to announce"`, `"game-changing"`, `"seamless"`, and the stacked exclamation marks are generic filler that say nothing about what shipped. Calling a forced SMS-to-app migration `"seamless"` undermines trust.
   - Fix: Drop the exclamation marks and filler; state the news plainly:
     > Title: `Fieldtap update ([Month Year]): [top change, e.g., SMS alerts ending Month Day]`
     > Opener: `This update [1–2 plain changes] and turns off [legacy/all] SMS alerts on [Month Day, Year, HH:MM TZ].`

6. **Major — The product name never appears**
   - Quote: *(Missing — `"Fieldtap"` is absent from the entire draft.)*
   - Why it fails: In a crowded inbox or forwarded message stripped of sender branding, readers have to guess which scheduling tool this applies to and which app to update.
   - Fix: Name `Fieldtap` in the title (as shown above) and/or the opening sentence.

7. **Minor — Verify the release date and drop the seasonal label**
   - Quote: `"Summer Update! (July 2027)"`
   - Why it fails: As of December 26, 2026, `July 2027` is seven months away — verify it is not a typo. `"Summer"` is also Northern-Hemisphere-only if you have customers elsewhere.
   - Fix: Confirm the real publish date and use `Month Year` instead of a season.

8. **Minor — Empty filler bullet**
   - Quote: `"Minor fixes and improvements."`
   - Why it fails: It answers no reader question; customers waiting on a specific fix cannot tell whether it shipped.
   - Fix: Cut it, or replace it with the 1–2 concrete customer-visible fixes worth mentioning.

### What works (keep)

- **Compact, scannable format:** A short bulleted note is the right length for a release note once the technical bullets become customer outcomes.
- **Flagging the SMS switch directly:** Calling out the required user action belongs in customer comms — it just needs to lead, not hide at bullet 4.

### Fix order

1. **Pull the SMS shutdown to the top (or split it into its own notice)** with an exact date/time/zone, `"We"` as the actor, scope, app link, steps, and fallback *(medium effort — needs product/support input)*.
2. **Cut or source `"10,000+ technicians"`** and drop `"blazing-fast"` unless you have measurements *(small effort)*.
3. **Translate or cut the engineering bullets and `#882, #891, #904`** into customer-visible outcomes, and drop `"Minor fixes and improvements."` *(medium effort — needs eng/PM confirmation of what users actually see)*.
4. **Name Fieldtap, strip the hype/exclamation marks, and replace the title/opener** with what actually changed *(small effort)*.
5. **Verify `July 2027` and remove `"Summer"`** *(small effort)*.

*Not reviewed: email subject line, sender address, links, or the underlying changes behind `dispatch_v3_worker`, the routing update, and `#882`/`#891`/`#904` — have engineering/PM confirm which items have real customer impact before writing replacements. If SMS alerts are tied to SLAs, dispatch safety, or plan terms, confirm notice-period obligations before sending.*
