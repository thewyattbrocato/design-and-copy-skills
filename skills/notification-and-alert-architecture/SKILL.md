---
name: notification-and-alert-architecture
description: >-
  Use when designing, choosing, fixing or reviewing how a product interrupts, alerts or notifies people across
  surfaces and channels, in any words or language - "toast vs banner vs modal", "users have alert fatigue",
  "too many push notifications", "design a notification center or bell inbox", "notification settings and quiet
  hours", "toasts keep stacking or disappearing before people can hit undo", "aria-live and role alert for
  toasts", "which events should email, push or stay silent". Covers severity-to-surface routing, persistence and
  auto-dismiss rules, toast stacking, batching and deduplication, cooldown and active-context suppression,
  in-app notification inboxes, channel and preference matrices, and live-region focus safety. Not for rewriting
  the words inside a single notice (ux-microcopy), dark-pattern opt-in nudges (fair-persuasion), autonomous
  background-agent reports (agent-interface-design), form validation controls (form-design) or animation curves
  (ui-motion).
---

# Notification and alert architecture

Every notification spends attention and trust. Most products spend both recklessly: flashing vanishing toasts for real errors, stacking competing banners at the top of the screen, firing a ping for every event in a burst, or yanking keyboard focus away whenever a status message appears. Route each event to the quietest surface and channel that fits its urgency, scope and persistence, and leave simple screens free of notification machinery.

## Do not produce

- An auto-dismissing toast for an error, failed save, or actionable Undo/Retry bar with no pause-on-hover/focus and no durable recovery path.
- Stacked global banners at the top of a workspace, or marketing promos placed in the system-alert banner slot.
- One toast, push or email per event during a burst (repeated errors, rapid replies, multi-file jobs), or pings for the item already open in front of the person.
- Calling `.focus()` on a toast or banner, putting `role="alert"` (`assertive`) on routine confirmations, or dynamically mounting a live-region container only when the event fires.
- A bell-icon inbox, toast queue or preference matrix bolted onto a simple single-use form or static page where inline text is enough.
- A disabled fake toggle for mandatory security or billing alerts, or one blunt on/off switch for a multi-channel workspace.
- Invented open rates, alert-fatigue statistics, SLA percentages or response times. Label timing defaults as starting values and mark unknowns as placeholders.

## When to use

- Mapping product events to surfaces (inline state, section message, toast/snackbar, global banner, blocking dialog, in-app inbox) and channels (in-app, push, email, digest).
- Fixing alert fatigue, duplicate alerts, stacked banners, vanishing errors, inaccessible toasts or noisy notification settings.
- Designing an in-app notification inbox, batching and cooldown rules, or a channel preference screen with quiet hours.

## When not to use

- Wording of a single error, toast, dialog or outage message: `ux-microcopy`. This skill decides which surface, timing and channel carry the event; `ux-microcopy` writes the strings.
- Consent prompts, dark-pattern opt-ins or manipulative urgency: `fair-persuasion`.
- Reports, digests and escalation from an autonomous agent acting while the user is away: `agent-interface-design`.
- General delete/autosave/bulk-select interaction defaults: `interface-behavior`. Form field validation and settings control mechanics: `form-design`. Motion timing and easing: `ui-motion`. Whole-screen edge-case sweeps: `ui-polish-pass`. All if installed.
- A small single-component fix needs only the matching decision and checks. An explicit platform guideline, design system or regulatory rule wins over defaults here.

## When facts are missing

Infer product type, stakes and available channels from the brief and state the assumption in one line only when it clarifies a trade-off. Mark numeric durations, cooldowns and grouping windows explicitly as starting values to test. Never invent delivery rates, retention numbers or policies.

## Decisions, in order

A narrow task starts at the decision it touches.

1. **Earn the interruption first.** Default: keep routine success and normal background activity silent (an inline state change near the object, a quiet timestamp, or a passive log entry). Change to an active notification only when the person must act soon, cannot see the outcome where they are looking, or needs an immediate reversal such as Undo. If a small public form or single-purpose utility already works with inline confirmation and inline error text, stop here and do not add a toast manager, inbox or preference drawer.
2. **Route by urgency, scope and persistence.** Pick the lightest surface that holds up:
   - *Inline state or section message* (local, persistent): field or container condition, failed save, local warning — stays visible inside the affected area until resolved or dismissed.
   - *Toast / snackbar* (transient, single slot): brief confirmation of a direct action or completed background task. Never stack unboundedly; replace or collapse rapid events into one bar. If it carries an action (`Undo`, `Retry`), either keep it persistent until acted on or superseded, or pause any timer on hover and keyboard focus and pair it with a durable recovery route (Trash, Archive, History). Never hide an error or data-loss warning inside a vanishing toast.
   - *Global top banner* (system-wide, persistent): outage, degraded sync, billing grace period, scheduled maintenance. Show one banner at a time by priority; never let promos share this slot.
   - *Blocking alert dialog* (modal, focus-trapped): reserve strictly for irreversible high-stakes actions or immediate security decisions that require a choice before work continues.
   - *In-app notification inbox* (asynchronous, user-pulled): recurring team activity, mentions and finished long jobs.
   Full matrix, banner priority and channel mapping: [surface-and-channel-routing.md](references/surface-and-channel-routing.md).
