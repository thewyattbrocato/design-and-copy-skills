## Core Diagnosis

CinderTrack's two symptoms feed each other: **over-alerting low-value events** trains users to ignore banners, mute push notifications, and filter emails, while **under-protecting high-value events** drops real failures silently or makes mistakes irreversible. There is no severity model separating passive status, recoverable actions, persistent errors, and marketing—every event grabs whatever loud surface was convenient to ship.

| # | Current behavior | Severity | Primary harm |
|---|---|---|---|
| **3** | 3.5s Undo toast → permanent delete, no trash | **P0 — Critical** | Irreversible data loss; timing accessibility failure |
| **1** | Autosave failure → red top-right toast, auto-dismiss 3s | **P0 — Critical** | Silent/missed loss of unsaved work; no recovery path |
| **4** | Dynamic `<div aria-live="assertive">` + `.focus()` | **P0 — Critical** | Dropped announcements + hijacked keyboard focus |
| **2** | Up to 4 stacked full-width banners | **P1 — High** | Banner blindness hides degraded-sync warning; lost viewport |
| **5** | 1 email + 1 push per comment (15 in 4 min) | **P1 — High** | Triggers OS muting/email filters, breaking urgent alerts |

---

## Item-by-Item Critique

### 1. Autosave failure: red top-right toast, 3s auto-dismiss (`P0`)
- **What's broken:** Transient toasts are the wrong surface for work-at-risk errors. Top-right sits outside the user's focal area (especially on wide monitors), and auto-dismissing after 3 seconds guarantees missed errors whenever someone switches tabs, looks away, or reads slowly—failing WCAG 2.2 SC 2.2.1 (*Timing Adjustable*). Repeated save failures also spam back-to-back toasts instead of reflecting one state. Color alone (red) fails SC 1.4.1 (*Use of Color*) without an icon and explicit wording.
- **Fix:**
  - Replace the toast with a **persistent inline save-status indicator** near the task/document header (`Saving…` → `Saved` → `Offline — saved locally` / `Couldn't save — Retry`).
  - Queue unsaved edits locally (e.g., `IndexedDB`) and retry with backoff so transient drops don't lose work.
  - Only escalate to a persistent, manually dismissible banner/modal when local storage also fails, the session expires, or a merge conflict needs input—never auto-dismiss an unresolved error.
  - Add an icon + clear label + recovery action (`Retry now`, `Copy edits`, or `Sign in`), and trigger a `beforeunload` guard when unpersisted edits exist.

### 2. Up to four stacked full-width banners (`P1`)
- **What's broken:** A critical data-integrity notice (`degraded sync`) shares the exact same container style and priority as marketing (`new-feature promo`), billing pacing (`14-day trial countdown`), and passive maintenance (`browser update hint`). Stacking four consumes prime vertical space, shifts layout if loaded asynchronously, and triggers banner blindness—users tune out the entire strip and miss the one warning that actually matters.
- **Fix:**
  - **Hard cap: 1 workspace banner visible at a time**, driven by a priority queue:
    1. **Degraded sync / data risk** → stays as the banner (suppresses everything below it while active).
    2. **Trial countdown** → demote to a compact chip/pill in the sidebar or top bar; only promote to a banner in the final 24–72 hours or once expired.
    3. **Browser update hint** → one-time dismissible notice (or scoped to settings/affected views); only banner if core features are actually broken in that browser.
    4. **New-feature promo** → remove from the banner system entirely. Move to a "What's new" menu badge, release-notes feed, or subtle empty-state card.
  - Persist per-user dismissal state so dismissed non-critical notices stay gone across reloads.

### 3. Delete task: 3.5s Undo toast → permanent deletion (`P0`)
- **What's broken:** A 3.5-second expiring toast is a reflex test, not a safety net. It violates WCAG 2.2 SC 2.2.1 for anyone who needs more time to read, move a pointer, or navigate by keyboard/switch/magnifier—and permanently destroys tasks, attachments, comments, and cross-references on a single misclick.
- **Fix:**
  - **Switch to soft delete + a Trash / Recently Deleted view** (e.g., 30-day retention with restore and an activity/audit log).
  - Keep the **Undo** toast as a *fast convenience shortcut*, not the sole safeguard: extend duration to ~8–10 seconds, pause the timer on hover and keyboard focus, and wire `Cmd/Ctrl+Z`.
  - Reserve explicit confirmation modals strictly for genuinely irreversible actions (e.g., *Delete forever* inside Trash or deleting a whole workspace)—never on routine soft deletes.

