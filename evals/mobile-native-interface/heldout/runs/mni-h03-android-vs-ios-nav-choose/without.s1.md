For a daily-use utility like an expense tracker, **identical pixels create an *unfamiliar* experience on Android**, because users rely on OS muscle memory to log and review transactions quickly. The right split for Pebble Ledger is: **share the brand, information architecture, and data presentation; diverge on OS chrome, navigation mechanics, and system gestures.**

---

### 1. Keep Shared Across Both Platforms
These define Pebble Ledger’s identity and mental model—keep them consistent across SwiftUI and Compose:

* **Information Architecture & Flows:** Same top-level tabs (e.g., *Transactions, Budgets, Insights, Accounts*), same screen hierarchy, same multi-step flows (like splitting an expense or setting a budget).
* **Brand Tokens:** Color palette (brand accents, semantic income/expense colors, category colors), iconography style (same stroke weight/metaphor for category icons), spacing scale, and data visualizations (charts, progress rings).
* **Content & Domain Formatting:** Currency formatting, negative/positive sign conventions, date grouping ("Today", "Yesterday"), copy/microcopy, and empty/error states.
* **Domain Widgets:** Custom ledger cards, budget progress bars, and transaction row *content* (icon, merchant, category, amount, date).

---

### 2. Diverge by Platform (iOS HIG vs. Android Material 3)

| Area | iOS (SwiftUI / HIG) | Android (Jetpack Compose / M3) | Why Diverge |
| :--- | :--- | :--- | :--- |
| **Bottom Navigation** | `TabView` — icon + label, accent-tinted active icon, translucent bar. | `NavigationBar` — icon inside a **pill-shaped active indicator** + label, M3 surface tint. | The pill indicator is the primary M3 active-state cue; iOS-style tint-only tabs look dated/broken on Android. |
| **Top App Bar & Back Button** | Large title collapsing to centered inline title; top-left **`< Back`** chevron (often with previous screen title). | `TopAppBar` (left-aligned) or `CenterAlignedTopAppBar`; top-left **`←` arrow only** (no text label), paired with Android’s **Predictive Back** edge gesture. | Android users expect an arrow (`←`), not `< Back`, and swipe from *either* screen edge to go back. |
| **Primary "Add Expense" CTA** | Top-right `+` nav bar button (or prominent bottom/tab bar action). | Bottom-right **`FloatingActionButton` (FAB)** (or Extended FAB). | Thumb-reach ergonomics and M3 convention; Android users immediately scan bottom-right for "create". |
| **Swipe-to-Delete Rows** | `swipeActions` — partial swipe reveals a red **Delete** button (requiring a tap) or full swipe deletes. | `SwipeToDismissBox` — full swipe removes the row **immediately** and shows an M3 **`Snackbar` with "Undo"**. | Swipe-to-reveal-button feels clunky on Android and fights Android’s edge-back gesture (keep swipe-to-delete on the *trailing/right-to-left* edge or pair with a long-press menu). |
| **Action Sheets & Menus** | `confirmationDialog` (detached rounded Cupertino sheet at bottom with separate Cancel button). | `ModalBottomSheet` (full-width sheet anchored to bottom with drag handle, no detached Cancel button) or `DropdownMenu` for overflow options. | Detached Cupertino action sheets look foreign on Android; M3 sheets support drag-to-dismiss and scrim-tap natively. |
| **Destructive Alerts** | Center `alert` with stacked or side-by-side buttons, red destructive text. | M3 `AlertDialog` with right-aligned text buttons (Cancel left, Confirm right). | Button order and visual hierarchy are muscle memory—inverting them causes accidental deletions. |
| **Pickers (Date, Time, Category)** | Graphical/wheel `DatePicker`, inline menus. | M3 `DatePickerDialog` (calendar/input toggle), `ModalBottomSheet` for category lists. | Native pickers handle accessibility, locale, and keyboard input for free. |
| **Typography & System Chrome** | SF Pro (`tabular-nums` for amounts), translucent blur materials, light haptics. | Roboto / brand font (`tnum` for amounts), tonal surface elevation (not blur), Android system haptics, edge-to-edge system bars. | Fighting system fonts and blur in Compose costs performance and hurts legibility. |

---

### 3. Direct Verdict on the Founder’s 4 Specific Requests

1. **Centered nav-bar titles on Android → *Safe to compromise (Allow)***
   * Material 3 explicitly includes `CenterAlignedTopAppBar` for top-level screens. If the founder wants centered titles on both platforms, you can adopt it cleanly on Android without breaking M3—just keep the back icon as `←` (no `< Back` text) and avoid faking iOS's collapsing large-title physics.
2. **iOS-style bottom tab bar on Android → *Diverge***
   * Keep the exact same tabs, order, and icons, but render with Compose’s `NavigationBar` (pill indicator, M3 height/ripple).
3. **Top-left `< Back` chevron button on Android → *Diverge***
   * Use `Icons.AutoMirrored.Filled.ArrowBack` (`←`) with no text label, and wire up Android’s native Predictive Back animation. Using `< Back` is the #1 visual tell of a lazy iOS port.
4. **iOS swipe-to-delete & Cupertino action sheets on Android → *Diverge***
   * **Swipe-to-delete:** Keep the swipe gesture, but on Android make it full-swipe-to-delete + **Snackbar with Undo** (and disable leading-edge swipe so it doesn't collide with Android's system back gesture). Also offer delete via long-press or a `⋮` menu for discoverability.
   * **Action sheets:** Use `ModalBottomSheet` on Android instead of a Cupertino sheet.

---

### 4. Practical Rule of Thumb for the Team
* **Designers:** Maintain one shared **brand token & domain component library** (colors, category icons, transaction rows, charts), and let each platform use its own **navigation & overlay kit** (SwiftUI HIG kit vs. M3 Compose kit) instead of redlining pixel-identical mockups for both.
* **Engineers:** If you have to write custom gesture interceptors or custom drawing code in Compose just to mimic SwiftUI (or vice versa), stop—that's the exact boundary where the platforms should diverge.
