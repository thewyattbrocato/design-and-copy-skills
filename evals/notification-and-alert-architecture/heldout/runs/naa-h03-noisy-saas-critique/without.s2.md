### The Root Cause

Users experience CinderTrack's alerts as **both exhausting and unreliable** because every event is treated as a fire-and-forget push with no severity or persistence model:

- **Exhausting:** Low-urgency promos, trial nudges, rapid comment replies, and routine statuses grab the loudest channels (`red toast`, `full-width banner`, `aria-live="assertive"` + `.focus()`, `email + push`).
- **Unreliable:** Critical states (failed saves, permanent deletes, degraded sync) use ephemeral or buried surfaces that vanish before users can act—or never register with screen readers at all.

---

### Critique & Fixes by Item

#### 1. Autosave failure: red toast, top-right, auto-dismisses after 3s
- **What's wrong:**
  - **Silent data loss risk:** A failed save is a *persistent state* ("your work is not saved"), not a transient notification. After 3 seconds—if the user glances away, switches tabs, or reads a different pane—the warning is gone and the UI falsely implies everything is safe.
  - **No recovery path:** There is no retry control, local draft safety net, offline queue, or navigation warning (`beforeunload` / route guard).
  - **Wrong location and cadence:** Top-right sits outside the editor's focal area (worse on wide monitors). Firing a new toast on every failed retry turns a flaky connection into a spam loop.
  - **Color-only signaling:** Red alone without an icon and explicit state text fails color-blind users (WCAG 1.4.1).
- **Fix:**
  - Replace the toast with a **persistent save-status indicator** near the editing header/toolbar (`Saving…` → `Saved` → `Offline — saved locally` / `Couldn't save · Retry`). Keep the error visible until a save succeeds.
  - **Buffer edits locally** (e.g., IndexedDB/`localStorage`) with exponential-backoff auto-retry, a manual **Retry** button, and a navigation guard while unsaved changes exist.
  - **Deduplicate by state transition:** Alert once when entering the error state, not on every failed retry. Distinguish transient network blips (neutral/amber) from blocking failures requiring action like expired auth or merge conflicts (modal/prompt that preserves the draft).

#### 2. Up to four stacked full-width banners at the top of the workspace
- **What's wrong:**
  - **Banner blindness and inverted priority:** Putting a new-feature promo in the exact same channel as a degraded-sync warning trains users to ignore the top bar—so real outages go unnoticed.
  - **Viewport theft and layout shift:** Four stacked bars eat substantial vertical space (severe on laptops, split screens, and mobile) and risk layout shift / misclicks if injected asynchronously.
  - **Channel mismatch:** Billing lifecycle, marketing, browser hygiene, and live service reliability require different interruption levels.
- **Fix:**
  - **Cap global top banners at 1** and reserve that slot strictly for active system degradation, sync/data-integrity failures, or blocking account/security states.
  - Route the remaining three to appropriate, **persistently dismissible** (server-synced) surfaces:
    | Message | Target surface |
    | --- | --- |
    | Degraded-sync warning | Global top banner (single slot, stays until resolved, links to status/retry) |
    | 14-day trial countdown | Quiet badge/chip in sidebar or header; only escalate near expiry (e.g., ≤3 days) |
    | Browser update hint | Dismissible notice in settings/profile (global banner only if the app will actually break) |
    | New-feature promo | "What's New" menu dot, changelog panel, or contextual tip—never a global bar |

#### 3. Task deletion: 3.5s Undo toast, then permanent delete with no trash or history
- **What's wrong:**
  - **Irreversible data loss on a hairline timer:** 3.5 seconds isn't enough time to notice a mistake, read the toast, and move a cursor or keyboard focus to Undo—especially if the user closes the tab, drops offline, or deletes a second task that overwrites the first toast.
  - **Hard accessibility failure:** Screen-reader, switch, and magnification users cannot reliably locate and activate a disappearing control in 3.5 seconds (violates **WCAG 2.2 SC 2.2.1 Timing Adjustable**; see also **SC 3.3.4 Error Prevention**).
  - **Broken trust & audit gap:** Showing "Undo" implies safety, yet permanent removal with no Trash or history turns one accidental click into lost comments, links, and project context.
- **Fix:**
  - **Make delete soft by default** with a **Trash / Recently Deleted** view (e.g., 30-day retention, restore action, and audit log).
  - Once deletion is reversible, the Undo toast becomes a *convenience shortcut*, not the only lifeline. Extend its timeout (e.g., 7–10s), pause on hover/focus, support consecutive deletions cleanly (`Deleted 3 tasks · Undo last · View Trash`), and expose a keyboard shortcut (e.g., `Ctrl`/`Cmd`+`Z` when not inside a text input).
  - Reserve **confirmation dialogs** (naming the item and stating it cannot be undone) exclusively for hard deletes like "Delete permanently" or "Empty Trash."

