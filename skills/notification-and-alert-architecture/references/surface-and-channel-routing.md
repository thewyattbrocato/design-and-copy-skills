# Surface and channel routing

Load when mapping product events to UI surfaces and off-app channels, deciding whether an event earns an interruption, or setting priority rules when multiple alerts collide. Examples below are invented; adapt the structure to the product.

## Surface decision matrix

Choose the quietest surface whose scope, persistence and focus behavior fit the event.

| Surface | Scope | Urgency | Persistence | Focus behavior | Use for |
|---|---|---|---|---|---|
| **Passive inline state** | One control or row | Low | Until state changes | None (optional polite status) | Routine save ("Saved"), copied link, active filter count, finished quiet sync |
| **Inline / section message** | One form, card or page section | Medium to high | Until resolved or dismissed | None (polite or assertive by severity) | Failed local save, section validation summary, local permission or config warning |
| **Toast / snackbar (passive)** | Direct recent action | Low | Auto-dismiss (starting value: ~5 s), dismissible | Never steals focus (`role="status"`) | Brief confirmation when the object left the current view |
| **Toast / snackbar (actionable)** | Direct reversible action or finished background job | Low to medium | Persist until acted on/superseded, OR pause on hover and focus + durable recovery route | Never steals focus; keyboard shortcut or reachable control | Archive/move with Undo, finished long export with View/Download |
| **Global top banner** | Whole workspace or account | Medium to high | Until condition resolves or explicitly dismissed | Never steals focus; landmark/region above main content | Outage, degraded sync, billing grace period, scheduled maintenance window |
| **Blocking alert dialog** | Current task blocked | Critical | Until explicit choice | Moves and traps focus (`role="alertdialog"`), returns focus on close | Permanent deletion, irreversible money/access move, immediate security lockout |
| **In-app notification inbox** | Asynchronous cross-item history | Low to medium | Until read/archived (distinct from resolved alerts) | User-opened drawer or page | Mentions, review requests, grouped replies, background job history |

## When to stay silent or skip the architecture

- **Routine direct-action feedback stays where the eyes already are.** Clicking a copy button updates the button label or nearby status to "Copied"; applying a filter updates the result count beside the table. Neither belongs in a toast queue, banner or inbox.
- **Routine automated success stays out of push and modals.** Scheduled overnight jobs (such as a recurring export or backup) should record their timestamp in status or a passive log and alert immediately only when a run fails.
- **Small single-purpose screens stay lightweight.** A public inquiry form, simple calculator or single-user utility with no recurring asynchronous events needs inline confirmation and persistent inline errors — never a bell-icon inbox, toast manager or preference drawer.

## Global banner priority and single-slot rule

Allow **one** global banner above the workspace at a time. Stacking two or three colored bars pushes the working area off the screen and trains people to ignore all of them.

Default priority order when multiple global conditions are active:
1. **Data safety or outage** (edits cannot save, service unavailable).
2. **Account or billing interruption** (failed renewal, impending suspension).
3. **Degraded capability or upcoming maintenance** (delayed external feed, read-only window).

Lower-priority active banners wait behind the top banner (or roll into a single compact link such as "1 other workspace notice" that opens details). **Promotions, feature announcements and trial upsells never occupy the system banner slot**; keep them in dismissible in-context cards or news surfaces so system alerts retain credibility.

## Routing across off-app channels

Decide channel by **whether the person is in the app right now** and **how soon delay causes harm**:

- **In-app only:** Direct-action confirmations, localized warnings, active-session updates, routine activity on watched items.
- **Mobile or desktop push:** Time-sensitive events when the person is away and acting within minutes or hours matters (direct `@mention` needing review, critical failure, security sign-in challenge, impending deadline). Never push routine confirmations or marketing promos without explicit opt-in.
- **Immediate email:** Durable records and high-stakes account events that the user may need to forward, search later or act on outside the app (failed billing charge, security change, completed large export link, offline mention when push is unavailable).
- **Scheduled digest email:** Batched low-to-medium activity (followed-thread comments, weekly summaries, non-urgent status changes).

## Worked routing example (invented: Ovenlog bakery ops)

- *Baker marks an order packed:* row badge updates inline; single Undo snackbar only if the row leaves the current filter.
- *20 wholesale labels finish generating:* one progress indicator during the run, collapsing into a single completion summary ("20 labels ready — Download") rather than 20 toasts.
- *Payment terminal connection drops:* one persistent global banner until reconnected; deduplicated on reconnect retries.
- *Owner clicks "Delete shop and all tax records":* blocking alert dialog naming the consequence and irreversible scope.
