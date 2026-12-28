## Decision: No — don't build it.

All three pieces of the advisor's proposal (`Cmd+K`, `j`/`k`/`x`, and `?`) solve a desktop power-user problem, not your riders' problem. They won't make checking two morning bus routes faster for someone walking one-handed with a phone—and they add engineering, QA, and accessibility cost for almost zero benefit.

---

### Why this proposal misses the mark

- **The input doesn't exist on mobile.** Phones don't have a `Cmd` key or hardware shortcut layer. Triggering shortcuts on a touch screen forces riders to open a software keyboard that covers half the viewport—slower and harder than tapping directly, especially while walking one-handed.
- **Wrong interaction model ("triage" vs. "glance").** `j`/`k`/`x` shortcuts come from desktop inbox and issue tools (Gmail, Linear, Vim) where you process long, changing lists. Checking *the same two routes* is a **zero-input glance**. Even on desktop, hitting `Cmd+K` and typing a route is slower than seeing both pinned routes immediately on load.
- **Hidden maintenance and accessibility cost.** Single-character shortcuts (`j`, `k`, `x`, `?`) trigger **WCAG 2.1 SC 2.1.4 (Character Key Shortcuts)** requirements—you have to let users turn them off, remap them, or restrict them to focused components so they don't break speech control and assistive tech. Plus you have to manage focus traps, shortcut conflicts, and a cheat-sheet modal nobody on mobile can open.

> **When to revisit (if ever):** Only consider a keyboard switcher (`Cmd+K` or `/`) if analytics prove you have a meaningful desktop segment browsing *many* routes per session. Even then, skip `j`/`k`/`x` triage and `?` unless you actually have high-volume list processing.

---

### What to build instead (prioritized for a mobile web app)

Your goal for repeat riders shouldn't be *fewer keystrokes*—it should be **zero taps on open**.

#### 1. Pin the two morning routes to the top of the home view (MVP)
- Show saved **route + stop + direction** cards immediately on load with live countdowns (e.g., `4 min · 14 min`), delay/disruption badges inline, and no login required (`localStorage` / IndexedDB).
- Prompt riders to pin a route after they check it twice so they don't have to hunt for a settings screen.
- Keep both routes visible at once without navigating between screens.

#### 2. Context-aware ordering (morning default, smart fallback)
- Order pinned routes automatically by **time-of-day pattern** (e.g., outbound stop in the morning, return stop in the evening).
- Optionally bump the **nearest stop** to the top with opt-in geolocation—always falling back cleanly to pinned order if permission is denied or GPS drifts between buildings.

#### 3. One-handed, walking-friendly ergonomics
- Put all primary interactive controls in the **bottom thumb zone** (segmented route/stop toggle, expandable bottom sheet for full schedules/alternate stops, sticky controls)—nothing critical at the top-left corner.
- Use large tap targets (≥48×48px), high-contrast text readable in sunlight, and bold tabular countdown numbers so riders can glance without breaking stride.
- **Auto-refresh with an honest freshness indicator** (e.g., `"Updated 10s ago"` plus a clear stale/offline warning) so a commuter on spotty cellular doesn't trust a frozen countdown and miss the bus. Add pull-to-refresh or a thumb-reachable refresh button.

#### 4. Instant re-entry (web-app advantages)
- **Deep-linkable URLs per stop/route** (e.g., `/stops/412?route=14`) so riders can bookmark directly to their morning stop.
- **PWA / Add to Home Screen** (`manifest.json`, icons, `start_url` landing on pinned routes, cached app shell via Service Worker) so one tap from the home screen opens straight to live departures without typing a URL.
- **Later, if validated:** a "walk vs. wait" indicator (e.g., *"6 min walk → aim for the 8:14"*) and opt-in delay alerts via Web Push (noting that on iOS this requires installing the PWA).

#### 5. Fast search & native accessibility for the long tail
- Keep a clean, thumb-reachable route/stop search for occasional trips.
- Use semantic HTML (`<a>`, `<button>`), logical tab order, and visible focus rings—this serves desktop keyboard and screen-reader users out of the box with no custom shortcut layer.

---

### How to validate & measure

- **Metrics that matter:** Time-to-live-ETA from app open, **taps per session** for returning morning riders (target: `0`), and repeat launch rate (including home-screen/PWA launches).
- **Data check before revisiting shortcuts:** Pull your device split (mobile vs. desktop) and distinct routes viewed per session. That will settle the question with evidence in minutes.

### One-line reply to your advisor

> *"Totally agree we should optimize for repeat riders checking those two routes—we can get them to zero taps on mobile by loading their pinned, time-ordered morning routes automatically with deep-link/home-screen launch, rather than adding desktop keyboard shortcuts their phones can't use."*
