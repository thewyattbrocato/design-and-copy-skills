Aim for **brand-identical, platform-native** rather than pixel-for-pixel identical. Since you’re already paying the cost of building natively in SwiftUI and Jetpack Compose, fighting Compose to mimic iOS (and maintaining custom clones of system components) slows down engineering, breaks OS features like Android’s predictive back, and makes the Android app feel subtly “off” to Android users.

Here is a practical split for Pebble Ledger.

---

### 1. Direct Call on the Founder’s 4 Specific Requests

| Element | Recommendation | iOS (SwiftUI / HIG) | Android (Compose / Material 3) |
| :--- | :--- | :--- | :--- |
| **Bottom tab bar** | **Keep same tabs & order; diverge styling** | `TabView` — hairline border/translucent bar (or Liquid Glass on newer iOS), compact icons + labels, active tint. | `NavigationBar` — pill-shaped active indicator behind icon, Material 3 surface tint/elevation. |
| **Centered nav-bar titles** | **Diverge** | Centered inline title (or Large Title that collapses to centered). | **Left-aligned** `TopAppBar` title (`CenterAlignedTopAppBar` is acceptable *only* on top-level brand screens if you really want symmetry, never on nested screens with back arrows). |
| **Top-left `< Back` chevron** | **Diverge** | Chevron `<` + previous screen title (or `"Back"`), plus left-edge swipe back. | **Arrow `←` icon only** (no label text), paired with system/predictive back gesture. Never put a chevron with `"< Back"` on Android. |
| **Swipe-to-delete rows** | **Diverge (or soften on Android)** | Standard `.swipeActions` (trailing red destructive button + full-swipe option). | Android users don’t reliably discover iOS-style reveal-a-button swipes. Use `SwipeToDismissBox` with a **Snackbar + Undo** (no confirmation dialog) *and* always provide a visible alternative (tap row → detail screen → delete, or `⋮` overflow menu). |
| **Cupertino action sheets on Android** | **Diverge** | `.confirmationDialog` (floating grouped sheet with separated Cancel button at bottom). | `ModalBottomSheet` (anchored to bottom edge, drag handle, list items with leading icons, dismissed by scrim tap or swipe down—no separate "Cancel" pill). |

---

### 2. What Should Stay Shared (Design Once, Build Twice)

These are where Pebble Ledger’s identity lives—keep them identical across both platforms:

* **Information Architecture & Flows:** Same tabs (e.g., *Transactions, Budgets, Insights, Settings*), same screen hierarchy, same multi-step flows (adding an expense, splitting a transaction, setting a budget).
* **Design Tokens:** Brand palette (mapped cleanly to M3 `ColorScheme` and SwiftUI semantic `Color` assets), spacing grid (4/8pt), corner-radius personality for *custom* cards/chips, icon set (use a shared icon family like Lucide/Phosphor for domain categories—groceries, rent, travel—while keeping *system* icons native: SF Symbols for share/back/edit on iOS, Material Symbols on Android).
* **Domain Components:** Expense list row layout (category icon, merchant, date, right-aligned tabular amount), budget progress bars, charts/graphs, category picker grid, receipt preview cards.
* **Copy, Formatting & States:** Identical microcopy, currency/number formatting rules (`tabular-nums`), empty states, onboarding sequence, and error messaging.

---

### 3. What Should Diverge (Follow Each Platform’s Native Defaults)

#### Navigation & Chrome
* **Primary "Add Expense" Action:**
  * **iOS:** `+` button in the top-right navigation bar (or a centered prominent tab item if it’s the #1 action).
  * **Android:** **FAB (`FloatingActionButton` or `ExtendedFloatingActionButton`)** in the bottom-right above the `NavigationBar`. This is one of the highest-leverage native wins for an expense tracker.
* **Modals & Sheets:**
  * **iOS:** `.sheet` with top-left `Cancel` and top-right `Save`/`Done` in the nav bar.
  * **Android:** Full-screen dialog or `ModalBottomSheet` with top-left `✕` close button and top-right `Save` button.
* **Top Bar Actions:**
  * **iOS:** Text buttons (`Edit`, `Done`, `Save`) or SF Symbol icons; overflow uses `ellipsis.circle` (`⋯`).
  * **Android:** Icon buttons + vertical `⋮` (`MoreVert`) overflow menu (`DropdownMenu`).

#### Gestures & System Integration
* **Back Navigation:**
  * **iOS:** Left-edge swipe-to-pop (automatic with `NavigationStack`).
  * **Android:** System back button / edge-swipe from *either* side, supporting **Predictive Back** animations. Never intercept back to mimic iOS pop behavior.
* **Undo & Feedback:**
  * **iOS:** Confirmation alert/dialog for destructive actions (or inline undo toast when appropriate); standard UIKit/SwiftUI haptics (`sensoryFeedback`).
  * **Android:** `Snackbar` with an `Undo` action for non-catastrophic deletes (like deleting an expense), anchored above the FAB/bottom bar.
* **Multi-select / Bulk Actions:**
  * **iOS:** Top-right `Edit` button entering selection mode.
  * **Android:** Long-press a transaction row to enter Contextual Action Mode (top bar transforms to show count + delete/categorize icons).

#### Standard Controls & Typography
* **Dialogs / Alerts:** SwiftUI `.alert` (centered, stacked or side-by-side buttons, destructive red text) vs. M3 `AlertDialog` (left-aligned title/body, right-aligned text/tonal buttons).
* **Pickers (Dates, Categories, Recurrence):**
  * **iOS:** Native `DatePicker` (compact/graphical/wheel) and menu pickers.
  * **Android:** M3 `DatePickerDialog` (calendar + keyboard input toggle) and `ExposedDropdownMenuBox`.
* **Form Controls:** Native `Toggle` vs. M3 `Switch`; native `Picker(.segmented)` vs. M3 `SingleChoiceSegmentedButtonRow` (or `FilterChip`s for expense filters).
* **Typography & Accessibility:** Use **SF Pro** (or your custom display font + SF Pro body) with Dynamic Type on iOS; **Roboto** (or custom display font + Roboto body) with `sp` font scaling on Android. Don’t ship SF Pro on Android (also a licensing violation).
* **System Bars & Edge-to-Edge:** Respect Safe Areas / Dynamic Island / home indicator on iOS, and full edge-to-edge (`enableEdgeToEdge()`) with proper `WindowInsets` for status bar, gesture nav pill, and 3-button nav bar on Android.

---

### 4. Practical Working Rule for the Team

When designing a new Pebble Ledger screen, ask one question:
> **“Is this a *Pebble Ledger* concept (an expense row, a budget ring, a spending chart), or an *OS* concept (going back, picking a date, confirming a delete, switching tabs)?”**

* **Pebble Ledger concept →** Design once, match across both platforms.
* **OS concept →** Use the native SwiftUI / Material 3 component out of the box.

This gives the founder a cohesive, unmistakable brand on both platforms while cutting UI engineering time and ensuring high ratings from both iOS and Android users.