#### 4. Dynamic `<div aria-live="assertive">` appended to `<body>` with `.focus()`
Every part of this pattern works against assistive technology:
- **Appending on event drops announcements:** Screen readers (NVDA, JAWS, VoiceOver) reliably monitor live regions that already existed in the DOM *before* their text changed. Mounting a new node pre-filled with text causes missed or flaky announcements.
- **Calling `.focus()` hijacks the user:** Live regions exist precisely to announce status *without* moving focus (**WCAG 2.2 SC 4.1.3**). Focusing a toast pulls users out of editors and dialogs, causes double announcements, isn't even valid on a bare `<div>` without `tabindex="-1"`, and drops focus back to `<body>`/top of page when the toast disappears (violating **SC 2.4.3 Focus Order**).
- **`aria-live="assertive"` everywhere interrupts mid-sentence:** Equivalent to `role="alert"`, it cuts off whatever the user is reading or typing. Reserve it strictly for urgent, critical failures (not routine confirmations).
- **Orphaned nodes & collisions:** Appending a fresh `<div>` per event leaks DOM nodes and collides during bursts, garbling speech output.
- **Actionable-toast trap:** Even with a fixed live region, putting the sole "Undo" button inside a transient toast fails screen-reader users; status text belongs in the live region, while actions must also live in a persistent, reachable surface (Trash, header control, or notification center).
- **Fix:**
  - Mount **persistent, initially empty** visually hidden live regions once at app startup, decoupled from toast visuals:
    ```html
    <!-- Routine updates: saved, deleted, copied, etc. -->
    <div id="sr-polite" role="status" aria-live="polite" aria-atomic="true" class="sr-only"></div>

    <!-- Rare, urgent errors only: session expired, critical sync/save failure -->
    <div id="sr-assertive" role="alert" aria-live="assertive" aria-atomic="true" class="sr-only"></div>
    ```
  - **Never call `.focus()`** on toasts or live regions (only blocking modal dialogs should capture focus).
  - Queue/throttle rapid updates, clear text before writing identical repeats (so repeat announcements still fire), and empty the text shortly afterward **without removing the container element** so virtual-cursor users don't encounter stale alerts.

#### 5. Comment threads: 1 email + 1 mobile push per comment (15 in 4 minutes)
- **What's wrong:**
  - **Notification storm drives global opt-outs:** 30 alerts in 4 minutes breaks focus and floods inboxes. Users react by muting CinderTrack entirely—causing them to later miss critical `@mentions`, assignments, and blockers.
  - **No presence awareness or read-state cancellation:** Pushing emails and phone alerts to someone actively reading the thread on desktop is pure noise.
  - **No relevance tiering or grouping:** A "+1" triggers the same interruption as a direct `@mention`, and ungrouped mobile pushes bury other apps.
- **Fix:**
  - **Presence & read-state suppression:** If the user is actively viewing the thread, deliver live updates in-app only; cancel any queued email/push if they read the thread before it sends.
  - **Debounce and batch into digests:**
    - *Email:* Wait for a quiet window (e.g., 2–5 min idle, or a 10–15 min rollup) and send **one threaded digest** (`Message-ID`, `In-Reply-To`, `References`) with one-click thread mute (`List-Unsubscribe` / RFC 8058).
    - *Mobile push:* Use collapse/grouping keys (`apns-collapse-id` / `thread-id` on APNs; `collapse_key` / tag on FCM/Web Push) and coalesce bursts into `"Alex and 3 others commented on Task X (5 new)"`.
  - **Tier by relevance:** Fire immediately only for `@mentions`, direct replies, assignments, and blockers/status changes; batch general watcher comments by default, and expose a one-click per-thread mute.

---

### What to Fix First (Priority & Sequencing)

Order by **irreversible harm first**, while capturing the fast frontend wins immediately:

| Priority | Item | Why it goes here | First shippable step |
| --- | --- | --- | --- |
| **P0 — Immediate** | **#3 Permanent delete (3.5s)** | Highest severity: irreversible data loss + hard WCAG 2.2.1 failure. | Flip deletes to soft-delete in the backend *today* (30-day retention) before finishing the Trash UI; extend/pause the Undo toast as a stopgap. |
| **P0 — Immediate** | **#1 Autosave failure (3s toast)** | High-frequency silent data loss during normal daily editing. | Replace toast with a persistent save-status indicator, navigation guard, and manual Retry; follow immediately with local draft buffering + backoff retry. |
| **P0 — Immediate** | **#4 `aria-live="assertive"` + `.focus()`** | Complete accessibility blocker that *also* breaks #1 and #3 for screen-reader users—and the fastest structural PR on this list. | Remove `.focus()` and swap dynamic nodes for persistent `sr-polite` / rare `sr-assertive` containers right alongside #1 and #3. |
| **P1 — Next** | **#2 Stacked banners** | Restores alert trust so real degraded-sync warnings stop getting ignored. | Enforce a 1-banner max with a priority router; move promo, trial, and browser hints to dismissible non-banner surfaces. |
| **P2 — Follow-up** | **#5 Comment flood** | Stops notification fatigue and global opt-outs (protecting retention). | Add presence suppression + push collapse keys + a 2–5 min email debounce window first, then add `@mention`-first defaults and one-click thread mute. |

**Bottom line:** Ship **soft delete (#3)**, **persistent save status (#1)**, and the **shared live-region fix (#4)** together as Sprint 1 to eliminate data loss and accessibility lockouts. Do **banner arbitration (#2)** next so reliability alerts are trusted again, then **comment batching (#5)** to eliminate exhaustion.
