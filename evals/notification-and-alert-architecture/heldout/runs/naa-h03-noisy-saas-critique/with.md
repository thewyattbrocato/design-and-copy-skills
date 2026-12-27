Ranked by user harm (irreversible data loss and accessibility barriers first, fatigue and banner blindness second):

---

### 1. Permanent task deletion after a 3.5-second Undo toast *(Current #3 — Critical: Data loss + WCAG 2.2.1)*
- **Why it fails:** 3.5 seconds with no pause and no Trash or history turns a slow read, screen-magnification pan, or keyboard Tab traversal into permanent data loss. Putting `[Undo]` in a transient toast without a shortcut or durable fallback fails anyone who misses the window.
- **Fix:**
  - **Add a durable recovery path first:** soft-delete tasks into a **Trash / Archive** view (or version history) so missing a toast never destroys data. If deletion truly must remain irreversible with no Trash, replace the toast with a **blocking `role="alertdialog"` confirmation modal** naming the consequence.
  - **Fix persistence:** Keep the single-slot Undo toast visible until acted on, dismissed (`Esc` or close button), or replaced by a newer action. If your product requires auto-dismiss, use **8–10 seconds** *(starting value to test, never 3.5 s)* and **pause the timer on pointer hover, keyboard focus, and hidden tab**.
  - **Fix keyboard access & bursts:** Support `Cmd/Ctrl+Z` (when no text input captures undo), keep an inline `"Task deleted · Undo"` placeholder or documented region shortcut so users do not have to Tab to the end of the DOM, and support `Esc` to dismiss. Collapse rapid deletes into one bar (`"3 tasks deleted · Undo"`) instead of stacking.

### 2. Autosave failure in a 3-second red toast *(Current #1 — Critical: Data loss)*
- **Why it fails:** An auto-dismissing toast disappears while users are looking elsewhere, leaving them assuming edits saved when they did not. Top-right placement separates the error from the task being edited, offers no retry path, risks spamming toasts on retry loops, and relies on red color alone if text/icon severity cues are missing.
- **Fix:**
  - **Persist the error where the user works:** Move failed autosaves to a persistent **inline/section message** inside the affected editor or header (e.g., explicit error icon + `"Changes not saved"` + `Retry` button + last-saved time) until resolved or explicitly dismissed. Keep local unsaved input intact.
  - **Keep routine saves quiet:** Show successful autosaves as a passive inline `"Saved"` timestamp, not a toast.
  - **Deduplicate retries:** Key repeated failures by fault + task ID so subsequent retry failures update the one active message with a count and latest timestamp instead of spawning fresh alerts. Escalate to the single global banner only when saving is broken workspace-wide.
  - **Pair color with icon + text** and announce the state transition (not every retry) via the pre-mounted `role="alert"` container.

### 3. Dynamically mounted `aria-live="assertive"` div + `.focus()` *(Current #4 — High: Accessibility barrier)*
- **Why it fails:** Three defects compound here:
  1. Screen readers register live regions on mount and announce *subsequent* text changes; dynamically appending a populated `<div aria-live="assertive">` drops announcements across browser/screen-reader combinations.
  2. Calling `.focus()` on a non-blocking toast yanks keyboard, screen-reader, and zoom users out of their active task mid-keystroke.
  3. Using `assertive` (`role="alert"`) for every toast interrupts speech for routine confirmations.
- **Fix:**
  - **Pre-mount two empty live-region containers** once inside the app shell on initial load (never conditionally unmounted), both with `aria-atomic="true"` so full messages are read cleanly:
    - Polite: `role="status"` (implicit `aria-live="polite"`) for routine confirmations, counts, and soft-delete notices.
    - Assertive: `role="alert"` (implicit `aria-live="assertive"`) strictly for urgent errors, failed saves, and connection loss.
  - **Mutate text inside the existing container** (clearing/resetting cleanly so identical back-to-back messages still announce) and coordinate it with visual toasts so screen readers do not double-announce the toast and close button. Never put interactive controls inside a screen-reader-only live region.
  - **Remove `.focus()` from all toasts and banners.** Move and trap focus only on blocking `role="alertdialog"` modals, restoring focus to the triggering element on close.

