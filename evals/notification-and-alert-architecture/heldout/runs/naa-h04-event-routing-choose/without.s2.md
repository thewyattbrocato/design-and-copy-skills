### Quick overview

| # | Event | Interrupt? | Primary UI surface | Delivery channel |
|---|---|---|---|---|
| 1 | Copy share link | No | Inline control state (`Copied ✓`) | In-app only |
| 2 | Annual card charge failed (5-day grace) | Persistent, non-blocking (admins only) | Non-dismissible banner + Billing inline alert | In-app banner + email (cadenced retries) |
| 3 | 14 CSV files finish over 20s | No per-file; quiet summary | Expandable progress drawer / bottom tray | In-app only (1 summary toast optional) |
| 4 | @mention while logged out | Async only | Notification center + unread badge | Email (+ chat/Slack if connected); optional push |
| 5 | Invoices table filter (240 → 18) | No | Inline filter chips + result count + URL | In-app state change only |
| 6 | Scheduled DB maintenance (read-only) | Moderate, advance awareness | Dismissible pre-window banner → slim non-dismissible active banner + disabled writes | In-app + email (affected/admins) + status page |
| 7 | Permanently delete workspace & billing history | Yes (blocking) | Blocking destructive modal with type-to-confirm | In-app modal + post-action audit email |
| 8 | 3-minute background PDF export finishes | Light, non-blocking | Actionable toast + Jobs/Downloads tray + inbox item | In-app (+ email fallback if tab closed/opted in) |

---

### Event-by-event rationale

1. **User clicks "Copy share link" — Do not interrupt**
   - **Surface & channel:** In-app inline swap on the button itself (`Copy link` → `Copied ✓` for ~1.5–2 seconds, then reset). Skip email, notification center, and banners. Only fall back to a subtle toast if triggered via a keyboard shortcut or a menu that immediately closes (so the original control is no longer visible).
   - **Why:** The user initiated the action and is looking directly at the button. Inline feedback confirms success where their eyes already are without shifting focus or stacking toasts on repeated clicks.

2. **Annual credit card charge failed; grace period starts in 5 days — Persistent, role-scoped interruption**
   - **Surface & channel:** A **non-dismissible top banner** (or one that reappears each session) plus an inline alert in Settings → Billing with the exact cutoff date and a direct `Update payment method` button—scoped to **billing owners/admins**. Pair with **transactional email** on a short retry cadence (e.g., Day 0, Day 3, and 24 hours before restriction). Don't alert non-admin members during the 5-day window unless workspace access is actually about to become restricted.
   - **Why:** High business stakes and a real deadline mean an auto-dismissing toast could be missed entirely, while a global modal 5 days early blocks productive work. Scoping to billing owners reaches the people who can resolve it without alarming the rest of the workspace.

3. **14 CSV files dropped in import queue, finishing over 20s — Do not interrupt per file**
   - **Surface & channel:** A **persistent compact progress drawer or bottom-corner tray** showing aggregate progress (e.g., `Importing 6 of 14…`) with expandable per-file statuses. Resolve to a **single summary** (`14 imported` or `12 imported, 2 failed — View errors`). In-app only; at most one brief completion toast if the user collapsed the tray or left the import screen—never 14 sequential toasts or 14 emails.
   - **Why:** Individual toasts create visual clutter, block corner UI, and spam screen-reader live regions. Batching into one tray keeps progress legible and gives failures one clear place to inspect without punishing the user for importing in bulk.

4. **Teammate mentions you in a review comment while logged out — Async notification**
   - **Surface & channel:** **Email** (with a brief 2–5 minute batching delay to catch rapid follow-ups or edits, suppressed if you log back in before it sends) and **connected chat/Slack DM** if enabled, respecting user mute/digest/quiet-hours settings. Opt-in push only. When back in the app, show an **unread badge + notification center entry** deep-linking to the exact highlighted comment.
   - **Why:** In-app surfaces alone can't reach someone who is logged out. Mentions are directed and actionable, warranting a single external ping while keeping the in-app inbox as the durable record.

5. **Status filter applied on invoices table (240 → 18 rows) — Do not interrupt**
   - **Surface & channel:** Pure inline state update: **active filter chip(s)** with `×` and `Clear filters`, a visible **result count** (`Showing 18 of 240 invoices`), and **URL query sync** so the filtered view is shareable/refreshable. No toast, no banner, no notification entry. (A polite screen-reader announcement of the new count is fine as long as focus stays put.)
   - **Why:** The rows updating is the primary feedback, and the chip + count prevent confusion about missing rows. Adding alert chrome for routine view filtering creates pure noise.

6. **Scheduled DB maintenance Sunday 02:00–02:30 UTC (read-only) — Moderate, phased notice**
   - **Surface & channel:**
     - **Before the window (e.g., 48–72h out):** **Dismissible banner** showing localized time alongside UTC (e.g., `Sun 02:00–02:30 UTC`), what's impacted (reads work; writes/exports paused), and a link to the status page. Remember dismissal per user and maintenance ID. Pair with **advance email** for admins or users with scheduled exports impacted, plus the **status page / webhook**.
     - **During the window:** Switch to a **slim, non-dismissible active banner** and **disable write buttons inline** with explanatory tooltips (`Paused for maintenance until 02:30 UTC`).
   - **Why:** Workspace-wide read-only mode warrants durable advance notice and clear degraded-mode affordances during the window, so users don't lose work or hit generic errors—but a forced modal days earlier needlessly interrupts people who may not even be online then.

7. **User clicks "Permanently delete workspace and all billing history" — Hard blocking interruption**
   - **Surface & channel:** A **blocking confirmation modal** (focus trapped inside) naming the exact workspace and consequences (data, exports, member access, billing history, irreversibility), clear button labels (`Cancel` as default safe focus vs. destructive `Delete workspace`), and **type-to-confirm friction** (typing the workspace name; re-auth if required by policy). After confirmation, send a **post-action audit email** to workspace owners noting who deleted it and when.
   - **Why:** This is the textbook justification for a modal: irreversible, high-blast-radius, and multi-user. Friction stops accidental clicks, and the follow-up email serves as a security/audit record. *(If tax/compliance requires retaining invoices, consider blocking hard-deletion of billing records or adding an "Export billing history first" step inside the modal.)*

8. **3-minute background PDF export finishes after navigating away — Light, non-blocking nudge**
   - **Surface & channel:** A **persistent/longer-lived toast** (or manual dismiss) with a direct `Download PDF` action—not a modal and not a surprise auto-download—paired with a **top-bar Jobs/Downloads tray indicator** and a **notification center entry** pointing to an export history list (showing link expiry). Add an **optional email** (link back to download) if the user closes the tab or opts in for long exports.
   - **Why:** Three minutes breaks context; the user navigated away specifically to keep working. A modal would hijack their current task, while a fleeting toast alone disappears if they stepped away or switched tabs—pairing it with a durable tray/inbox entry covers both cases.

---

### Rule of thumb across the set
- **Never interrupt** routine, reversible, or self-evident actions (#1, #5) or every tick of a batch (#3).
- **Never rely on auto-dismissing toasts** for deadlines (#2), scheduled downtime (#6), or work users might miss while away (#8).
- **Reserve blocking modals** for irreversible, high-blast-radius decisions (#7), not announcements or passive reminders.
