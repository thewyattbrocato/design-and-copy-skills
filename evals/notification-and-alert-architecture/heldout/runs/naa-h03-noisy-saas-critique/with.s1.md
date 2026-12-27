Ranked from highest user harm (data loss and accessibility barriers) to lowest (fatigue and clutter), in the order you should fix them:

### 1. Permanent task deletion after a 3.5-second toast *(Item 3 — Critical: irreversible data loss + WCAG 2.2.1 timing barrier)*
* **Why it fails:** 3.5 seconds is not enough time for many users—especially people using magnification, screen readers, or keyboard navigation—to read the notice, find `Undo`, and act before their task is destroyed forever with no recovery path.
* **Fix:**
  * Add a **durable recovery path** (soft-delete to Trash/Archive or restore from History, kept for a `[product-defined retention window]`). If deletion truly must stay permanent with no Trash, remove the toast and require a **blocking confirmation dialog** (`role="alertdialog"`, `aria-modal="true"`) that names the irreversible consequence.
  * For soft-deleted tasks, either keep the single actionable toast **persistent** until the user clicks `Undo`, dismisses it (`Esc` or close), or triggers a newer action—or, if auto-dismiss is required, use a generous starting duration (**8–10 seconds**, starting value to test) that **pauses on pointer hover, keyboard focus, and hidden tab**.
  * Add `Cmd/Ctrl+Z` (when no text input is active) and collapse rapid deletes into a single-slot toast (e.g., `"3 tasks moved to Trash · Undo"`).

### 2. Autosave failure in a 3-second red toast *(Item 1 — High: silent data loss + color-only status)*
* **Why it fails:** A failed save is an active error, not a brief confirmation. Vanishing from a distant corner after 3 seconds guarantees users miss it and leave the page thinking edits saved. Relying on red alone also drops the signal for color-blind users.
* **Fix:**
  * **Never auto-dismiss errors or failed saves.** Replace the toast with a **persistent inline/section state** directly beside the affected editor or task, paired with an explicit icon and plain text label (e.g., `Save failed · Unsaved changes`).
  * Keep unsaved input intact locally and include a persistent `Retry` control.
  * **Deduplicate repeated retries** by updating that single indicator with attempt count and latest timestamp instead of spawning a new toast on each retry. If saving is failing workspace-wide, escalate to the single global system banner (below).

### 3. Dynamic `<div aria-live="assertive">` + `.focus()` per toast *(Item 4 — High: broken announcements + focus hijacking)*
* **Why it fails:** Three defects compound here:
  1. Screen readers register live regions when they appear in the DOM and announce *subsequent* text mutations—dynamically appending a new container at event time frequently drops the announcement entirely.
  2. Calling `.focus()` on a toast yanks keyboard, screen-reader, and zoom users out of whatever they are doing.
  3. Marking every toast `assertive` interrupts ongoing speech even for routine confirmations.
* **Fix:**
  * **Pre-mount two empty, persistent live-region containers** once in the app shell on initial load (never conditionally unmounted):
    * `role="status"` (`aria-live="polite"`, `aria-atomic="true"`) for routine confirmations, counts, and reversible actions.
    * `role="alert"` (`aria-live="assertive"`, `aria-atomic="true"`) strictly for urgent errors, failed saves, or connection loss.
  * Update the text inside the matching container (clearing/replacing cleanly so identical repeated strings still announce) and coordinate it with the visual toast so screen readers do not double-announce both the message and its controls.
  * **Delete all `.focus()` calls** from toasts and banners. Move and trap focus only inside blocking `role="alertdialog"` modals, returning focus to the trigger on close. Keep toast actions keyboard-reachable without stealing focus (via `Cmd/Ctrl+Z`, a documented region shortcut, or an inline control beside the affected item).

### 4. One email + one mobile push per comment *(Item 5 — Medium-high: severe fatigue + OS permission revocation)*
* **Why it fails:** Firing 15 emails and 15 pushes in 4 minutes trains watchers to mute CinderTrack globally or revoke mobile push permissions—losing the channel for genuinely urgent alerts. It also notifies people who are already reading the thread.
* **Fix:**
  * **Active-context suppression:** When the watcher has that exact thread open and focused, suppress push, email, and floating toasts; render live inline (with a subtle `"New replies below"` cue if scrolled up).
  * **Burst coalescing & ceiling:** Hold watched-thread comments in a short grouping window (**2–5 minutes**, starting value to test) and send one grouped summary (e.g., `"15 new comments on [Task]"`). If a category still spikes (**>3–5 off-app pings in 10 minutes**, starting value to test), fold subsequent non-critical items into a single summary pointing to the inbox.
  * **Move ambient chatter to an in-app inbox + digest:** Group rows by task with `Unread` / `All` views, a direct jump link, and a row-level mute control (keep `"Mark all read"` separate from active system warnings). Default settings to calm: direct `@mentions`/assignments immediate, watched threads in-app + daily/hourly digest (**push off**), product updates off.
  * **Channel hygiene:** Add quiet hours with an explicit active timezone, state mandatory security/billing notices in a plain separate note (no fake disabled toggles), and align mobile OS interruption tiers honestly (**Passive/Silent** for summaries, **Active/Default** for mentions—never Time-Sensitive or Critical for comments).

### 5. Four stacked full-width global banners *(Item 2 — Medium: banner blindness + lost operational warnings)*
* **Why it fails:** Stacking four bars steals workspace height and trains users to tune out the entire top edge—burying the one warning that affects live work (**degraded sync**) behind promotional and low-urgency noise.
* **Fix:** Enforce **one global system banner slot** above the workspace, never stealing focus, with icon + text severity cues and this priority order: **(1)** data safety/outage, **(2)** account/billing interruption, **(3)** degraded capability/maintenance. Collapse any lower-priority active system notices into a compact link (e.g., `"1 other workspace notice"`). Re-route the current four items:
  * **Degraded-sync warning:** stays in the **single global banner slot** (persistent until resolved or dismissed; deduplicated on reconnect retries with latest status).
  * **Browser update hint:** move to a dismissible notice inside Settings/help—only promote to a section or global notice if the browser actually breaks core editing.
  * **14-day trial countdown:** move to a quiet persistent plan indicator in the sidebar/account menu or Billing page; reserve the global banner for actual billing interruptions (e.g., failed renewal or impending suspension).
  * **New-feature promo:** remove from the system banner slot entirely and place in a dismissible in-context card or "What's new" surface.

---

### Recommended rollout order

| Phase | Items | Goal |
|---|---|---|
| **Fix first** | #3 (Trash/History or alertdialog), #1 (persistent inline save failure + Retry), #4 (pre-mounted live regions, no `.focus()`) | Eliminate data loss and make alerts reliable and accessible |
| **Fix next** | #5 (suppression, coalescing, inbox + digest defaults, quiet hours), #2 (single-slot system banner; evict promo/trial/hint) | Stop alert fatigue and restore trust in real warnings |

* If you want to follow up, share your Trash retention policy (or confirm whether permanent delete is required) so we can finalize the delete flow and notification-settings screen.
* The exact alert wording (error copy, digest subject lines, banner text) should be tuned in a separate microcopy pass once these surface and timing rules are set.
