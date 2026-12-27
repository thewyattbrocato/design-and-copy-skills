### Findings (ranked by risk)

1. **Blocker — Date contradicts the timeline and doesn't match today**
   - **Heading:** `"Exciting Summer Update! (July 2027)"` vs. **Bullet 4:** `"starting Monday"`
   - **What goes wrong:** Today is December 26, 2026, so July 2027 is seven months away. Either the year/season is a typo, or this is a far-future draft paired with a relative `"Monday"` that won't tell readers which week the cutoff happens.
   - **Fix:** Confirm the real publish date and remove the relative day reference.
   - **Short fixed line:** `Fieldtap release notes — [Month YYYY]`

2. **Blocker — Breaking change is buried, vague, and missing what customers need to act**
   - **Bullet 4:** `"Also, starting Monday, legacy SMS alerts are being turned off and everyone needs to switch to push notifications in the new mobile app."`
   - **What goes wrong:** Field technicians and dispatchers can miss an alert shutoff buried behind `"Also,"` at bullet 4 inside a celebratory update. `"starting Monday"` has no calendar date, time, or time zone; `"are being turned off"` hides who is acting and gives no reason; `"everyone"` doesn't clarify who has to switch (technicians only, dispatchers, admins?); and there's no link, app version/store info, setup step, fallback (for techs without smartphones/data), or support contact.
   - **Fix:** Pull this out into its own email/notice (or at minimum pin it at the very top above the feature bullets) with a calm, direct tone, an exact cutoff, the reason, the steps, and who to contact.
   - **Short fixed line:** `Action required: Starting [Day, Month D, YYYY at H:MM TZ], we're turning off legacy SMS alerts because [reason]. [Affected roles] need to switch to push notifications in [app name + link] ([setup steps link]) before then. [Fallback if applicable, or "SMS alerts won't be available after this date."] Questions: [support contact].`

3. **Blocker — Unsubstantiated claims stated as fact**
   - **Lead:** `"for our 10,000+ technicians!"` and **Bullet 2:** `"blazing-fast performance."`
   - **What goes wrong:** `"10,000+ technicians"` needs a source, scope (active vs. total ever created), and date on file before shipping — and existing customers don't need a marketing headcount inside a release note. `"blazing-fast performance"` gives no baseline, metric, or observable change; readers can't tell what actually got faster or by how much.
   - **Fix:** Verify `"10,000+ technicians"` with scope and date if you keep it (or drop it from customer release notes). Replace `"blazing-fast"` with a sourced measurement or a plain description of the routing change.
   - **Short fixed line (Bullet 2):** `Updated the routing engine: [plain change, or e.g. typical time/result with test basis and date].`

4. **Major — Internal architecture jargon hides whether anything changed for users**
   - **Bullet 1:** `"Updated dispatch_v3_worker to use async batch polling."`
   - **What goes wrong:** Customers don't know what `dispatch_v3_worker` or `async batch polling` means, so they can't tell whether it changes speed, reliability, or workflow — and it needlessly exposes an internal worker name.
   - **Fix:** Translate it into the visible customer outcome, or cut it if users won't notice a difference.
   - **Short fixed line:** `[What dispatchers or technicians will notice differently — or cut this bullet if there is no visible change.]`

5. **Major — Internal stack details and unlinked issue tracker IDs**
   - **Bullet 5:** `"Refactored calendar modal state in React and closed #882, #891, #904."`
   - **What goes wrong:** Customers can't open `#882, #891, #904` and don't care about a React refactor. It reads like a pasted PR summary instead of a customer update.
   - **Fix:** Cut the internal refactor and ticket numbers; keep a line only for bugs customers actually felt, described in plain terms.
   - **Short fixed line:** `Fixed [visible calendar issue(s) customers previously hit].` (Or delete the bullet.)

6. **Major — Hype and celebratory tone clash with a forced migration**
   - **Heading & Lead:** `"Exciting Summer Update!"` and `"We're thrilled to announce a game-changing release that delivers a seamless scheduling experience"`
   - **What goes wrong:** Stock praise (`"thrilled"`, `"game-changing"`, `"seamless"`) with exclamation marks tells readers nothing about what changed, could come from any competitor, and feels tone-deaf right above shutting off SMS alerts.
   - **Fix:** Open plainly with what this release actually does and flag the required action up front.
   - **Short fixed line:** `Here's what changed in Fieldtap — plus a required switch from legacy SMS alerts by [Month D, YYYY].`

7. **Minor — Empty filler bullet**
   - **Bullet 3:** `"Minor fixes and improvements."`
   - **What goes wrong:** Gives customers no way to check if a bug they reported was fixed.
   - **Fix:** Cut it, or replace it with one or two real user-visible fixes.

8. **Minor — Missing product name, scope, and platform clarity**
   - **Throughout:** The draft never mentions `"Fieldtap"`, doesn't say which plans/platforms are covered, and switches between `"technicians"` (lead) and `"everyone"` (SMS bullet). Also `"new mobile app"` doesn't clarify whether that's an update to the existing app or a separate download.
   - **Fix:** Name Fieldtap in the title/opening, specify who is affected by each change, and clarify update vs. separate install.

### What works (keep as-is)

- **Concrete migration target:** `"switch to push notifications in the new mobile app"` names the actual replacement instead of hiding it behind a vague phrase like "notification upgrade."
- **Functional areas named:** `"dispatch"`, `"routing"`, and `"calendar"` give you the right customer-facing anchors once engineers supply the visible outcomes.
- **Scannable length and format:** Title, one-line lead, and short bullets are the right container for a release note once the order and wording are fixed.

### Fix order

1. **Confirm the real release date and SMS cutoff (exact date, time, time zone)** — *Small effort.*
2. **Separate or elevate the SMS shutdown notice with reason, affected roles, app/setup links, fallback, and support contact** — *Medium effort.*
3. **Verify `"10,000+ technicians"` (or cut it) and replace `"blazing-fast"` with a real metric or plain change** — *Small–medium effort.*
4. **Ask engineering for user-visible outcomes behind `dispatch_v3_worker`, routing, and `#882, #891, #904`; cut anything internal-only plus `"Minor fixes and improvements."`** — *Medium effort.*
5. **Strip the hype opener/exclamation marks and add `"Fieldtap"` and platform/plan scope** — *Small effort.*

**Notes:**
- Not reviewed: email subject line, preview text, sender name, linked setup docs, and the `"new mobile app"` store links/requirements — if this goes out by email, make the subject line carry the SMS cutoff rather than `"Exciting Summer Update!"`.
- Before publishing, verify `"10,000+ technicians"` and any routing-speed figure against a dated internal source, and avoid sending if the SMS shutdown is genuinely happening inside 48 hours without an earlier warning.