### 4. One email + one mobile push per comment *(Current #5 — High: Alert fatigue + channel revocation)*
- **Why it fails:** Sending 15 emails and 15 pushes in 4 minutes trains users to ignore CinderTrack or revoke OS push permissions outright — breaking delivery when an urgent mention or outage later arrives.
- **Fix:**
  - **Coalesce bursts:** Hold comments on the same task in a **2–5 minute** grouping window *(starting value to test)* before sending off-app messages, collapsing them into one summary (`"15 new comments on Task X"`).
  - **Suppress active context:** If the watcher currently has that exact task open and focused, suppress email, push, and floating toasts; show live updates inline (with a subtle `"New replies below"` pill if scrolled up).
  - **Cap spikes + add cooldowns:** If a category crosses **3–5 off-app pings in 10 minutes** *(starting value to test)*, fold further non-critical events into one summary notification instead of flooding the lock screen.
  - **Separate real-time from digests with quiet defaults:** Set defaults so watched-thread comments go to a grouped **in-app inbox** (Unread / All views, `"Mark all read"` kept separate from unresolved system warnings, calm dot/capped badge, and one-click per-thread mute) and an **email digest** (hourly/daily/weekly), with **mobile push off** by default for general thread chatter. Reserve immediate push/email for direct `@mentions`, assignments, approvals, and critical account/system events — mapped honestly to mobile OS tiers (`Passive` for summaries, `Active` for mentions, `Time-Sensitive` only for imminent urgent events).
  - **Group settings by human activity × channel** (3–6 categories: direct mentions/assignments, followed activity, background jobs, product updates), add **quiet hours with explicit timezone** and plain breakthrough rules, and list mandatory security/billing emails in a separate plain note (no greyed-out fake toggles).

### 5. Up to four stacked full-width global banners *(Current #2 — Medium-High: Banner blindness + layout clutter)*
- **Why it fails:** Four stacked bars steal the top of the workspace and bury the one banner that affects work right now (**degraded sync**) under promos and low-urgency hints — teaching users to dismiss or ignore the whole slot.
- **Fix:**
  - **Enforce one global banner slot** at a time above the workspace, prioritized strictly:
    1. Data safety or outage (edits cannot save, service unavailable)
    2. Account or billing interruption (failed renewal, impending suspension)
    3. Degraded capability or scheduled maintenance (**degraded sync** lives here, deduplicated with timestamp until resolved)
  - **Remove non-system messages from the banner slot:**
    - *New-feature promo:* Move to a dismissible in-context card, changelog, or opt-in news surface — never the alert slot.
    - *14-day trial countdown:* Move to billing/account UI or a compact workspace-menu indicator; promote to the banner only when a billing interruption or imminent cutoff requires action.
    - *Browser update hint:* Keep as a compact dismissible account/settings notice unless the browser genuinely breaks core functionality.
  - If two legitimate *system* notices collide, show the highest-priority one and roll the rest into a single compact link (`"1 other workspace notice"`). Expose the banner as a landmark/region with non-color severity cues (icon + wording); never call `.focus()` on it.

---

### What to fix first (shipping sequence)

1. **Patch immediately (data safety + accessibility blockers):**
   - Stop deleting tasks permanently after 3.5 s (ship Trash/soft-delete *or* switch to a blocking `role="alertdialog"` immediately) and remove auto-dismiss from failed autosaves (move inline + persist + Retry).
   - Replace the dynamic `assertive` div + `.focus()` with pre-mounted empty `status` and `alert` containers and stop stealing focus.
2. **Patch next (stop permission loss & fatigue):**
   - Add 2–5 min comment coalescing, active-tab suppression, spike caps, and flip watched-thread push off by default (email to digest).
3. **Clean up surface hierarchy & self-serve controls:**
   - Collapse top banners to a single prioritized system slot and evict promos/trial countdown/browser hints; pair with a grouped notification inbox (per-thread mute) and activity × channel preferences with timezone-aware quiet hours.

---

### Target routing summary

| Event | Surface | Persistence | Off-app channel (default) | Live region / focus |
|---|---|---|---|---|
| Autosave succeeds | Passive inline (`"Saved"`) | Until next edit | None | None (silent) |
| Autosave fails | Inline/section message + `Retry` | Until resolved/dismissed; deduplicated | None (global banner if outage) | Pre-mounted `role="alert"`, no `.focus()` |
| Delete task (soft delete) | Single-slot Undo toast + Trash | Persistent (or 8–10 s* w/ hover/focus pause) | None | Pre-mounted `role="status"`, no `.focus()` |
| Delete task (no Trash) | Blocking confirmation dialog | Until explicit choice | None | `role="alertdialog"`, trap & restore focus |
| Degraded sync | Single global top banner | Until resolved; deduplicated | None / status page | Non-focus region (`status` or `alert` by severity) |
| Promo / trial countdown / browser hint | News card / account UI / settings notice | Dismissible | Off (or opt-in) | None |
| Watched-thread comments | In-app inbox (grouped row) | Until read (distinct from active alerts) | Push off; email digest (2–5 min* coalesce; active-tab suppressed) | None / silent badge update |

*\*Starting values to tune against real user behavior.*

- **Assumed context:** CinderTrack supports soft-delete feasibility and web/mobile push + email; if Trash cannot ship quickly, swap in a blocking confirmation modal before changing toast timing.
- If you want to draft the exact replacement strings (for failed autosave, degraded sync, and coalesced comment digests) or design the preferences matrix next, flag which one and we can spec it separately.
