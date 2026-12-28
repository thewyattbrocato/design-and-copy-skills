**Decision: No — do not build it.**

The advisor diagnosed the right problem (checking the same two morning routes takes too long) but proposed a desktop inbox-triage solution for a mobile, one-handed, walking-in-transit use case. Every tap or keystroke spent *switching* to the same two routes is a symptom of the app failing to remember them.

---

### Why this proposal misses the mark

* **`Cmd+K` quick switcher:** Phones have no `Cmd` key, no hover/focus state, and no hardware keyboard. Invoking a command palette on mobile pops up the software keyboard, covers roughly half the viewport, and turns a one-handed glance into awkward thumb typing while walking.
* **`j`/`k`/`x` route-triage shortcuts:** Single-key triage solves clearing a large desktop queue (e.g., email or issues). Riders checking **two recurring routes** aren't triaging a list—they want both live ETAs visible at once. On desktop, bare character shortcuts also risk colliding with screen-reader and browser navigation unless scoped or disableable (WCAG 2.1.4).
* **`?` hotkey cheat sheet:** Exists only to make invisible desktop shortcuts discoverable. On a phone it is dead UI chrome that adds clutter and maintenance cost with zero commuter value.

**Bottom line:** Spending sprint time here adds dead code and visual noise while leaving the core walking-commuter friction untouched.

---

### What to build instead (in priority order)

#### 1. Zero-tap pinned home view (the primary bet)
The fastest route switcher is no switcher at all.
* **Open directly to pinned routes:** When the app opens, immediately show the rider's pinned stop/route cards above the fold—both morning routes visible side by side or stacked with zero scrolling and zero taps.
* **No-login persistence:** Store pins locally (`localStorage` / IndexedDB) so commuters get the benefit immediately without creating an account. After a few repeat checks of the same stop, offer a light inline prompt to pin it.
* **Safe contextual ordering:** Sort pinned stops by time of day (morning outbound vs. evening return) and, *only if location permission is granted*, float the nearest pinned stop to the top. Keep a deterministic fallback order if GPS is slow/denied, and **never reorder cards mid-view** while a rider's thumb is heading toward one.

#### 2. One-handed, walking-friendly readability and controls
Design for **a 2-second glance outdoors**, not reading seated at a desk.
* **Glanceable ETA hierarchy:** Make the minutes-away countdown large, high-contrast, and set in tabular numerals (so updates don't jitter layout). Put scheduled vs. live status, exact clock time, and delay/detour alerts directly on the card.
* **Bottom thumb-zone controls:** Place secondary actions—route/direction swap (`outbound ↔ return`), refresh, pin/edit, and Search—in the bottom third of the screen with generous hit targets (≥44×44 px / 48×48 dp) and spacing to prevent walking mis-taps.
* **Honest freshness on spotty connections:** Automatically refresh when the tab returns to the foreground (`visibilitychange`), always show an explicit freshness indicator (`Live · 10s ago` vs. `Offline · cached`), and **keep showing the last known ETA** while refreshing instead of flashing a blocking spinner.

#### 3. Web-app shortcuts that actually work on phones
* **Deep-linkable URLs & home-screen install:** Give each route/stop pair a clean URL (and a single URL for the pinned commute view) plus a lightweight PWA manifest so riders can launch straight from a phone home-screen icon. Prompt "Add to Home Screen" only *after* a rider pins a route, not on first visit.
* **Zero-typing fallback search:** For occasional off-routine trips, put a thumb-reachable **Search / All stops** trigger at the bottom that immediately displays **Recent** and **Nearby** stops before the keyboard ever opens.
* **Optional follow-on:** Once the home view is solid, consider opt-in Web Push delay/leave-by alerts for pinned morning windows so riders may not need to open the app at all.

---

### When (and how) to revisit keyboard support

Before building *any* desktop shortcuts, check analytics for actual desktop/laptop session share and check whether riders are doing desk-side monitoring (e.g., checking before leaving home/work).

* **Ship now (for everyone):** Standard semantic HTML and keyboard accessibility—proper links/buttons, logical tab order, visible focus styles, and calm screen-reader labels for departure updates.
* **Only consider later (if desktop is a real segment):** Standard `/` or `Cmd+K` search/jump for desktop users. Still skip `j`/`k`/`x` triage and `?` cheat sheets unless a genuine multi-route power-user workflow (like ops or dispatch) proves it needed.

---

### How to validate the replacement

Track **taps per repeat check** (target: `0` for pinned commuters), **time-to-target-ETA** from app foreground to rendered live countdown, and **pinned-route adoption**. Test it physically: open the app one-handed while walking outdoors and verify both morning ETAs and their live/delayed status are readable in under two seconds without tapping.
