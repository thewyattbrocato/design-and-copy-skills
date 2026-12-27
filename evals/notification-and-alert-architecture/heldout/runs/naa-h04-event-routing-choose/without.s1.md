Here is a recommended alert mapping for Loomline, organized from zero interruption to blocking confirmation, followed by the reasoning and edge cases for each event.

### Summary Matrix

| # | Event | Interrupt? | Primary UI Surface | Delivery Channel | Persistence / Key Behavior |
|---|---|---|---|---|---|
| 1 | Clicks "Copy share link" | **No** | Inline button state change | In-app only | Morph button to "Copied" (~2–3s); polite `aria-live` announcement |
| 2 | Annual card failed; grace period in 5 days | **Yes** (persistent, non-blocking) | Top-level persistent banner + Billing settings state | In-app + **Email** (+ admin Slack/webhook if set) | Non-dismissible until fixed; target billing owners/admins only |
| 3 | 14 CSVs finish one by one over 20s | **No** (per file) | Inline import queue / collapsible drawer | In-app only | Zero per-file toasts; one summary toast only when all 14 finish |
| 4 | Mentioned in comment while logged out | **No** in-app popup (out-of-band yes) | Notification inbox (bell badge) + comment highlight | **Email** (+ Slack/push if enabled) + in-app inbox | Batch/debounce mentions; no replayed toast on next login |
| 5 | Status filter narrows 240 rows to 18 | **No — no alert at all** | Active filter chip + inline count (`18 of 240`) | In-app only (URL state) | Immediate table update + Clear action; polite `aria-live` count |
| 6 | Scheduled DB maintenance (read-only) | **Low** ahead; **medium** during | Dismissible banner pre-window → persistent read-only banner during | In-app + **Email** (admins/opted-in) + status page | Show local time + UTC; disable write actions with tooltips during window |
| 7 | Clicks "Permanently delete workspace…" | **Yes — blocking modal** | Blocking confirmation modal + post-delete screen | Blocking in-app + post-action **Email** receipt | Type-to-confirm workspace name; default focus away from delete |
| 8 | 3-min PDF export finishes off-page | **Mild** (non-blocking) | Actionable toast + Notification inbox / Exports list | In-app (+ optional **Email** if tab closed/opted in) | Direct Download CTA; stays in inbox/Exports so nothing is lost |

---

### Event-by-Event Breakdown

#### 1. User clicks "Copy share link" — *Do not interrupt*
- **UI surface & channel:** Inline button state change only (in-app). Swap the icon/label to a checkmark + "Copied" for ~2–3 seconds, then revert. Use an `aria-live="polite"` region for screen readers. (Only fall back to a brief toast if the action lives inside a menu that closes immediately on click.)
- **Why:** Low-risk, synchronous action where the user's eyes are already on the button. Firing a toast pulls attention away, blocks nearby UI, and stacks awkwardly if clicked multiple times.

#### 2. Annual credit card charge failed; workspace enters grace period in 5 days
- **UI surface & channel:** Persistent, non-dismissible **workspace banner** for billing owners/admins with the exact cutoff date and a direct **Update payment method** CTA, paired with a status alert inside Billing settings. Deliver out-of-band via **Email** (initial notice + countdown reminders before the grace period starts/expires) and optional workspace admin Slack/webhook.
- **Why:** High-stakes, time-sensitive, and requires action from someone who may not be logged in. A toast disappears too quickly and gets missed, while a blocking modal punishes everyone mid-task. Scope the banner to billing admins (and show a quiet read-only/contact-admin note to regular members only if access is actually at risk).

#### 3. User drops 14 CSV files into an import queue (finishing over 20s) — *Do not interrupt per file*
- **UI surface & channel:** In-app **inline import queue** (or a collapsible bottom-right progress drawer if they navigate away) showing overall progress (`9 of 14 imported`) and pinning any failures with a Retry button. Once the full batch finishes, fire **one aggregated summary toast** (e.g., `"14 CSVs imported"` or `"12 imported, 2 failed — Review"`), leaving it persistent if there are errors.
- **Why:** Fourteen sequential toasts create visual noise, cover controls, and bury which specific files failed. A single live queue stays calm and scannable while surfacing errors reliably.

