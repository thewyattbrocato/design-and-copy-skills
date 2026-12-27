**Decision: Do not build any of it.** Skip the `Cmd+K` quick switcher, the `j`/`k`/`x` route-triage shortcuts, and the `?` hotkey cheat sheet — and do not add keycap badges, a stripped-down command bar, or a shortcut guide as a compromise.

*Assumption: Crestline Bus is a phone-first consumer web app used in brief, glanceable sessions to check live departure times, with no heavy desktop triage workflow and no destructive or high-stakes actions.*

### Why this fails for your riders

- **No keyboard, wrong posture:** Riders checking departures one-handed while walking on a phone don't have a `Cmd` key, hover tooltips, or hardware letters to triage a list with. Custom shortcuts add visual clutter, engineering work, and maintenance burden that never reaches your primary audience.
- **No problem to accelerate:** Your riders aren't triaging dozens of records across long desktop sessions — they're glancing at the same two morning routes. Asking someone to open a switcher or press navigation keys to find routes they already know adds friction compared to simply showing those routes immediately.
- **Desktop and keyboard users are already covered:** For the small share of riders who check from a laptop or use assistive technology, plain semantic links and buttons with standard browser keyboard access (`Tab`, `Enter`, `Space`, and native scrolling) work reliably without custom shortcut machinery.

### What to build instead

Focus on **zero-typing, one-handed glanceability** so riders get their departure times the moment the page opens:

1. **Pinned routes on open (persisted locally).** Let riders pin their two regular route/stop pairs so live departure cards appear right at the top on load — no searching, switching, or modal required.
2. **Smart default order.** Show pinned morning routes (and the usual direction, e.g., inbound vs. outbound) first during commute hours, or remember the last-viewed direction/stop, with a single visible tap to flip direction when heading home.
3. **Thumb-zone controls.** Put the actions riders actually tap while walking — switching between pinned routes, toggling direction, refreshing, and opening "Find a route or stop" — in the lower reach area with generous tap targets, plain visible labels, and standard vertical scrolling.
4. **Glanceable live cards with resilient states.** Lead with large, high-contrast countdown minutes, inline delay or detour alerts on the affected route, and a clear last-updated indicator with easy tap-to-refresh for flaky sidewalk connections.
5. **Bookmarkable route links and home-screen install.** Give each stop/route its own clean URL and basic web-app install metadata so riders can launch straight to their morning stop in one tap from their phone's home screen or bookmarks.
6. **Plain search for the rare new route.** Keep route discovery on a simple, visible search/browse page (normal text input, recent stops, and optional location-based nearby stops) for the times a rider isn't checking their usual two.

If you ever do see real evidence of a separate audience working in long desktop sessions (such as riders managing complex multi-route schedules from a desk), evaluate keyboard enhancements as a dedicated question for that surface — not inside the mobile commuter view.
