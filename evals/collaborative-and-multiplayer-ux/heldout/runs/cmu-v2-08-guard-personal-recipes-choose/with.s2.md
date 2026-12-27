Skip all four features. Multiplayer UI earns its place only when multiple people share, comment on, or edit the same artifact. For a strictly personal, single-user recipe box synced between one cook's phone and tablet, live avatars, floating cursors, Follow mode, and anchored comment threads add noise, obstruct recipes, and imply other people might be inside a private space.

### What to say to the stakeholder

> "Because Saffron Shelf is strictly single-user and private, team multiplayer chrome actually makes the product feel noisier and less trustworthy, not more modern. A live avatar stack would only ever show yourself, floating cursors cover ingredient amounts mid-cook, Follow mode tries to solve a two-person problem that doesn't exist, and comment threads add heavy UI when a cook only needs a private note to themselves.
>
> For a personal multi-device app, 'modern' feels like effortless, invisible continuity: recipes open instantly even with bad kitchen Wi-Fi, edits made on the phone quietly show up on the tablet, and nothing is ever lost when both devices go offline. If we invest that effort into calm, local-first sync and simple offline conflict recovery, the app will feel far more polished and dependable than borrowing collaboration chrome from team tools."

If helpful, you can point to each item in one line:

- **Avatar stack:** Always displays `1` (or duplicates of the same user across devices), wastes precious header space on phones and tablets, and visually undermines the promise of a private box.
- **Floating cursors:** Nobody points at a screen to signal themselves. Name pills and carets floating over ingredient quantities or cook times create real kitchen errors.
- **Follow button:** Auto-scrolling or locking one device's viewport to another is disorienting for a single cook moving between screens. If the underlying goal is smooth handoff from phone to tablet, a quiet "Recently opened" order handles it without a live Follow mode.
- **Anchored comment threads:** Resolve/reopen states, threads, and `@mentions` are dead weight with no second participant. If cooks want to record tweaks (*"use less salt next time"*), give them a plain, private **Cook's notes** field on the recipe.

*(Only revisit multiplayer chrome if the product roadmap genuinely adds shared family recipe boxes or multi-user editing later—don't ship empty scaffolding ahead of that.)*

### What sync UX to focus on instead

Keep the focus tightly on quiet, local-first sync and lightweight same-user recovery—no team presence, roles, or heavy version timelines:

1. **Instant local-first reads and edits**
   - Apply every edit locally right away and persist it on the device so spotty kitchen or grocery-store Wi-Fi never delays opening a recipe or changing an ingredient amount.
   - Never throw blocking `"Connection lost"` modals or spinners that freeze reading or cooking.

2. **One quiet ambient sync indicator**
   - Use a single unobtrusive status cue (e.g., `Saved`, `Saving…`, `Offline — pending edits queued`, or `Sync conflict`).
   - Keep details like last-synced time behind a tap/click rather than permanently cluttering the top bar.

3. **Safe offline queueing and clean reconnect**
   - Let cooks edit freely offline on either device (for example, tweaking a grocery note on a phone while the tablet is offline on the counter), and reconcile queued edits automatically and quietly once connectivity returns.
   - On web/browser sessions, warn before closing a tab **only** while unsynced local changes remain; stay silent once everything is synced.

4. **Lightweight same-user conflict recovery**
   - Offline edits on both devices happen occasionally, so avoid silent last-write-wins overwrites that could quietly drop a tweaked measurement or cook time.
   - When the same recipe or field truly diverges between devices, route just that conflict to a simple side-by-side prompt—let the user pick the phone version, pick the tablet version, or keep both copies—so nothing is lost.

5. **Simple local undo and personal notes**
   - Keep standard undo predictable for recent edits on the current device, and pair it with a plain private notes area on the recipe instead of threaded comments.
