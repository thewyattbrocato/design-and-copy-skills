# Live regions, timing and focus safety

Load when specifying how toasts, banners, inline errors and dialogs announce to assistive technology, handle auto-dismiss timers, protect keyboard focus, or behave under rapid actions.

## Pre-mounted ARIA live regions

Screen readers register live regions when those elements first appear in the DOM and announce *subsequent* text mutations inside them. Dynamically mounting a brand-new `<div role="alert">Saved</div>` when an event fires is unreliable across browser and screen-reader combinations — announcements are frequently dropped.

Default pattern:
1. Render **empty** live-region containers once on initial page load (inside the app shell, never conditionally unmounted).
2. Keep **two** separate containers so urgency stays clean:
   - Polite container: `role="status"` (implicit `aria-live="polite"` and `aria-atomic="true"`).
   - Assertive container: `role="alert"` (implicit `aria-live="assertive"` and `aria-atomic="true"`).
3. When an event fires, inject the concise announcement text into the matching container (and clear or replace it cleanly on the next event so repeated identical strings still trigger an announcement if needed).
4. Keep `aria-atomic="true"` so screen readers announce the full coherent sentence rather than a partial text diff.

### Choosing `status` (`polite`) versus `alert` (`assertive`)

- **`role="status"` (`aria-live="polite"`):** Waits until the screen reader finishes its current utterance. Use for routine confirmations, filter/search result counts ("Showing 14 items"), background sync completion and reversible action confirmations ("Order archived").
- **`role="alert"` (`aria-live="assertive"`):** Interrupts whatever the screen reader is saying immediately. Reserve strictly for urgent failures, connection loss, failed saves or time-critical warnings. Overusing `alert` turns navigation into constant interruption.

## Focus safety rules

- **Never call `.focus()` on a toast, snackbar or non-blocking banner.** Moving keyboard focus unexpectedly disorients sighted keyboard users, screen-reader users and zoom users who are mid-task elsewhere on the page.
- **Move and trap focus only for blocking alert dialogs** (`role="alertdialog"`, `aria-modal="true"`), where the user genuinely must make a choice before continuing, and restore focus to the triggering control when the dialog closes.
- **Do not put interactive buttons inside an element whose only purpose is screen-reader announcement without a reachable keyboard path.** Keep visual toasts and hidden/dedicated live-region announcements coordinated so screen readers do not double-announce the toast and its close button.

## Timing and actionable toasts (WCAG 2.2.1)

Auto-dismissing messages create a hard barrier for people who read slowly, use magnification or navigate by keyboard.

- **Errors and failed actions:** Never auto-dismiss. Render persistently inline near the failed action or in a persistent banner until fixed or explicitly dismissed.
- **Actionable toasts (`Undo`, `Retry`, `View`):**
  - Default option A (safest): **do not auto-dismiss** while the action matters; keep the single toast visible until the user clicks the action, dismisses it (`Esc` or close button), navigates away, or triggers a newer replacement action.
  - Default option B (when auto-dismiss is required by product convention): use a generous starting duration (starting value: 8 to 10 seconds, never 3 seconds), **pause the countdown whenever the pointer hovers over the toast OR keyboard focus enters it** (and while the tab is hidden), and always back the action with a **durable recovery path** (such as an Archive/Trash view or Version History) so missing the window never causes permanent data loss.
- **Passive non-actionable confirmations:** If a toast is used at all (and inline feedback isn't better), use a starting duration of ~5 seconds, pause on hover/focus, and provide a close control.

## Keyboard reachability for Undo

A toast rendered at the end of the DOM forces keyboard users to Tab past dozens of items to reach `[Undo]` before it disappears. Solve reachability without stealing focus:
- Support the platform undo shortcut (`Cmd/Ctrl+Z`) whenever no text input is actively capturing undo, and mention or hint it subtly when relevant.
- Provide a dedicated focus shortcut to the notification region (for example a documented landmark/region key) OR keep a direct inline Undo control right where the item was removed (for example an inline row placeholder `"Item archived · Undo"`).
- Support `Esc` to dismiss the active toast cleanly.

## Single-slot replacement and visual safety

- **Never stack toasts vertically** into a column that covers navigation, sidebars, chat composers or primary footer buttons.
- Use **one toast slot** at a time. When rapid actions occur (for example archiving three items in two seconds), either collapse them into a batched bar (`"3 items archived · Undo"`) or replace the prior confirmation while keeping every archived item recoverable in the Archive view.
- **Never rely on color alone** for severity: pair color with an explicit icon and clear wording (`Warning`, `Error`, or plain action-focused text) and maintain readable text and border contrast.
