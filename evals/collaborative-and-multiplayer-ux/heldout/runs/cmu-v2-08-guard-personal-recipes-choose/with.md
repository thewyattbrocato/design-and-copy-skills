Skip all four features. Because Saffron Shelf is strictly single-user, a live avatar stack (showing one person to themselves), floating cursors, a Follow button, and anchored comment threads are multiplayer chrome without a second person—they add clutter on a screen being read mid-cook, hint at sharing that doesn't exist, and shift focus away from what actually makes a personal tablet-and-phone app feel modern: **fast, invisible, trustworthy sync.**

### What to say to the stakeholder

> "Multiplayer chrome earns its place when multiple people edit together. Since Saffron Shelf is strictly private to one cook across their own phone and tablet, active-user avatars, floating cursors, Follow, and comment threads don't solve a real user problem—they crowd a recipe view meant to be read from across a counter and can even make a private app feel less private. What makes a personal multi-device app feel modern is instant local-first sync: edits show up right away, offline changes never vanish, and the kitchen tablet just stays current without getting in the way. Let's invest there instead; if we ever put household sharing on the roadmap, we can design real collaboration features when there are actually multiple users."

If they push back on wanting "proof" that sync is working, point them to a single quiet sync status cue rather than avatars—it answers the actual question ("did my edit reach my tablet?") without pretending a second person is in the room.

### What sync UX to focus on instead

Keep the surface minimal and focused on solo, local-first multi-device reliability:

1. **Instant local-first reads and edits**
   - Apply every edit locally right away and persist it on-device before syncing in the background.
   - Never block reading a recipe or jotting down a tweak behind a loading spinner or a blocking "Connection lost" modal—kitchen Wi-Fi drops constantly.

2. **One quiet ambient sync indicator**
   - Replace the top-bar avatar stack with a single calm status cue reflecting real state: e.g., `Saved`, `Syncing…`, `Offline — edits queued`, or `Sync conflict`.
   - When offline, include a simple queued state/count so the user knows edits are held safely on that device, and keep the indicator unobtrusive when everything is up to date.

3. **Safe offline queuing and reconnect**
   - Let cooks adjust a recipe offline on their phone (for example, at the grocery store) and reconcile queued edits automatically and visibly once back online.
   - Warn on tab/window close (or unsaved exit) **only** while unsynced local changes remain; stay completely silent once synced.

4. **Lightweight same-user offline conflict recovery**
   - Real collisions for one person happen when the same recipe is edited offline on both devices before reconnecting.
   - Keep freeform text adjustments merging cleanly where safe, and avoid silent last-write-wins overwrites on structured values (ingredient quantities, oven temps, cook times, yields)—surface a simple prompt letting the user pick the phone version, the tablet version, or keep both.

5. **Calm, distraction-free updates and personal notes**
   - Keep incoming sync updates silent and non-disruptive—never steal focus, shift scroll position mid-step, or announce background sync pings through assertive screen-reader regions. (Use polite announcements only for sparse state changes like going offline or hitting a conflict.)
   - Use plain, single-owner recipe notes (and standard local Undo) instead of anchored comment threads or Resolve/Reopen workflows.
