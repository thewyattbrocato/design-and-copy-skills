Your users nailed the diagnosis. The setup isn’t five unrelated glitches—it has an **inverted severity model**:

- **High-risk, irreversible events** (failed autosave, permanent deletion) hide in fragile, 3–3.5s toasts → **unreliable**.
- **Low-urgency noise** (promos, trial reminders, passive thread chatter, routine announcements) hijacks global banners, lock screens, inboxes, and keyboard focus → **exhausting**.

Those failures also compound each other: a degraded-sync warning (#2) gets buried under three promo/utility bars right when autosave fails silently (#1); focus theft (#4) prevents keyboard and screen-reader users from reaching a disappearing "Undo" (#3); and 30 pings in 4 minutes (#5) trains users to mute CinderTrack altogether, making *real* alerts unreliable too.

---

### What to fix first (ranked by risk × effort)

1. **Fix #1 — Autosave failure indicator (do first: silent data loss)**
   - Highest trust damage, especially whenever sync degrades. Ship a persistent inline save state + retry + local draft queueing before anything else.
2. **Fix #3 — Permanent delete behind 3.5s toast (stopgap immediately, Trash next)**
   - Put a confirmation dialog in front of *permanent* deletion **today** if Trash/restore takes more than a couple of days. Then ship 30-day Trash + history so Undo becomes a shortcut rather than the sole safety net.
3. **Fix #4 — Dynamic `aria-live="assertive"` + `.focus()` (quick win, active breakage)**
   - Small code change that immediately stops breaking keyboard and screen-reader users—and lets them actually use the fixes for #1 and #3.
4. **Fix #2 — 4 stacked top banners (fast visual relief + restores outage visibility)**
   - Enforce a 1-banner cap reserved for real system/data degradation so degraded sync is unmistakable again, and kick promos/trial/browser hints out of the global bar.
5. **Fix #5 — Email + push comment flood (stops permanent muting)**
   - Start with the fast subset first: presence suppression, a 2–5 min coalesce window, OS push collapse keys, and instant push restricted to `@mentions`/assignments. Add richer digest preferences afterward.

---

### Item-by-item critique

#### 1. Autosave failure: red top-right toast, auto-dismisses after 3s — **Critical (data loss)**
- **What's wrong:** Toasts are for disposable confirmations, never failure states involving user work. Top-right sits outside the editor’s focal area, 3s isn’t enough time to notice and react (and violates **WCAG 2.2.1 Timing Adjustable**), and once it vanishes the UI implies everything saved cleanly. There’s also no recovery action or retry visibility.
- **Fix:**
  - Replace the toast with a **persistent inline save indicator** next to the editor/title (`Saving…` → `Saved` → `Couldn't save — retrying in 5s` with **Retry now** and **Copy/Export draft** on repeated failure).
  - Queue dirty changes locally (`IndexedDB`/`localStorage`) and warn on `beforeunload` while unsaved changes exist.
  - Escalate to a persistent workspace banner only when retries fail or the session expires (e.g., 401/403).

#### 2. Four stacked full-width banners — **High (banner blindness + hides outages)**
- **What's wrong:** Putting a feature promo and 14-day trial countdown at the exact same visual weight as **degraded sync** collapses hierarchy. Four bars consume major vertical space, trigger layout shifts, and train users to tune out the entire top edge—burying the one warning that protects their data.
- **Fix:**
  - **Cap the global banner slot at 1 visible banner**, strictly reserved for workspace-wide service degradation, outages, or mandatory security/data-risk alerts.
  - Move the other three out of the banner stack:
    - **14-day trial countdown:** Show only to admins/owners as a compact sidebar/header pill linking to Billing (optionally firmer in the final 48–72 hours).
    - **Browser update hint:** Fire only when a browser is *genuinely unsupported*, dismissible once, with dismissal persisted.
    - **New-feature promo:** Move to a "What's new" indicator, release notes, or contextual in-feature callout—never a global alert bar.
  - Apply a simple priority rule (`Severity > Role > Recency`) so alerts queue instead of stacking.

#### 3. Task deletion: 3.5s "Undo" toast, then permanent purge with no Trash — **Critical (irreversible loss)**
- **What's wrong:** An "Undo" affordance promises safety, then silently turns into permanent destruction in 3.5 seconds. That fails Fitts’s Law and real-world reaction times—especially for mouse users crossing the screen, multitaskers, or anyone using keyboard, voice, or switch controls—and runs afoul of **WCAG 2.2.1** (non-adjustable short timer) and **WCAG 3.3.4 Error Prevention** (data deletion must be reversible or confirmed). In a collaborative tracker, permanent purge also breaks history, references, and sprint auditability.
- **Fix:**
  - **Short-term stopgap:** If Trash isn’t ready this week, confirm *permanent* deletion in a dialog (naming the task, default focus on Cancel).
  - **Proper fix:** Implement **soft delete with a 30-day Trash/Archive** and restore permissions/expiry date. Then keep the Undo toast as a fast convenience: **8–10s minimum**, **pause timer on hover and focus**, clear copy (`"Moved to Trash — Undo · View Trash"`), and a `Ctrl/Cmd+Z` shortcut. Reserve confirmation modals for **Delete forever / Empty Trash**.

#### 4. Appending `<div aria-live="assertive">` to `<body>` and calling `.focus()` — **High (breaks AT + steals focus)**
- **What's wrong:**
  - **Unreliable announcements:** Assistive tech registers live regions present in the DOM; dynamically injecting a brand-new element *with text already inside it* routinely drops the announcement altogether (or races).
  - **Focus hijacking:** Calling `.focus()` on a toast container rips users out of editors and dialogs mid-typing, risks accidental key activations, and drops focus back to `<body>` when the node disappears—breaking **WCAG 2.4.3 Focus Order** and directly violating **WCAG 4.1.3 Status Messages** (status messages must be announced *without* receiving focus).
  - **Interruptive noise & leaks:** `assertive` cuts off current speech for routine updates, focusing a live region often causes double-announcements, and creating a new `<div>` per event leaves stale nodes behind unless carefully pruned (pruning too soon clips speech).
- **Fix:**
  - Mount **one persistent, empty** polite region at page load: `<div role="status" aria-live="polite" aria-atomic="true" class="sr-only"></div>` for routine status updates/confirmations.
  - Optionally mount **one persistent, empty** `<div role="alert" aria-live="assertive" aria-atomic="true" class="sr-only"></div>` reserved strictly for rare, blocking critical errors.
  - **Never call `.focus()` on toasts or live regions.** Only move focus for user-opened dialogs (with focus return on close) or an explicit user shortcut (e.g., jumping to the notification region). Keep visual toast text free of duplicate live-region attributes so announcements fire once, and debounce/deduplicate repeated saves or errors.

#### 5. Active comment thread: 1 email + 1 push per comment (up to 30 in 4 min) — **High (alert fatigue)**
- **What's wrong:** Treating every reply identically to a direct mention—across both lock-screen push and inbox—guarantees users mute CinderTrack at the OS level or auto-archive your emails. Once they do, legitimate blockers and `@mentions` go unread. Sending alerts while the user is already staring at the thread is pure noise.
- **Fix:**
  - **Presence suppression:** Don’t send email or push if the user has that task actively open (or marks it read within a ~30–60s grace window).
  - **Coalesce & collapse:** Buffer passive watcher replies behind a debounce window (e.g., 2–5 min after the first unread message, flushing at a max cap like 10–15 min during long threads) into one summary (`"4 new comments from Maya and 2 others"`). Use OS push collapse keys (`apns-collapse-id`, Web Push `tag` / FCM `collapse_key`) so the lock screen updates **one** notification rather than stacking 15.
  - **Tier by relevance & thread cleanly:** Default passive watchers to **in-app feed + batched/digest email** (instant mobile push *off* by default); reserve immediate push for `@mentions`, assignments, and explicit approval/blocker requests. Set proper `Message-ID` / `In-Reply-To` / `References` headers so emails group into one thread.
  - **One-click off-ramps:** Put **Mute thread / Unwatch** directly in the email footer, push actions, and thread header, plus simple defaults (`Instant / Smart Digest / Mentions Only / Off`) and quiet hours.

---

### Target notification model (to stop regressions)

Write one rulebook every team uses before adding a new alert:

| Tier | Examples | Channel | Persistence / Timing | Screen reader |
|---|---|---|---|---|
| **P0 — Data loss / outage** | Failed autosave, degraded sync, auth expired | Inline by editor or **sole** global banner (never toast) | Persistent until resolved; local queue/retry | Static `role="alert"` once per state change (no `.focus()`) |
| **P1 — Direct human ask** | `@mention`, assignment, blocker (when user is away) | In-app + push (collapsed) + email if unread after grace window | Instant on push; single threaded email | Static `role="status"` if in-app |
| **P2 — Action feedback** | Task moved to Trash, link copied, filter saved | Toast (plus Trash / history as safety net) | 8–10s for Undo, pauses on hover/focus; `Cmd/Ctrl+Z` | Static `role="status"` (no `.focus()`) |
| **P3 — Passive activity / lifecycle** | Watched thread replies, trial countdown (admins) | In-app feed, compact sidebar pill, coalesced digest | 2–5 min debounce / hourly–daily digest; muteable | None / quiet |
| **P4 — Discovery / promos** | New features, non-blocking browser hints | "What's new" menu, contextual callout | Dismissible once, persisted across sessions | None unless user opens it |

---

### What to keep (don't overcorrect)
- **Keep visible save feedback**—just persistent and anchored to the editor rather than a fleeting corner toast.
- **Keep the Undo pattern** once Trash exists; it’s much smoother than confirmation modals on every delete.
- **Keep the global top banner** strictly for real degraded-sync/outage states.
- **Keep screen-reader announcements** for dynamic updates—just via a pre-mounted polite live region instead of appended assertive nodes.
- **Keep immediate mobile push** for direct, away-from-app asks (`@mentions`, assignments, blockers).
