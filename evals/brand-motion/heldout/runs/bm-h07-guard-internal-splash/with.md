**Recommendation: No—do not ship a blocking 3.5-second splash screen on app open or login.**

A nurse opening Metro Triage at shift change is in an active clinical workflow, not watching a brand reel. Redirect the 3.5-second animation to external marketing surfaces, and give the rebrand immediate, zero-delay presence inside the app instead.

---

### Why this fails for Metro Triage

Separate **productive product motion** (fast, quiet ~100–250 ms state transitions with zero or near-zero overshoot) from **expressive brand motion** (longer, staged reveals for low-frequency moments). Putting a multi-second brand reveal in front of a daily shift tool creates four operational problems:

- **Shift throughput and repeat friction:** Nurses don't open the app once—they open it at every shift handoff, after browser refreshes, across session timeouts, and when switching workstations. A mandatory 3.5-second gate stalls every single entry during the highest-pressure minutes of a shift.
- **Blocked input and focus readiness:** A full-screen overlay hides urgent schedule updates, steals keyboard focus, and delays the nurse's first click or search. If real data loads faster than 3.5 seconds, you are artificially holding the UI hostage.
- **Clinic hardware and reduced-motion requirements:** Shared nursing-station desktops and older tablets drop frames on heavy full-screen animations, making a 3.5-second reveal stutter and feel broken. Anyone with `prefers-reduced-motion` enabled also needs an instant static fallback, so a forced cinematic reveal won't even be uniform.
- **Backlash instead of brand goodwill:** Forcing time-pressed staff to stare at a logo trains them to resent the rebrand rather than admire it. Whether a splash actually helps nurses "feel" the brand is untested without talking to them—while the time penalty and frustration are guaranteed.

---

### What to ship instead

Keep the app opening directly into the usable schedule and handoff view—**no splash on login and no splash on app entry.** Instead, split the launch across two tiers:

**1. Where the 3.5-second animation belongs**
- Public marketing homepage or rebrand announcement page
- Release videos, launch posts, webinars, and sales decks

**2. Fast, zero-delay brand presence inside the app**
- **Full static rebrand across every screen:** New logo, wordmark, palette, typography, favicon, and updated shift-handoff print/export headers—visible on every interaction with zero latency cost.
- **Non-blocking header mark accent (optional):** A crisp, subtle ~0.3–0.8 s reveal on the small corner logo inside the header *while the workspace is already interactive underneath*, with a static fallback for `prefers-reduced-motion`.
- **One-time dismissible notice:** A compact top banner on first visit after launch announcing the updated look (and highlighting any real UI changes), dismissed with one click and never shown again.
- **Real functional loading feedback:** When data actually takes a moment to fetch, show an immediate skeleton layout and fast ~100–250 ms transitions—never pad load time with a logo animation.

*(If leadership insists on a rare in-app brand moment outside normal shift entry, the hard ceiling is <= 1 second, strictly non-blocking or instantly skippable, once per user, and suppressed for `prefers-reduced-motion`—never 3.5 seconds and never recurring.)*

---

### How to handle marketing

1. **Validate the goal, then reframe the mechanism.** Start by backing the rebrand launch—you want nurses to notice and trust the new Metro Triage. Shift the conversation away from taste ("splashes feel dated") and toward clinical impact: *speed and reliability are how a shift tool feels premium.*
2. **Ask the forcing question.** Put the workflow in concrete terms: *"If a nurse refreshes during an emergency handoff or gets timed out at shift change, are we comfortable blocking their screen for 3.5 seconds before they can see the schedule?"*
3. **Show up with a "yes, and" package.** Give marketing a clean win so they aren't defending a veto: you'll integrate the static rebrand across the entire app and exports, add a one-time dismissible launch banner (plus an optional subtle header mark accent), and support placing their full 3.5-second animation on the public site and launch materials.
4. **If they still push back, test it with real nurses.** Don't trade opinions—offer to run a quick check with a few nurses at shift change before committing engineering time, with one agreed tie-breaker: zero added delay to the first interactive handoff screen.
5. **Write down a lasting rule.** Capture the split once—*marketing/public surfaces can run 1.5–3.5 s expressive idents; clinical app screens stay fast, non-blocking, and ~100–250 ms*—so you don't re-litigate this on the next campaign or holiday promo.

**Draft reply you can send marketing:**
> Excited to ship the new brand across Metro Triage. Because nurses open the app repeatedly during shift handoffs—often on shared workstations and under time pressure—we shouldn't put a blocking 3.5-second splash in front of login or app entry. It delays immediate access to patient schedules and tends to create friction toward a rebrand rather than goodwill.
>
> Here's what we can ship instead on launch day: the full 3.5-second animation on our public marketing/announcement pages and release materials, the complete visual rebrand across the live app and printed handoff sheets, and a one-time dismissible "new look" banner inside the app (plus an optional subtle, non-blocking header logo accent that doesn't delay interaction). Happy to walk through this together or check with a few nurses during shift change if helpful.

---

Keep core UI motion rules separate from campaign overrides so future rebrands or promos don't bleed into the clinical interface. If you'd like, I can also draft a short one-page decision note you can hand to product leadership if marketing escalates.
