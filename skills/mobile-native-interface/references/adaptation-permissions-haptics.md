# Adaptation, permissions and haptics

Native quality shows up in the conditions designers rarely preview: extra-large system text, curved screen edges, first-time OS permission prompts, and tactile feedback.

## System text scaling and Android font scaling

Many phone users raise system text size well beyond the default (including iOS accessibility text sizes AX1–AX5 and Android 130%–200% font scaling).

- **Never put fixed heights on text containers.** Replace fixed `height` on list rows, cards, buttons, pills, and headers with `min-height` (at least the 44pt/48dp floor) plus vertical padding so text can wrap cleanly onto two or more lines.
- **Use semantic platform text styles.** Bind to system styles (SwiftUI `.headline`, `.body`, `.subheadline`; Compose `MaterialTheme.typography`) instead of hard-coded point sizes that ignore user preferences.
- **Switch horizontal layouts to vertical stacks at accessibility sizes.** Keep default sizes compact, and reflow when `dynamicTypeSize.isAccessibilitySize` (iOS) or large `fontScale` (Android) is active:
  - 2–3 column stat grids -> 1 column (or label stacked above value) inside a scrollable view.
  - Side-by-side action buttons (`Cancel` / `Confirm`, or two peer pills) -> full-width vertical stack with primary action clearly distinguished.
  - Icon + label + trailing value rows -> label and value stacked vertically so neither truncates to three letters (`Tot…`).
- **Protect navigation bar titles.** Avoid cramming a long centered title between two text buttons inside a fixed 44pt bar; let titles wrap in a large-title region below the bar or keep top-bar actions concise with full hit areas and accessible labels.
- **Scale icons and spacing proportionally.** Let inline icons beside text scale moderately (or cap cleanly) so they stay aligned without crowding out readable words, and ensure every screen can scroll vertically when enlarged content exceeds viewport height.

## Safe areas and edge-to-edge geometry

- **Let backgrounds bleed edge to edge; keep interactive content inside safe areas.** Extend surface colors and list scrolling behind the status bar, camera cutout/Dynamic Island, and bottom home/gesture indicator, while padding interactive bars, buttons, and sheet footers by the platform safe-area insets (`.safeAreaInset` in SwiftUI, `WindowInsets.safeDrawing` / `navigationBarsPadding()` in Compose).
- **Account for the on-screen keyboard.** Ensure bottom confirmation buttons stay reachable or scroll smoothly above the software keyboard rather than hiding behind it.

## Contextual, just-in-time permission priming

System permission alerts (Camera, Location, Notifications, Photos, Contacts) give the user one chance before the OS stops showing the prompt automatically.

- **Never chain OS prompts on first launch.** Asking for three permissions before the person sees the app teaches them to tap "Don't Allow" on everything.
- **Trigger at the moment of clear user intent:**
  - *Camera:* only when the user taps a scan or photo button.
  - *Location:* only when the user taps "Use my location" or asks for nearby results.
  - *Notifications:* only after the user completes an action that creates a real reason to be notified (such as placing an order, setting a reminder, or opting into live status updates).
- **Use a brief pre-prompt only when context isn't already obvious.** State in one plain sentence what the permission unlocks for *this* action, with an honest "Not now" choice alongside "Continue" (never trap or guilt the user).
- **Always design the denied state as a first-class path.** When the user taps "Don't Allow", keep the app usable via a concrete manual fallback (manual search/entry for Camera, ZIP/city picker for Location, in-app status view for Notifications) and offer a single non-nagging link to OS Settings only when they retry the permission-dependent action later.

## Haptic feedback hierarchy

Haptics work only when they stay rare, crisp, and semantically consistent. Overuse makes a phone feel noisy and cheap.

| Moment | Recommended haptic | iOS (`UIKit` / SwiftUI) | Android (`HapticFeedbackConstants`) |
|---|---|---|---|
| **Discrete value change** (stepper, picker wheel, segmented toggle, pull-to-refresh threshold) | Light selection tick | `UISelectionFeedbackGenerator` / `.selection` | `CLOCK_TICK` or `SEGMENT_FREQUENT_TICK` |
| **Task completed** (order placed, scan recognized, payment confirmed) | Semantic success pulse | `UINotificationFeedbackGenerator(.success)` / `.success` | `CONFIRM` |
| **Blocked / invalid action** (unrecognized scan, validation block, limit hit) | Distinct error/reject pulse | `UINotificationFeedbackGenerator(.error)` / `.error` | `REJECT` |
| **Physical snap** (sheet locking to a detent, drag-reorder drop) | Light/medium impact | `UIImpactFeedbackGenerator(.light)` | `GESTURE_END` / `CONTEXT_CLICK` |
| **Routine scrolling, list browsing, ordinary link/button taps, decorative entrances** | **None** | Silence | Silence |

Respect system haptic and accessibility settings; never use haptics as the sole signal for an error or state change without a visible cue.
