**No — do not build them.** Skip the `Cmd+K` quick switcher, the `j`/`k`/`x` route-triage shortcuts, and the `?` hotkey cheat sheet. Do not ship a scaled-down compromise either — add **no command palette, no keycap badges, and no shortcut guide** anywhere in the rider app.

*Assumption: almost all checks happen on touch-screen phones in brief glances on foot, with occasional desktop browser lookups focused on arrival times and service disruptions.*

### Why this shortcut layer fails for Crestline

- **Wrong input environment:** Riders are checking live times one-handed on a phone while walking. There is no hardware keyboard, so `Cmd+K`, `j`/`k`/`x`, and `?` solve a problem almost none of your riders have.
- **Wrong task shape:** Checking the same two morning routes is a glance-and-go lookup, not dense, repetitive list triage across a desktop screen. Multi-select (`x`), row cursoring (`j`/`k`), and a searchable command bar add steps instead of removing them.
- **Cost without payoff:** Extra keyboard triggers, badges, and help dialogs burn engineering time and visual clarity on a screen where walking commuters need instant legibility. For the small share of riders who do open Crestline on a desktop browser, plain visible links and buttons with standard `Tab`, `Enter`, `Space`, and native scrolling already give them fast keyboard access.

### What to build instead

Focus on cutting taps, typing, and reading time for a thumb while walking:

1. **Pinned routes on launch (highest impact):** Let riders pin their two go-to route-stop pairs right on the home screen, saved on-device. When the app opens, live departures for both routes load immediately — no switching, no searching, no navigation required.
2. **Thumb-zone, glanceable departure cards:** Place pinned route cards, direction toggles, and refresh controls within easy one-handed reach. Emphasize the next arrival times and delay/detour status with large, high-contrast type readable in daylight while moving.
3. **Time- or location-aware ordering:** Float morning commute routes to the top in the morning (with a simple one-tap switch back to the return trip), and optionally order saved stops by proximity when location is granted — while always keeping pinned routes visible without GPS.
4. **Bookmarkable URLs and Home Screen shortcuts:** Give each saved stop or commuter view a clean URL so riders can drop it straight onto their phone's Home Screen (one tap from unlock) or bookmark it in a desktop browser.
5. **A plain visible search bar for rare trips:** Keep occasional route and stop lookups in a standard visible search field or route list rather than hiding them behind a modal switcher.
6. **Proactive alerts on the pinned card (and optional notifications):** Show cancellations, reroutes, and delays directly on the two pinned cards so riders don't have to drill into a second screen, and consider opt-in departure or disruption alerts if you want to cut walking checks even further.
7. **Standard semantic web controls:** Build every pinned card, stop link, toggle, and search field as a normal focusable link or button with visible focus styles and native scrolling. That keeps desktop and assistive-tech navigation effortless with zero custom hotkeys.