#### 4. Teammate mentions you in a review comment while logged out
- **UI surface & channel:** Out-of-band **Email** (debounced 2–5 minutes to bundle rapid replies, respecting user digest/mute settings) and connected **Slack/Teams/push** notifications, with a deep link straight to the comment. In-app, log it passively in the **notification inbox (bell icon)** with an unread badge—no modal and no stale toast burst when they next log in.
- **Why:** In-app UI cannot reach a logged-out user when a review mention needs attention. Once they return, the inbox gives them a durable queue to catch up at their own pace without interrupting whatever task brought them back.

#### 5. Status filter narrows invoices table from 240 rows to 18 — *Do not interrupt (no alert at all)*
- **UI surface & channel:** Purely **in-place state** (in-app, synced to the URL if possible): a removable filter chip (`Status: Overdue ×`), a clear-all reset, and an inline summary (`Showing 18 of 240 invoices`). Update screen readers via `aria-live="polite"`. No toast, banner, badge, or external message.
- **Why:** Direct manipulation with immediate visual confirmation. Alerting on routine filtering adds clutter and trains users to tune out real notifications.

#### 6. Scheduled database maintenance (Sunday 02:00–02:30 UTC, read-only mode)
- **UI surface & channel:**
  - *Ahead of time (3–7 days prior):* **Dismissible system banner** showing the window in the user's **local timezone alongside UTC**, clarifying what read-only means (viewing/reading works; edits/exports pause), plus a status-page link. Pair with **Email** to workspace admins (or opted-in subscribers) and a status page notice.
  - *During the window:* Swap to a **persistent, non-dismissible read-only banner** and disable write controls with clear inline explanations/tooltips.
- **Why:** Advance notice lets teams schedule around downtime, and dismissibility prevents banner blindness over several days. Switching to a persistent banner during the window explains disabled buttons right when users encounter them.

#### 7. User clicks "Permanently delete workspace and all billing history"
- **UI surface & channel:** **Blocking confirmation modal** (in-app) clearly listing what is permanently lost (data, reviews, billing history, member access) and offering a safer alternative if applicable (e.g., export data first). Require **type-to-confirm** (workspace name/slug), keep default focus off the destructive button, and style the primary button as destructive. After completion, show a confirmation screen and send a **confirmation Email** to the actor and workspace owners as an audit record.
- **Why:** Irreversible, workspace-wide blast radius that an Undo toast cannot recover from. Deliberate friction prevents accidental clicks and ensures owners confirm the exact workspace before wiping history.

#### 8. 3-minute background PDF export finishes while user is on another page
- **UI surface & channel:** **Actionable non-blocking toast** with a direct **Download** link, **paired with** a durable entry in the **notification inbox / Exports list** (in-app). If it fails, make the toast persistent with a Retry CTA. Optionally send an **Email** (with an authenticated link) if the user closes the tab, opts into export emails, or the job exceeds a longer threshold.
- **Why:** After 3 minutes, users have moved on to other work and shouldn't have to babysit the original page. A toast delivers instant pickup without hijacking focus via a modal, and the durable inbox/Exports record ensures the file isn't lost if they step away for a minute.

---

### Quick Principles to Standardize Across Loomline
- **Zero-interruption rule:** Never use a toast for events **#1**, **#5**, or individual items in **#3**. Confirm local actions at the source.
- **Durability rule:** Transient toasts must never be the *only* record for anything with a deadline (**#2**), an error (**#3**, **#8**), or a deliverable (**#8**).
- **Role & preference hygiene:** Target billing notices (**#2**) to admins who can act, respect notification preferences/batching for mentions (**#4**), and keep email out of high-frequency, short-lived tasks (**#1**, **#3**, **#5**).
- **Accessibility:** Pair silent inline updates (**#1**, **#5**) with `aria-live="polite"`, reserve `role="alert"` / `aria-live="assertive"` for urgent failures, and trap focus cleanly in blocking confirmation modals (**#7**).
