Here is the critique of the Cedarleaf Garden v1 spec, ranked worst-first, with concrete SwiftUI/iOS changes for each item.

### 1. Cold-launch triple permission wall (Notifications, Camera, Location)
- **Why it hurts:** iOS OS permission alerts are effectively one-shot—once a user reflexively taps **Don’t Allow** (the default reaction when ambushed before seeing any value), iOS won’t re-prompt and recovery requires sending them into the Settings app. Asking for three permissions before signup or seeing the app also creates immediate drop-off and friction with App Store Review expectations.
- **What to change:** Remove all permission requests from first launch and trigger each one at the moment of clear user intent, with a brief 1-sentence pre-prompt (offering an honest **Not now** alongside **Continue**) only when context isn't already obvious, plus a working denied fallback:
  - **Notifications:** Ask only after the user adds their first plant or enables a watering schedule. *Fallback:* keep due/overdue care clearly visible in the **Watering** tab; offer a single Settings link only if they later tap to turn on reminders.
  - **Camera:** Ask only when the user opens **Identify** to scan a plant or taps to take a **Journal** photo. *Fallback:* support `PhotosPicker` (no full-library prompt required) and manual plant name search.
  - **Location:** Ask only if the user opts into a local climate, sunlight, or weather-adjusted watering feature. *Fallback:* manual city/ZIP or hardiness-zone picker.

### 2. Custom left-edge swipe overriding iOS back navigation
- **Why it hurts:** Intercepting the left screen edge on every screen—especially plant detail pages—breaks iOS’s system interactive swipe-back gesture. Users on iPhone rely on edge-swipe back by muscle memory; opening a drawer instead feels broken on every drill-down.
- **What to change:** Delete the custom left-edge swipe recognizer entirely. Use standard `NavigationStack` push navigation for plant detail pages and nested screens so iOS’s native interactive edge-swipe back and top-left back chevron work untouched.

### 3. Top-left hamburger drawer hiding 4 primary peer areas
- **Why it hurts:** You have exactly 4 top-level peer destinations (**My Plants**, **Watering**, **Identify**, **Journal**)—the exact sweet spot for a native iOS tab bar. Hiding them behind a top-left hamburger icon puts navigation in the hardest corner to reach one-handed and obscures the app's core sections.
- **What to change:** Replace the drawer with a native bottom `TabView` showing all 4 tabs with SF Symbol icons and concise labels (`My Plants`, `Watering`, `Identify`, `Journal`). Give each tab its own `NavigationStack` so switching tabs preserves stack state and tapping the active tab pops to root or scrolls to top.

### 4. Primary "Log Watering" button in the top-right nav bar at 32×32pt beside Settings
- **Why it hurts:** Three issues stack here:
  1. **Out of thumb reach:** The most frequent action on a plant page is stranded in the upper-right corner instead of the lower thumb zone.
  2. **Below iOS touch floor:** `32×32pt` falls short of the `44×44pt` minimum hit target on iOS.
  3. **Mis-tap hazard:** Placing the primary daily CTA right next to the Settings gear invites accidental taps between routine care and configuration.
- **What to change:**
  - Anchor **Log Watering** in the lower thumb zone using `.safeAreaInset(edge: .bottom)` (a prominent full-width or pill primary button with safe-area clearance above the home indicator and a `>=44pt` height). Pair completion with a single semantic haptic (`.sensoryFeedback(.success, trigger: ...)`), keeping routine taps and scrolling silent.
  - Leave **Settings** (or an edit/overflow menu) in the top-right toolbar—safely out of accidental thumb range—and ensure every toolbar control has at least a `44×44pt` hit area (`frame(minWidth: 44, minHeight: 44)` or standard `ToolbarItem` button sizing; the glyph itself can be smaller) with ~`8pt` separation between neighboring targets.

### 5. Fixed 68pt plant cards with single-line truncated titles and 11pt care badges
- **Why it hurts:** Fixed heights clip or overlap text under Dynamic Type (especially accessibility sizes AX1–AX5), hard-coded `11pt` badges fail legibility and ignore user text-size preferences, and single-line truncation cuts off longer plant names (e.g., *Monstera deliciosa* or *Ficus lyrata*) into unreadable fragments.
- **What to change:**
  - Replace the fixed `68pt` height with `.frame(minHeight: 68)` plus vertical padding so cards expand smoothly as text grows.
  - Use semantic SwiftUI text styles (`.headline` for plant names, `.caption` or `.subheadline` for care badges) instead of hard-coded point sizes.
  - Allow plant titles to wrap (`lineLimit(2)` at standard sizes, or unconstrained `lineLimit(nil)` at accessibility sizes) instead of single-line truncation.
  - Read `@Environment(\.dynamicTypeSize)` and reflow horizontal card rows (photo + title + care badges) into vertical stacks when `dynamicTypeSize.isAccessibilitySize` is `true` so badges and labels never collide.

### Quick container note for engineering
As you implement these flows, match presentation containers to task depth: use **push navigation** (`NavigationStack`) for plant details and journal entries, a **detented sheet** (`.sheet` with `.presentationDetents([.medium, .large])` and a visible drag indicator) for quick single-step watering notes or list filters, and a **full-screen modal** (`.fullScreenCover` with explicit **Cancel** + discard confirmation if unsaved) for the **Identify** camera flow or multi-step plant creation so an accidental downward swipe can't lose work.
