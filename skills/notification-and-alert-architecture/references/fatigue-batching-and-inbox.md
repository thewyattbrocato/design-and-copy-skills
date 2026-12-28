# Alert fatigue, batching and notification inboxes

Load when designing deduplication, burst coalescing, cooldowns, active-context suppression, escalation rules, digests or an in-app notification inbox. Numeric durations below are starting values to test with real traffic, not fixed laws.

## Four mechanisms that prevent alert fatigue

When an app emits raw backend events one-for-one, users stop reading and mute the entire channel. Put four structural controls between events and surfaces:

1. **Deduplication (same ongoing fault):** Key recurring system alerts by fault type and affected resource (for example `sync-delay:east-warehouse`). While that fault remains active, update the existing banner or inbox item with an occurrence count and latest timestamp (`"Webhook delivery failing · 6 attempts, last 2m ago"`) instead of firing a fresh toast or email on every retry.
2. **Coalescing / burst grouping (same object or batch):** Hold low-to-medium collaborative events in a short grouping window (starting value: 2 to 5 minutes for comments/replies) before sending off-app notifications, and collapse multiple updates on the same object inside the inbox into one row (`"4 new replies on Inspection #318"`). For multi-item jobs (bulk imports, batch exports), emit one progress state and one completion summary rather than one alert per file.
3. **Active-context suppression (presence awareness):** If the person already has the exact thread, document or ticket open and focused in an active tab, suppress push notifications, emails and floating toasts for incoming updates that are already rendering live in front of them. Keep a subtle in-view cue (such as a "New replies below" pill if scrolled up) instead.
4. **Cooldown and deliberate escalation:** After notifying someone of an ongoing warning, enforce a cooldown before repeating it. Re-notify only when severity increases, a new failure mode starts, or a critical unacknowledged issue crosses a deliberate escalation threshold (starting value: roughly a quarter to half an hour for urgent operational alerts, or a scheduled reminder before a deadline).

## Separating real-time alerts from digests

- **Real-time delivery** is earned only by events where waiting until later changes the outcome (mentions requiring a fast decision, failed payments, critical service faults, ready exports requested by the user).
- **Digest delivery** (hourly, daily or weekly, chosen in preferences) absorbs ambient activity on watched items, completed routine runs and non-urgent summaries.
- **Volume ceiling:** If a single category triggers a spike (starting value: more than 3–5 off-app pings in 10 minutes), automatically fold subsequent non-critical items into a single summary notification ("12 more updates in Ovenlog — view inbox") instead of flooding the lock screen.

## Designing the in-app notification inbox

Add a notification inbox (bell drawer or dedicated feed) only when the product has recurring asynchronous events worth reviewing later.

### Structure and controls

- **Two clear views or sections:** Provide `Unread` and `All` filters (and when the app handles operational warnings alongside team chatter, pin or separate `Needs attention` above general `Activity` so urgent items are not buried by comments).
- **Grouped, scannable rows:** Each row shows who/what triggered it, the object name, a concise summary or collapsed count (`"3 teammates commented on Q2 budget"`), a relative timestamp (with exact timestamp on hover/focus), an unread indicator that does not rely on color alone (dot plus font weight or label), and a direct deep-link to the exact item or anchor.
- **"Mark all read" never hides unresolved problems:** Marking activity read clears the unread styling and unread badge count, **not** active system warnings, billing holds or pending approval requests that still require action. State or show that separation plainly (for example keeping active system alerts in a separate pinned section or global banner).
- **Item-level controls without clutter:** Allow marking an individual row read/unread and muting a noisy thread directly from the row menu so users can stop fatigue at the source without hunting through global settings.
- **Calm badges:** Show a small dot for passive updates or a capped numeric count (for example `99+`) for unread items that genuinely warrant checking. Clear the badge when items are actually opened or marked read — never leave ghost counts for deleted or already-visited items.
- **Honest empty states:** When `Unread` is empty, say so calmly ("You're caught up") and offer a one-click switch to `All` or notification settings; do not fill the empty drawer with promotional tips.