### 4. Dynamic `<div aria-live="assertive">` + `.focus()` (`P0`)
- **What's broken:** This fails both screen-reader reliability and keyboard ergonomics:
  - **Unreliable announcements:** Assistive tech expects live regions to exist in the DOM *before* text changes. Dynamically mounting a new `aria-live` container with content already inside it frequently drops the announcement entirely.
  - **Broken focus handling:** Calling `.focus()` on a toast container (which isn't even reliably focusable without `tabindex="-1"`) hijacks focus from active inputs, closes menus, breaks WCAG 2.2 SC 2.4.3 (*Focus Order*), and contradicts SC 4.1.3 (*Status Messages*, which explicitly calls for announcements *without receiving focus*). Focusing an assertive live region also risks double-reading or cutting off the announcement, then dumping focus to `<body>` when the toast vanishes.
  - **Over-interrupting:** Marking every toast `assertive` interrupts ongoing reading/typing for routine confirmations ("Saved", "Copied link").
  - **DOM leaks & collisions:** Appending a fresh `<div>` per event creates orphaned nodes and overlapping announcements during bursts.
- **Fix:**
  - Mount **two persistent, empty live regions once** in the app shell:
    - One `role="status"` / `aria-live="polite"` (`aria-atomic="true"`) for routine confirmations, undo notices, and low-priority updates.
    - One `role="alert"` / `aria-live="assertive"` strictly for critical, time-sensitive errors (deduplicated/throttled so repeated failures don't shout continuously).
  - Update their text content in place (clear and re-insert cleanly if identical text repeats so AT re-announces it), keep decorative icons `aria-hidden="true"`, and **remove `.focus()` completely** for passive/status toasts.
  - Use a real `role="alertdialog"` modal only when an error requires immediate blocking input, trapping focus intentionally and returning it to the trigger on close.

### 5. Comment threads: 1 email + 1 push per comment (`P1`)
- **What's broken:** 1:1 fan-out across two interruptive channels turns a 15-comment discussion into 30 alerts in 4 minutes. It treats passive replies, direct `@mentions`, and blockers identically, alerts users who are actively staring at the same thread, and pushes users to **mute CinderTrack at the OS level or auto-archive its emails**—destroying reliability for alerts they actually want.
- **Fix:**
  - **Debounce / batch per thread:** Collapse bursts over a 2–5 minute quiet window (with a max-wait cap, e.g., 10–15 min) into one alert: *"4 new comments on 'Q3 Launch' from Alex, Sam, and 2 others"*.
  - **Route by signal and presence:**
    - **In-app inbox:** Immediate, always on (source of truth).
    - **Presence suppression:** Don't send push/email while the user is actively viewing that thread; clear stale mobile notifications once read in-app.
    - **Mobile push:** Default to high-signal triggers only (`@mention`, assignment, direct reply), with OS notification grouping/collapse keys per thread and a per-thread rate cap.
    - **Email:** Default to batched digests (short delay or hourly/daily for general watchers), never 1:1 per comment.
  - Expose per-thread levels (**All activity / Mentions & assignments / Muted**) plus one-click mute/unsubscribe in emails and push actions.

---

## What to Fix First (Priority Order)

1. **P0 — Stop permanent data loss (#3, then or alongside #1):**
   - Ship **soft-delete + Trash (#3)** first if your data model makes a `deleted_at` flag quick—it immediately eliminates irreversible misclick losses. Also extend the Undo toast and pause it on hover/focus.
   - Immediately pair with **persistent autosave status + local retry queue + non-dismissing error state (#1)**. Fixing annoyance before fixing data loss leaves users losing real work silently.
2. **P0 — Rebuild the announcer service (#4):**
   - Usually a small, isolated frontend change (one shared live-region module, delete `.focus()`). Do this right alongside #3 and #1 so the rebuilt autosave and undo feedback are announced reliably and stop breaking keyboard focus.
3. **P1 — Enforce a 1-banner priority queue (#2):**
   - Fast UI policy win that immediately frees vertical space and puts `degraded sync` back where people will actually see it, while establishing the shared severity taxonomy below.
4. **P1 — Debounce and route comment notifications (#5):**
   - Largest backend/infra lift (queues, presence, digest templates, preferences UI), so sequence it after the data-safety and focus fixes. *Quick interim stopgap:* add a simple 2–5 minute per-thread debounce + OS push collapse key before building full presence suppression and digest settings.

---

## Target Channel Matrix (So This Doesn't Regress)

| Event class | Example | Default channel | Persistence / dismissal | Screen reader |
|---|---|---|---|---|
| **Routine confirmation** | Task copied, link shared | Inline state or subtle toast | Auto-dismiss 4–5s | `polite` |
| **Recoverable action** | Task deleted (soft) | Trash + Undo toast (8–10s, pauses on hover/focus) + `Cmd/Ctrl+Z` | Trash retains 30 days | `polite` |
| **Unresolved error** | Autosave failed, sync degraded | Inline header status / 1 top banner | Persists until resolved/acknowledged; includes action | `assertive` (throttled) |
| **Blocking critical** | Session expired, permanent purge | Modal (`role="alertdialog"`) | Manual resolution; restores focus on close | Managed modal focus |
| **Collaboration burst** | Watched thread comments | In-app inbox immediate; push for `@mentions`/assignments; batched email | Read state + OS grouping | None unless focused |
| **Product / billing** | Feature promo, 14-day trial | "What's new" feed; quiet sidebar/header chip | Dismissible per user (banner only in final 24–72h of trial) | None |

---

## What to Keep

- **Having an immediate Undo affordance** on delete—just back it with Trash so it's a shortcut, not a cliff.
- **Surfacing degraded sync at workspace scope**—once promos and hints stop competing for that slot, it earns the banner.
- **Intent to announce status changes to screen readers**—swap the implementation to persistent live regions rather than dropping announcements.
- **Real-time tracking of watched threads**—keep it immediate inside the in-app inbox while throttling external push/email.

---

## Quick Verification Checklist

- **#1 (Autosave):** Kill network/DevTools offline, edit a task, wait 10s, switch tabs, return—verify the failure state is still visible, offers Retry, and restores edits after reconnect.
- **#2 (Banners):** Force all 4 conditions active simultaneously—verify only the degraded-sync banner renders, promos live outside the banner strip, and dismissed non-critical notices don't reappear on reload.
- **#3 (Delete):** Delete a task, wait 15s (past Undo expiry), and confirm full restoration from Trash with comments/links intact; verify Undo pauses while hovered or focused.
- **#4 (A11y):** Trigger routine and error alerts while typing in a form field using NVDA+Chrome and VoiceOver+Safari—verify focus never leaves the input, routine alerts announce politely, and errors announce reliably without doubling.
- **#5 (Comments):** Post 15 comments across 4 minutes—verify watchers receive 1 batched email/digest (or 0 if viewing the thread) and grouped/high-signal push notifications, not 30 alerts.
