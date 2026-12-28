**Decision: No — do not build this.**

Park `Cmd+K`, `j`/`k`/`x`, and the `?` cheat sheet. They solve a desktop power-user problem that Crestline Bus’s riders do not have, and building them spends roadmap time on features almost no one can physically use.

---

### Why the proposal misses the mark

- **There is no keyboard where your riders are.** One-handed phone users walking to a stop don't have `Cmd`, `j`/`k`/`x`, or hover-based discoverability. Triggering a soft keyboard covers half the screen to type commands for a task that shouldn't require typing at all.
- **Wrong interaction pattern.** `Cmd+K` and `j`/`k`/`x` are built for *searching large catalogs* or *triaging changing queues* (email, tickets, docs). Checking the **same two routes every morning** isn't triage — it's a fixed, repeat glance. Even on a desktop, two visible route cards beat a keyboard switcher (one click, zero recall).
- **Hidden engineering and UX cost.** Proper shortcuts require focus trapping, conflict rules inside inputs, shortcut state, and a help modal — and if any of that UI leaks onto mobile, it just adds clutter for walking commuters.

---

### What to build instead

Optimize for **zero taps, one thumb, and a 1-second glance while moving**, in this order:

1. **Zero-tap home screen: pinned "My Commute" route cards**
   - Show the rider's top two pinned route/stop pairs **immediately on launch**, stacked above the fold — live countdown, next 2–3 departures, direction, and delay status. If both routes are visible at once, riders don't need to *switch* between them at all.
   - Auto-remember the rider's two most recently checked routes (locally, no account required) until they manually pin their own, so returning riders get the shortcut automatically without a setup flow.
   - Optionally order the two cards by **time of day** (morning inbound vs. evening outbound) or **nearest stop** (if location is granted), with a predictable manual fallback.

2. **One-thumb ergonomics in the bottom zone**
   - Put the only controls walkers actually need — **Inbound/Outbound flip**, **Refresh**, **Edit pins**, and **Search all routes** — inside the bottom thumb arc, not top headers or hamburger menus.
   - Use generous tap targets (at least 44–48 px) and clear spacing to prevent mis-taps while walking.
   - Prioritize large, high-contrast countdowns (`4 min · 11 min`) over dense schedules or tiny timestamps for outdoor glare and quick glances.

3. **Fast entry points and flaky-signal resilience**
   - Give every route/stop pair (and the pinned commute view) a **stable, bookmarkable URL** and basic PWA/Add-to-Home-Screen support so riders can open straight into live departures in one tap from their phone home screen.
   - Cache the app shell and last-known ETAs (`stale-while-revalidate`) and show explicit freshness (`Updated 10s ago` / `Offline · retrying`). Walking commuters hit dead zones constantly — never replace useful arrivals with a blank spinner.

4. **Inline alerts for pinned routes only**
   - Surface detours, cancellations, and skipped stops directly on the affected pinned card so riders catch a broken route *before* walking to the stop.

5. **Keep search simple as a secondary path**
   - Put plain route/stop search behind a bottom tab or button for occasional off-routine trips, without competing with the two pinned cards on launch.

---

### How to frame the decision back to your advisor

- **Revisit trigger:** Pull your device split. Only reconsider keyboard shortcuts if desktop becomes a meaningful share of repeat sessions (or if you later ship a separate **ops/dispatcher/support** tool where staff genuinely triage dozens of routes and alerts). Even then, scope shortcuts out of touch devices entirely.
- **What to measure instead:**
  1. **Zero-tap success rate:** % of returning morning sessions that view both usual routes without tapping Search or navigating away.
  2. **Time-to-live-ETA:** milliseconds from app open to rendered live departure times for pinned routes.
  3. **Mis-tap / back-out rate** on mobile route controls.

If you want to draft a quick one-paragraph reply to the advisor or spec out the pinned home screen behavior, let me know.
