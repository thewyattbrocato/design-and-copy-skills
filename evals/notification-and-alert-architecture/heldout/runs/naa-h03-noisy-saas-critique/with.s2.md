### Ranked critique (highest user harm first)

#### 1. Permanent deletion after a 3.5 s Undo toast *(your #3 — irreversible data loss)*
- **What breaks:** 3.5 seconds is too short to read, react, or navigate by keyboard/magnifier (fails WCAG 2.2.1 timing). With no Trash or History, missing the click destroys work permanently. Putting `[Undo]` only inside a disappearing toast also forces keyboard users to Tab past page content before time runs out.
- **Fix:**
  - Add a **durable recovery path** (soft-delete to Trash/Archive or restore from History) so missing any toast never causes permanent loss. Retain-for duration is a product policy placeholder to decide.
  - Gate truly **permanent** deletion (e.g., emptying Trash or "Delete forever") behind a blocking alert dialog (`role="alertdialog"`, `aria-modal="true"`) that states the irreversible scope, moves/traps focus, and restores focus on close.
  - For soft-delete, use a **single-slot actionable toast** that either stays **persistent** until acted on, dismissed (`Esc`/close), navigated away, or replaced — or, if auto-dismiss is required, starts at **8–10 s** *(starting value to test)* and **pauses on pointer hover, keyboard focus, and hidden tabs**.
  - Add a keyboard path without stealing focus: `Cmd/Ctrl+Z` (when no text input owns undo), an inline placeholder `"Task moved to Trash · Undo"` where the row was (or a region shortcut), and `Esc` to dismiss. Collapse rapid deletes into one bar (`"3 tasks moved to Trash · Undo"`).

#### 2. Autosave failure in a vanishing 3 s red toast *(your #1 — unnoticed data loss)*
- **What breaks:** Users typing, looking elsewhere, or switching tabs miss the toast and assume their edits saved. Repeated retries fire noisy alerts with no durable state, and color alone (red) hides severity from color-blind users.
- **Fix:**
  - **Never auto-dismiss errors or failed saves.** Replace the toast with a **persistent inline/section message** inside the affected editor or task card, preserving unsaved input, paired with a non-color cue (warning/error icon + explicit text) and a **Retry** action until saved.
  - If autosave fails workspace-wide (offline/outage), route it to the single global top banner instead.
  - **Deduplicate** repeated retries by fault type + resource (update one active message with attempt count and last-tried timestamp instead of spawning a new alert per retry).
  - Keep routine autosave **successes silent** (a quiet inline `"Saved"` label or timestamp, never a toast).

#### 3. Dynamically mounted `<div aria-live="assertive">` + `.focus()` *(your #4 — accessibility barrier & dropped announcements)*
- **What breaks:** Screen readers register live regions on mount and reliably announce *subsequent* text mutations — appending a new `<div>` per event frequently drops announcements across browser/screen-reader combinations. Calling `.focus()` hijacks keyboard focus mid-task, and `assertive` interrupts ongoing speech even for routine confirmations. Putting buttons inside the announcement container also risks double-announcement.
- **Fix:**
  - **Pre-mount two empty live-region containers** in the app shell on initial load (never conditionally unmounted), both with `aria-atomic="true"` so full sentences are read:
    - `role="status"` (implicit `aria-live="polite"`) for confirmations, counts, and soft-delete Undo status.
    - `role="alert"` (implicit `aria-live="assertive"`) strictly for urgent errors (failed saves, lost sync).
  - On each event, update the matching container's text content (clearing/resetting cleanly so repeated identical strings still announce).
  - **Remove `.focus()` from all toasts and banners.** Only blocking `role="alertdialog"` modals move and trap focus.
  - Keep interactive toast controls separate from the announcement-only live region, and render **one visual toast slot** at a time (no stacking over navigation or footers).

#### 4. One email + one push per comment *(your #5 — alert fatigue & broken channel trust)*
- **What breaks:** 15 emails and 15 pushes in 4 minutes train users to mute CinderTrack emails and revoke mobile OS notification permissions — breaking delivery when an urgent alert actually arrives. Watchers are also pinged for a thread already open in front of them.
- **Fix:**
  - **Suppress active context:** If the watcher has that task/thread open and focused, suppress email, push, and floating toasts; show only a subtle in-view cue (e.g., `"New comments below"` if scrolled up).
  - **Coalesce bursts on the same task:** Hold comment notifications in a short grouping window (**2–5 minutes**, *starting value to test*) and send one summary (`"5 new comments on [Task]"`).
  - **Add a volume ceiling & cooldown:** If a category spikes beyond **3–5 off-app pings in 10 minutes** *(starting value to test)*, fold subsequent non-critical items into one summary pointing to the inbox.
  - **Separate urgency & default quietly:** Keep direct `@mentions`/assignments immediate (respecting quiet hours with an explicit, editable timezone). For watched threads, default to grouped **in-app inbox** (with `Unread`/`All` views, `Needs attention` separated so `"Mark all read"` never hides active system warnings, and one-click per-thread mute), **push off**, and **email on daily digest or off**. Keep routine mobile alerts on Passive/Silent or Active/Default OS tiers — never high/time-sensitive. Keep mandatory security/billing alerts in a separate plain note instead of fake disabled toggles.

#### 5. Four stacked full-width global banners *(your #2 — banner blindness & buried outage)*
- **What breaks:** Four stacked bars consume the workspace and train users to skip the top chrome entirely. Placing promos and trial countdowns alongside a degraded-sync warning teaches users the alert slot is marketing, hiding the real failure.
- **Fix:**
  - Enforce **one global top banner slot**, prioritized as: **(1)** data safety/outage, **(2)** account/billing interruption, **(3)** degraded capability/maintenance. Here, **degraded sync** takes the sole slot (with an icon + text label, no focus theft); fold any secondary active system notice into a single compact link (`"1 other workspace notice"`).
  - **Remove non-system items from the global banner slot:**
    - *New-feature promo:* move to an opt-in "What's new" surface or dismissible in-context card.
    - *14-day trial countdown:* move to a calm account/billing indicator in navigation or settings; escalate to the banner only for an actual billing hold or imminent cutoff.
    - *Browser update hint:* downgrade to a dismissible low-priority notice, shown in context only if the browser breaks a specific feature.

---

### What to fix first (ship order)
1. **Data safety & accessibility blockers (week 1):** Soft-delete + durable Trash/History (#3), persistent inline autosave error with Retry (#1), and pre-mounted polite/assertive live regions with `.focus()` removed (#4). These stop active data loss and broken assistive-tech behavior immediately.
2. **Noise reduction & alert credibility (next):** Evict promos/countdown/browser hint to keep one prioritized system banner (#2), then add active-context suppression, burst coalescing, and quiet-by-default watched-thread preferences (#5) so users re-trust CinderTrack's pings.

*Note:* If you want an interactive reference spec, share CinderTrack's event list (e.g., assignments, mentions, exports, billing) and I can map each to exact surfaces, channels, and OS tiers. If CinderTrack lacks an in-app notification inbox yet, treat that as a prerequisite for moving watched-thread chatter off email and push.
