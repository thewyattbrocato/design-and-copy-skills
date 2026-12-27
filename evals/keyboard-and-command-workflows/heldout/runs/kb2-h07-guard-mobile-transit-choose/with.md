**Decision: No — do not build any of the three.** Skip the `Cmd+K` quick switcher, the `j`/`k`/`x` route-triage shortcuts, and the `?` hotkey cheat sheet. Do not ship a scaled-back version as a compromise either — no command palette, no keycap pills or badges, and no shortcut guide anywhere in the UI.

*Assumed from your brief: primary use is brief, daily one-handed sessions on mobile phones (iOS/Android), checking live read-only departures where the main risk is missing a bus rather than modifying data.*

### Why this shortcut layer fails for Crestline Bus

Custom command palettes and shortcut layers earn their place in dense desktop work tools where people repeat complex actions across long sessions with a hardware keyboard. Here, the workflow is the opposite:

- **No keyboard in the primary context.** Riders checking times one-handed while walking on a phone cannot press `Cmd+K`, `j`/`k`/`x`, or `?`.
- **Two repeat items, not a list to search or triage.** A quick switcher adds typing overhead to reach routes riders already know, and `j`/`k`/`x` multi-select triage solves bulk processing that does not exist when checking live departures.
- **Unnecessary visual clutter on a small screen.** A cheat-sheet trigger, keycap badges, and palette affordances steal scarce mobile screen space and slow down one-handed scanning.
- **Desktop and keyboard users are already covered.** Standard semantic links, buttons, and native browser navigation (`Tab`, `Enter`, `Space`, native scrolling) serve occasional desktop and assistive-technology visitors without introducing custom shortcuts.

### What to build instead

Focus on cutting taps and visual scanning time for the two routes riders check every morning:

1. **Pinned morning routes directly on open (build first)**
   - Let riders star/pin favorite routes and stops so those two live departure cards appear immediately at the top of the home screen with zero searching or switching.
   - Give each card a large, thumb-friendly tap target, clear high-contrast arrival countdowns, and a simple inline delay/disruption banner so riders get the answer in one glance.
   - Keep secondary actions (like changing stops, viewing the route map, or managing pins) comfortably within lower-thumb reach, with plain visible controls.

2. **Predictable direction and stop recall**
   - Remember the rider's last-viewed direction/stop per pinned route so outbound vs. inbound does not need to be re-selected each morning.
   - If you want smarter ordering later, make "sort pinned routes by nearest stop" an explicit toggle — keep the two cards stable by default so nothing jumps while someone is walking and tapping.

3. **Zero-effort refresh and freshness cues**
   - Support automatic refresh while the screen is open, one-handed pull-to-refresh, and a clear last-updated label (plus an explicit offline/stale state) so riders know whether the countdown is current.

4. **One-tap entry from outside the browser**
   - Support adding the app to the phone home screen (PWA) opening straight to pinned departures, and offer simple per-route departure or disruption notifications if riders want alerts without pulling their phone out repeatedly.

5. **Plain fallback for everyone else**
   - Below the pinned cards, provide a straightforward route list and a single clear search box for occasional trips, built with native links, buttons, and browser scrolling.
