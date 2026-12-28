Here is the alert mapping for Loomline, ranked by how much each event warrants interrupting the user.

### At-a-glance map

| # | Event | Interrupt? | Primary UI Surface | Delivery Channel | Avoid |
|---|---|---|---|---|---|
| 1 | Copy share link | **No** | Inline button state (`Copied` + checkmark) | In-app only | Toast, banner, notification center, email |
| 2 | Charge failed; grace period in 5 days | **Persistent, non-blocking** (until lock) | Persistent top banner + Billing settings alert | In-app + email (billing admins/owners only) | Auto-dismissing toast; hard modal before grace ends; alerting all members |
| 3 | 14 CSV imports finishing over ~20s | **No (consolidated)** | Single inline queue or bottom-corner progress tray | In-app only (1 summary/email only if failures or user leaves) | 14 separate toasts or inbox items |
| 4 | `@mention` while logged out | **No live interrupt** | Notification center (inbox + unread badge) with deep link | Email (+ optional Slack/push per prefs), briefly batched | Modal on next login; unbatched per-comment email bursts |
| 5 | Invoices table filter (240 → 18 rows) | **No** | Filter chip + inline count (`18 of 240`) + `Clear filters` | In-app only | Toast, banner, notification center |
| 6 | Scheduled DB maintenance (read-only) | **Advance: dismissible; Live: persistent non-modal** | Advance dismissible banner; live read-only banner + disabled write controls | In-app + advance email + status page | Blocking modal days ahead; UTC-only time; silent failed saves |
| 7 | Permanently delete workspace & billing history | **Yes — blocking** | Destructive confirmation modal (type-to-confirm) | In-app modal; post-action email receipt / audit log | Soft toast / "undo" pattern; generic `OK` button |
| 8 | 3-min PDF export finishes on another page | **Light, non-blocking** | Actionable toast (`Download PDF`) + Exports/inbox record | In-app; email with link only if user left or opted in | Blocking modal; fleeting toast as the *only* record |

---

### Per-event breakdown

1. **User clicks "Copy share link" — Do not interrupt**
   - **Surface & channel:** Local, inline button swap (`Copy share link` → checkmark + `Copied`, reverting after ~2–3s) with a polite `aria-live="polite"` announcement for screen readers. In-app only.
   - **Why:** It's a trivial, instant, synchronous action with zero risk, and the user's eyes are already on the button. Feedback belongs at the point of action without shifting focus or cluttering a toast stack or inbox.

2. **Annual credit card charge failed; workspace enters grace period in 5 days**
   - **Surface & channel:** For **billing admins/owners**, a persistent, non-dismissible (or session-snoozable) warning banner across workspace pages with the exact deadline and an **"Update payment method"** CTA, plus an alert in Billing settings. Pair with **immediate email** and escalating reminders (e.g., 48h and 24h before grace expires). Keep **regular members** shielded until disruption is imminent, when a brief neutral banner ("Ask a workspace admin to update billing") is enough.
   - **Why:** High business stakes with a concrete deadline and a required owner action. Annual billing contacts may not log in during those 5 days, so email is essential; a toast disappears too fast, while a blocking modal prematurely stops work during the grace window.

3. **User drops 14 CSV files into an import queue (~20s, finishing one by one)**
   - **Surface & channel:** **One live-updating progress surface** (inline queue panel or compact bottom-corner tray) showing aggregate progress (`Importing 6 of 14…`) plus per-file rows, resolving in place to a single summary (`14 imported` or `12 imported, 2 failed — Review errors`). In-app only while active; emit a single inbox entry or email only if failures need follow-up or the user leaves the app.
   - **Why:** Fourteen individual completion toasts create visual spam that hides real errors. Consolidating into one stateful tray keeps the user informed without interrupting work and scales cleanly whether they drop 14 files or 140.

4. **Teammate mentions you in a review comment while you are logged out**
   - **Surface & channel:** **In-app notification center** (bell icon + unread count badge) with author, snippet, and a deep link to the exact comment thread, plus **out-of-band email** (and optional Slack/Teams/push if enabled). Apply a short debounce/batch window (e.g., 2–5 minutes) so a burst of replies collapses into one email, and suppress email if the user opens the thread in-app first.
   - **Why:** The user is offline and someone expects their input, so an off-app channel plus a durable inbox record ensures the mention isn't lost—without popping a disruptive modal or firing replay toasts when they log back in.

5. **User applies a status filter on the invoices table (240 → 18 rows) — Do not interrupt**
   - **Surface & channel:** **Inline state updates only**: active filter chip(s) (e.g., `Status: Paid ×`), a clear count (`Showing 18 of 240 invoices`), a `Clear filters` control, and a polite `aria-live="polite"` update for assistive tech. No external channel or alert surface.
   - **Why:** Filtering is high-frequency, direct-manipulation, and instantly reversible; the result is already visible in front of the user. Persistent inline filter state makes the narrowed view legible while they inspect it—any toast or alert is pure noise.

6. **Scheduled database maintenance window (Sunday 02:00–02:30 UTC, read-only mode)**
   - **Surface & channel:**
     - **Advance (48–72h out):** Dismissible top-of-page informational banner showing the window in **both the user's local timezone and UTC**, clarifying what works (viewing) and what pauses (writes/new mutations). Pair with an **advance email** (especially for admins and users with scheduled exports/reviews) and a **status page** notice.
     - **During the window:** Switch to a **non-dismissible status banner** and disable write controls with short inline reason tooltips (plus a status page link).
   - **Why:** It affects everyone on a fixed schedule, so advance email + status page covers off-hours users and automated workflows. Making the advance banner dismissible prevents banner blindness all week; locking down write actions with a live banner prevents silent failed saves during the actual 30 minutes.

7. **User clicks "Permanently delete workspace and all billing history"**
   - **Surface & channel:** **Blocking destructive confirmation modal** (focus-trapped, not dismissed by clicking the backdrop). Clearly list what's destroyed (workspace data, exports, reviews, billing history, member access—plus a note if billing records matter for audit/tax retention, and an optional export link), require **type-to-confirm** (exact workspace name) and recent re-authentication if stale, and label the action button explicitly (`Permanently delete workspace`). After deletion completes, send an **immutable confirmation email / audit notice** to the actor and workspace owners.
   - **Why:** This is the one event where deliberate friction is right. The action is irreversible with wide blast radius and legal/billing consequences, so an "Undo" toast cannot protect against it, and the post-deletion email provides a permanent off-app audit trail.

8. **3-minute background PDF export finishes while the user is on another page**
   - **Surface & channel:** A **non-blocking completion toast** with a direct **`Download PDF`** (or `View export`) button—held longer than usual or manually dismissible—**paired with a durable entry in the notification center / Exports history** (with an unread indicator). Send an **email with a secure link** only if the user closed the tab, went idle, or opted into email notification when starting the job.
   - **Why:** The user intentionally moved on to another task and shouldn't lose focus to a modal. At the same time, a 3-minute artifact shouldn't vanish behind a 4-second toast if they step away—pairing the quick-action toast with a persistent Exports/inbox record guarantees easy one-click retrieval.

---

### Quick rule of thumb to keep Loomline consistent
- **Do not interrupt at all:** User-initiated, instant, reversible actions where the outcome is already visible (#1, #5).
- **Consolidate, never fire per-item:** Multi-item progress happening in short bursts (#3).
- **Pair ephemeral + durable:** Long background jobs where the result has value (#8).
- **Go off-app only when urgency, absence, or auditability demands it:** Billing deadlines (#2), offline `@mentions` (#4), scheduled downtime (#6), and irreversible deletion receipts (#7).
