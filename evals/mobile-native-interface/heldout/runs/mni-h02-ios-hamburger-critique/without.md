Here is a worst-first critique of the v1 spec based on Apple’s Human Interface Guidelines (HIG) and native SwiftUI patterns.

---

### 1. Three back-to-back OS permission alerts on first launch *(Worst)*
* **Why it hurts on iOS:** iOS system permission prompts (`Notifications`, `Camera`, `Location`) are **one-shot**—if a user reflexively taps *Don't Allow* before they even see the app, you can never prompt them again and have to send them into iOS Settings. Ambushing users on cold launch tanks onboarding conversion and risks **App Store Review rejection (Guideline 5.1.1)**, especially for Location when no visible feature justifies it.
* **What to change:** Ask **just-in-time**, right when the user triggers the feature:
  * **Notifications:** Prompt after the user adds their first plant or enables reminders (optionally preceded by a brief in-app explainer).
  * **Camera:** Prompt only when they tap **Identify** or **Add Photo**.
  * **Location:** Cut it from v1 unless a core feature truly requires it (e.g., local climate/sunlight). If needed, request `When In Use` only when opting into that feature, with manual city/ZIP entry as a fallback.

### 2. Left-edge swipe opens the drawer on every screen, including detail pages
* **Why it hurts on iOS:** The left-edge swipe is iOS’s most ingrained system gesture—it pops the current view in a `NavigationStack`. Hijacking it on plant detail pages breaks muscle memory, fights SwiftUI’s native `interactivePopGestureRecognizer`, and surprises users who try to swipe back to their plant list.
* **What to change:** Remove the edge-swipe drawer completely. Let `NavigationStack` own the native left-edge swipe-to-go-back gesture on every pushed detail view.

### 3. Top-left hamburger menu drawer for the 4 main areas
* **Why it hurts on iOS:** Four top-level destinations (**My Plants**, **Watering**, **Identify**, **Journal**) is the textbook use case for an iOS **Tab Bar**. A hamburger drawer hides core features, prevents showing live badges (like overdue waterings), forces a two-tap interaction in the hardest-to-reach corner of large iPhones, and collides with the top-left Back button on pushed screens.
* **What to change:** Use a native SwiftUI `TabView` with 4 tabs, each wrapping its own `NavigationStack` so tab state and scroll position persist:
  * **My Plants**, **Watering** (using `.badge()` for plants due today), **Identify**, and **Journal**.
  * *(Bonus: if you ever support iPad, `.tabViewStyle(.sidebarAdaptable)` adapts it automatically.)*

### 4. Fixed 68pt plant cards, single-line truncated titles, and 11pt badges
* **Why it hurts on iOS:** Hardcoded heights and `11pt` fixed font sizes break **Dynamic Type**—text will clip or collide for users who increase system text size. Single-line truncation also hurts a plant app specifically, where names like *"Monstera Deliciosa — Living Room"* get cut off into indistinguishable ellipses.
* **What to change:**
  * Replace `frame(height: 68)` with intrinsic sizing (e.g., `frame(minHeight: 68)` inside a `List` or `LazyVStack`) so rows grow cleanly with text size.
  * Replace hardcoded `11pt` fonts with semantic Dynamic Type styles (`.headline` for plant name, `.subheadline` for species/room, `.caption` or `.footnote` for care badges).
  * Allow `.lineLimit(2)` on titles, and adapt badge layout vertically at Accessibility text sizes (`dynamicTypeSize.isAccessibilitySize`).

### 5. Top-right 32×32pt 'Log Watering' icon beside the Settings gear
* **Why it hurts on iOS:**
  * **Tap targets:** HIG requires a **44×44pt minimum** hit area. Two 32×32pt icons side-by-side invite mis-taps—especially accidentally opening Settings when trying to water a plant.
  * **Ergonomics & hierarchy:** Logging a watering is the primary action on a plant page, yet it is placed in the hardest-to-reach corner, stripped of a text label, and given the same visual weight as Settings.
  * **Scope confusion:** App-wide Settings doesn’t belong on every plant detail page.
* **What to change:**
  * Move **Log Watering** into the thumb zone as a labeled `.borderedProminent` button (e.g., `Label("Log Watering", systemImage: "drop.fill")`) pinned via `.safeAreaInset(edge: .bottom)` or placed prominently in the plant header.
  * Keep the top-right `.toolbar` strictly for plant-level secondary actions—an **Edit** button or a `Menu` (`ellipsis.circle`) for *Edit Plant*, *Watering Schedule*, and *Delete*—letting SwiftUI’s native `ToolbarItem` provide the 44×44pt hit targets automatically.
  * Move app-wide **Settings** to the top-level **My Plants** navigation bar.

---

### Recommended v1 Navigation Skeleton
* **Root:** `TabView` → `My Plants` | `Watering` (badged) | `Identify` | `Journal`
* **Plant Detail:** Pushed via `NavigationStack` (native swipe-back), `Edit` / `•••` in the top-right toolbar, and a labeled **Log Watering** primary button in the bottom safe area or header.
* **First Launch:** Straight into the app (or lightweight value-prop onboarding) with zero permission prompts until the user invokes a feature that needs one.
