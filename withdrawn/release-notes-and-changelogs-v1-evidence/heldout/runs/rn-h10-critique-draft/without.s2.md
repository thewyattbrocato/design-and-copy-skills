### Findings (ranked by severity)

#### Blockers — do not publish until fixed

1. **Breaking change buried with a vague deadline and no transition path** — *Bullet 4*
   - **Quote:** `"Also, starting Monday, legacy SMS alerts are being turned off and everyone needs to switch to push notifications in the new mobile app."`
   - **What goes wrong:** Shutting off SMS alerts can make technicians miss jobs, yet it's buried as an `"Also,"` afterthought below backend notes. `"starting Monday"` gives no calendar date, time, or time zone — anyone reading later or in another zone won't know when it happens. `"are being turned off"` hides who is acting (use `"We're turning off"`). It also skips the app name/version/link, platform coverage (iOS/Android), exact setup steps, who `"everyone"` covers (technicians only, or dispatchers/admins too?), why it's ending, what breaks if someone doesn't switch, whether there's a fallback (e.g., email or low-data areas where SMS worked), and where to get help.
   - **Short fix:** Move this to the top (and send a dedicated notice ahead of the cutoff if you haven't already):
     > **Action required by [Month Day, Year, Time TZ]:** We're turning off legacy SMS alerts. To keep receiving [alert types], install [app name/version] ([iOS/Android link]) and turn on push notifications under **[exact settings path]**. After [date], SMS alerts will stop ([fallback option, or note if none]). [One-line reason.] Questions? [Support link/contact].

2. **Wrong or mismatched release date, plus seasonal label and hype** — *Heading*
   - **Quote:** `"Exciting Summer Update! (July 2027)"`
   - **What goes wrong:** Today is December 26, 2026, so `(July 2027)` is seven months in the future — confirm whether the date is a typo or a premature draft. `"Summer"` is hemisphere-specific and useless for searching past releases. `"Exciting"` and `!` also clash with removing a critical alert channel.
   - **Short fix:**
     > **Fieldtap release notes — [Month Day, Year]** *(or version number)*

3. **Unsupported claims, template hype, and an unverified count** — *Opening line*
   - **Quote:** `"We're thrilled to announce a game-changing release that delivers a seamless scheduling experience for our 10,000+ technicians!"`
   - **What goes wrong:** `"game-changing"` and `"seamless scheduling experience"` are empty praise words with no basis — they don't tell customers what changed in scheduling. `"10,000+ technicians"` needs a source on file (active vs. total registered, and as of what date) before going out. `"We're thrilled to announce"` plus `!` is filler that sounds tone-deaf right above an SMS shutdown.
   - **Short fix:** Cut the hype line, or replace it with one plain sentence naming the actual release:
     > This release [primary customer-visible change] and retires legacy SMS alerts on [Month Day, Year].

4. **Unbacked performance claim** — *Bullet 2*
   - **Quote:** `"Tweaked the routing engine for blazing-fast performance."`
   - **What goes wrong:** `"blazing-fast"` has no metric, baseline, or scope (faster route generation? faster dispatch assignment? under what conditions?). `"Tweaked"` is too vague to explain what actually changed.
   - **Short fix:**
     > [Specific action] is now [measured result, e.g., X% faster / Y s instead of Z s] in [scope/conditions]. *(If you don't have a verified measurement, drop `"blazing-fast"` and state only what changed, or cut the line.)*

#### Major — fix before publishing

5. **Internal worker name and implementation detail** — *Bullet 1*
   - **Quote:** ``"Updated `dispatch_v3_worker` to use async batch polling."``
   - **What goes wrong:** Customers don't know what `dispatch_v3_worker` is and can't tell whether this changes anything they use.
   - **Short fix:** Remove it if the change is purely internal; otherwise translate the visible effect:
     > [Dispatch/schedule updates] now [user-visible outcome, only if verified].

6. **Internal React refactor and raw ticket IDs** — *Bullet 5*
   - **Quote:** `"Refactored calendar modal state in React and closed #882, #891, #904."`
   - **What goes wrong:** Internal code refactors aren't customer news, and customers can't look up private issue numbers (`#882`, `#891`, `#904`) to see whether *their* bug was fixed.
   - **Short fix:** Cut the React refactor (unless it fixed a user-visible problem) and replace each customer-facing ticket with a one-line description:
     > Fixed: [short description of what broke and now works]. *(Omit internal-only tickets.)*

7. **Empty catch-all bullet** — *Bullet 3*
   - **Quote:** `"Minor fixes and improvements."`
   - **What goes wrong:** Says nothing about what changed or what customers should verify.
   - **Short fix:** Replace with specific customer-facing fixes, or delete the bullet.

#### Minor — quick cleanup

8. **Ambiguous labels** — *Bullet 4*
   - **Quote:** `"everyone"` / `"the new mobile app"`
   - **What goes wrong:** Doesn't specify which roles are affected (technicians only, or dispatchers/admins too?) or name the app/version customers should download (especially if an older Fieldtap app is still in the store).
   - **Short fix:** Use exact role names and the exact app name/version, consistently.

### What to keep

None of the current lines are ready to publish as written. Keep only two structural decisions: **using short bullets** for concrete customer-facing changes, and **including the SMS deprecation in this release** (just moved to the top with full transition details).

### Fix order

1. **Rewrite and move up the SMS cutoff notice** with exact date/time/time zone, app name/version/links, setup steps, fallback, and support contact (*medium effort*).
2. **Verify the release date** (`July 2027` vs. actual publish date) and swap the title to a plain dated/versioned heading (*small effort*).
3. **Cut the hype opener and `"blazing-fast"`**, and verify `"10,000+ technicians"` (or remove it) and any performance metric you want to cite (*small effort*).
4. **Replace `#882`, `#891`, `#904` and `"Minor fixes and improvements"`** with plain one-line summaries of customer-facing fixes (*medium effort*).
5. **Drop or translate internal engineering notes** (`dispatch_v3_worker`, React refactor) into user-visible outcomes (*small effort*).

**Notes:**
- I couldn't review the email framing (sender, subject line, preview text) or linked app/help pages; if this ships by email, put the SMS cutoff and date in the subject line instead of `"Exciting Summer Update!"`.
- If legacy SMS alerts were part of a paid tier or SLA, have your legal or account lead review the cutoff notice and timeline before sending.
