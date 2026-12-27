Assuming this v1 targets one-handed iPhone use in SwiftUI, here are the five issues ranked **worst-first** with concrete iOS fixes.

---

### 1. Back-to-back OS permission alerts on cold launch (Worst)
**Why it hurts on iOS:** iOS only gives you **one** automatic prompt per permission. Firing Notifications, Camera, and Location alerts before the user has even seen the app or signed up trains them to tap *Don't Allow* on all three—permanently blocking core features unless they manually dig into iOS Settings later.

**What to change:**
- Remove all cold-launch permission prompts and let the user enter the app first.
- Trigger each permission **just in time** at the moment of clear intent, with a brief plain-language pre-prompt (*Continue* / *Not now*) when context isn't obvious, and design a first-class denied fallback for each:
  - **Camera:** Ask only when the user taps **Identify** or adds a plant photo. *Denied fallback:* pick from Photos or search/enter species manually.
  - **Notifications:** Ask only after the user adds a plant or turns on a watering reminder. *Denied fallback:* show due plants clearly in the in-app **Watering** tab.
  - **Location:** Ask only when the user opts into local weather/frost/light guidance (e.g., tapping *Use my location*). *Denied fallback:* manual city, ZIP, or hardiness zone picker.
- Only surface a single, non-nagging link to iOS Settings (`UIApplication.openSettingsURLString`) if the user later retries a feature they previously denied.

---

### 2. Left-edge swipe opening the drawer on every screen
**Why it hurts on iOS:** Swiping from the left edge is iOS's built-in interactive back gesture. Overriding it on plant detail pages breaks core system muscle memory, causes accidental navigation away from the current task, and makes the app feel non-native.

**What to change:**
- Delete the custom left-edge swipe gesture entirely.
- Use a standard `NavigationStack` inside each tab so iOS's native interactive swipe-back and top-left back chevron work untouched on plant detail pages and all nested screens.

---

### 3. Top-left hamburger drawer hiding 4 primary sections
**Why it hurts on iOS:** Four peer destinations (`My Plants`, `Watering`, `Identify`, `Journal`) are the ideal count (3–5) for an iOS bottom tab bar. A top-left hamburger menu hides the app's structure in the hardest corner to reach one-handed and forces extra taps for every switch.

**What to change:**
- Replace the hamburger icon and slide-out drawer with a native SwiftUI `TabView` at the bottom, using an SF Symbol and short label for each of the 4 tabs (`My Plants`, `Watering`, `Identify`, `Journal`).
- Give each tab its own `NavigationStack` so switching tabs preserves scroll position and drill-down state, and tapping the active tab returns to its root or scrolls to the top.

---

### 4. Primary "Log Watering" button in the top-right nav bar at 32×32pt next to Settings
**Why it hurts on iOS:** This stacks three ergonomic issues:
1. **Out of thumb reach:** The plant page's main action sits in the top-right corner, away from one-handed thumb reach.
2. **Below the touch target floor:** `32×32pt` is well below iOS's `44×44pt` minimum hit target.
3. **High mis-tap risk:** Placing the primary action right next to a Settings gear invites accidental taps and muddies action hierarchy.

**What to change:**
- Move **Log Watering** to the lower thumb zone as a prominent button inside `.safeAreaInset(edge: .bottom)` (at least `44pt` tall, clearing the home indicator automatically). Pair completion with a single semantic success haptic (`.sensoryFeedback(.success, trigger: ...)`); keep scrolling and routine taps silent.
- Keep **Settings** (or an overflow/edit menu) in the top-right toolbar, ensuring its hit area meets the `44×44pt` minimum (even if the visual SF Symbol is smaller) with at least `~8pt` separation from any adjacent toolbar item.

---

### 5. Fixed 68pt plant cards with single-line truncated titles and 11pt care badges
**Why it hurts on iOS:** Fixed container heights clip or overlap text as soon as a user increases iOS Dynamic Type (especially accessibility sizes AX1–AX5). Single-line truncation cuts off real plant names (e.g., *"Monstera deliciosa — Living Room"*), and hardcoded `11pt` badges ignore user font preferences and fail legibility.

**What to change:**
- Replace the fixed `68pt` height with `.frame(minHeight: 68)` (or `>= 44pt`) plus vertical padding so cards grow naturally with their content.
- Use semantic SwiftUI text styles (`.headline` for titles, `.subheadline` or `.caption` for care badges) instead of hardcoded `11pt` sizes so everything scales with Dynamic Type.
- Allow titles to wrap (e.g., `lineLimit(2)` or unconstrained instead of `1`).
- Check `@Environment(\.dynamicTypeSize)` and reflow horizontal card layouts into vertical stacks when `dynamicTypeSize.isAccessibilitySize` is `true` (or use `ViewThatFits`) so thumbnails, titles, and care badges stack cleanly without squeezing into narrow columns.
