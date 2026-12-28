Skip all four. In a strictly personal, single-user app, live avatars, floating cursors, a Follow button, and anchored comment threads aren't "modern"—they are team-collaboration chrome bolted onto a solo tool. Worse, they hurt trust and usability: seeing active-user UI inside a private account makes cooks wonder who else has access, and extra chrome clutters a screen people are trying to read with flour on their hands.

### What to say to the stakeholder

> "Because Saffron Shelf is strictly single-user with no sharing, multiplayer UI like avatar stacks, live cursors, a Follow button, and comment threads would solve problems our users don't have—and in a private recipe box, 'active users' UI creates clutter and confusion about account privacy. What actually makes a solo multi-device app feel modern is fast, invisible local-first sync: recipes open instantly without Wi-Fi, tweaks on your phone quietly land on your kitchen tablet, and nothing gets overwritten if two devices edit offline. If we want to revisit presence or threads later, we should tie that to a real shared-household or co-editing feature on the roadmap—and for personal tweaks today, a plain Cook's Notes field covers the need without thread noise."

### Why each requested feature fails here

- **Active-users avatar stack:** There is only one user. Showing your own face—or pretending your phone and tablet are separate people—wastes top-bar space and implies multi-user access that doesn't exist.
- **Floating cursors:** Nobody else is pointing at ingredients or steps. Watching a phantom cursor jump around while cooking feels distracting or buggy.
- **Follow button:** There is no collaborator to shadow. Between two personal devices, continuity comes from recipes staying up to date automatically, not a Spotlight/Follow toggle.
- **Anchored comment threads:** Threaded discussions exist for back-and-forth between people. A solo cook annotating a recipe doesn't need to reply to themselves inside threads.

### What sync UX to focus on instead

Keep the focus on quiet, local-first sync across the user's own devices and lightweight same-user recovery:

1. **Instant local-first reading and editing.** Apply changes locally right away and persist them on-device so recipes stay readable and editable on flaky kitchen Wi-Fi or in a grocery-store dead zone—never freeze a recipe behind a loading spinner or a blocking "Connection lost" modal.
2. **One quiet ambient sync cue.** Show a single subtle status label that reflects reality (`Saved`, `Saving...`, `Offline — edits queued`, or `Sync conflict`), staying out of the way when everything is synced.
3. **Safe offline queueing and honest exit warnings.** Queue offline edits and reconcile them automatically on reconnect. On web/PWA, warn before closing a tab *only* while unsynced local changes remain; stay silent once synced.
4. **Calm incoming updates.** When an edit arrives from the user's other device, apply it quietly without stealing focus or jumping the scroll position mid-cook, and keep Undo scoped cleanly to the recent edit on the current device.
5. **Lightweight same-user conflict recovery.** Merge non-overlapping edits automatically (for example, tweaking an ingredient on your phone and the bake time on your tablet). Only when offline edits collide on the exact same field, avoid silent last-write-wins: preserve both versions and offer a simple choice to keep one or combine them.
6. **Plain personal notes (if you want annotations).** If the stakeholder liked comment threads because cooks want to record adjustments, ship a simple single-user **Cook's Notes** field on the recipe rather than threaded comments.

**When to revisit:** Only introduce presence, Follow mode, or anchored comments if Saffron Shelf later adds real shared access (such as a household recipe box edited by multiple people).