3. **Prevent alert fatigue structurally.** Default: deduplicate repeated identical faults by updating one active alert with a repeat count and latest timestamp; coalesce burst activity on the same item over a short grouping window (starting value: a few minutes) into one summary; suppress off-app pings and floating toasts for the item currently open and focused; separate immediate urgent alerts from scheduled digests. Escalate an unacknowledged critical issue on a deliberate cooldown instead of repeating every poll. See [fatigue-batching-and-inbox.md](references/fatigue-batching-and-inbox.md).
4. **Make the inbox a triage surface, not a dump.** Default: provide Unread and All views (or separate Needs attention from Activity), collapse repeated updates on the same object into one row with context and a direct jump target, and keep "Mark all read" strictly separate from resolving or dismissing active system alerts. Keep unread badges calm (a dot or capped count) and clear them when the item is viewed. See [fatigue-batching-and-inbox.md](references/fatigue-batching-and-inbox.md).
5. **Protect live regions, timing and keyboard focus.** Default: keep empty live-region containers pre-mounted in the DOM on initial page load and update their text content when events occur (conditional mounting drops announcements in assistive tech). Use `role="status"` (`aria-live="polite"`) for routine confirmations and filter/count updates; reserve `role="alert"` (`aria-live="assertive"`) strictly for urgent errors or blocking problems. Never call `.focus()` on a toast or banner — only blocking alert dialogs move and trap focus. Give actionable toasts a fast keyboard path (such as `Cmd/Ctrl+Z`, a landmark/region shortcut or an inline sibling control) plus `Esc` dismissal, and pair severity colors with text or icons. See [live-regions-and-timing.md](references/live-regions-and-timing.md).
6. **Build honest, low-noise preferences.** Default: organize notification settings by human activity category crossed with delivery channel (in-app, push, email/digest), pre-select quiet defaults (direct mentions and urgent account events immediate; broad chatter in-app or digested; product news off), provide quiet hours with explicit timezone, and present mandatory security and billing alerts in a separate plain note instead of a greyed-out toggle. Match mobile OS interruption levels (passive, active, time-sensitive, critical) strictly to real urgency so users keep permissions on. See [preferences-and-channels.md](references/preferences-and-channels.md).
7. **Leave working designs alone.** When an existing spec or screen already routes urgency cleanly, protects errors and Undo, prevents stacking and fatigue, and separates mandatory alerts, say so directly up front, name what works, and limit changes to at most two or three specific refinements.

## Output

Lead with the deliverable (the working HTML screen, ranked critique, event-routing plan or focused spec) with no preamble. Rank critiques by user harm (data loss and accessibility barriers first, fatigue and clutter second) with a concrete fix for each point. For build tasks, render realistic, internally consistent sample data with non-color severity cues, clear separation between surfaces, no overlapping chrome and no decorative KPI fluff. Strictly obey any requested word cap or paste-ready instruction (count words and drop headings or intro when asked for a pasteable message). Add at most two one-line follow-up notes only when they change what the reader does next.

## Quick checks

- Routine success stays quiet; errors and failed saves persist where the user can fix them without losing input.
- At most one global system banner appears at a time, and no promotional message shares that slot.
- Actionable toasts never auto-vanish without hover/focus pause and a durable recovery path, and rapid triggers replace or coalesce instead of stacking.
- Repeated faults deduplicate, same-object bursts coalesce, and the currently open view suppresses redundant off-app pings.
- Live-region containers are pre-mounted, `status` vs `alert` matches urgency, and toasts/banners never steal focus.
- Preferences use quiet defaults, show timezone on quiet hours, and separate mandatory notices cleanly; simple screens skip notification machinery altogether.

## References

- [surface-and-channel-routing.md](references/surface-and-channel-routing.md): load when mapping events to inline states, section messages, toasts, global banners, dialogs, inboxes or off-app channels, or setting banner priority rules.
- [fatigue-batching-and-inbox.md](references/fatigue-batching-and-inbox.md): load when designing deduplication, burst coalescing, cooldowns, active-context suppression, escalation rules or an in-app notification inbox.
- [live-regions-and-timing.md](references/live-regions-and-timing.md): load when specifying pre-mounted ARIA live regions, polite versus assertive roles, focus safety, hover/focus timer pause, keyboard Undo access or single-slot toast replacement.
- [preferences-and-channels.md](references/preferences-and-channels.md): load when designing a notification preferences matrix, default channel states, quiet-hours controls, mandatory notice disclosures or mobile OS interruption levels.
