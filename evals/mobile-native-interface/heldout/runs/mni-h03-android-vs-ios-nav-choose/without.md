Pixel-for-pixel iOS parity on Android backfires for two practical reasons: it breaks muscle memory (especially Android’s system edge-back gesture and Material feedback) and forces your Compose team to fight the framework to rebuild Cupertino controls—making a native app feel like an uncanny port.

The best split for **Pebble Ledger** is **shared brand, information architecture, and domain UI; native chrome, gestures, and system controls**.

---

### 1. Keep Shared Across Both Platforms
These are what make Pebble Ledger feel like *one* product regardless of device:

* **Information architecture & flows:** Same top-level tabs in the same order (e.g., *Overview, Transactions, Budgets, Settings*), same screen hierarchy, and identical multi-step flows (adding an expense, splitting a transaction, setting a budget).
* **Brand design tokens:** Same semantic color palette (brand accent, income/expense/over-budget status colors), spacing/grid scale, corner-radius *personality* on custom cards, and custom brand display font for hero numbers (e.g., balances and transaction totals).
* **Domain-specific components:** Charts, spending rings, budget progress bars, category badges/icons, and transaction row *information layout* (merchant, category, timestamp, formatted amount).
* **Copy & business logic:** Labels, empty states, validation rules, currency/locale formatting, and error messaging.

---

### 2. Diverge by Platform (iOS HIG vs. Android Material Design 3)

#### Navigation
| Pattern | iOS (SwiftUI / HIG) | Android (Compose / MD3) |
| :--- | :--- | :--- |
| **Top bar & titles** | Centered title (or `NavigationStack` Large Title collapsing to centered). | Left-aligned `TopAppBar` / `MediumTopAppBar`. *(Compromise for your founder: MD3 supports `CenterAlignedTopAppBar` on top-level tabs, but detail screens should stay left-aligned.)* |
| **Back button** | Top-left `< Back` (chevron + optional previous title). | Top-left `←` arrow icon only (no chevron, no "Back" text). |
| **Bottom tabs** | `TabView` with translucent/glass bar and active icon/label tint. | `NavigationBar` with MD3 pill indicator behind the active icon and tonal surface (`surfaceContainer`). |
| **Primary "Add Expense" CTA** | Trailing `+` button in the navigation bar or toolbar. | Bottom-right `FloatingActionButton` (`FAB` / `ExtendedFAB`) above the `NavigationBar`. |
| **Secondary screen actions** | Trailing icon/text buttons or `Menu` (`…`). | Trailing icons + vertical overflow menu (`⋮`). |

#### Gestures & Feedback
| Pattern | iOS (SwiftUI / HIG) | Android (Compose / MD3) |
| :--- | :--- | :--- |
| **Back navigation** | Left-edge swipe-to-pop. | System **Predictive Back** from *either* left or right edge (plus 3-button nav). Do not attach custom horizontal gestures to screen edges. |
| **Row swipe-to-delete** | `.swipeActions` revealing red `Delete` / `Edit` buttons with full-swipe commit. | **Avoid iOS-style multi-button reveal trays**—they clash with Android’s right-edge back gesture. Use MD3 `SwipeToDismissBox` paired with an **Undo `Snackbar`**, or long-press contextual multi-select (Contextual Action Bar) + detail-screen delete. |
| **Scroll & refresh** | Rubber-band overscroll bounce + `.refreshable` spinner. | Stretch overscroll + MD3 `PullToRefreshBox`. |
| **Touch feedback & haptics** | Row highlight/opacity fade + Core Haptics (`.sensoryFeedback`). | Material ripple (`Indication`) + `HapticFeedbackConstants`. |

#### Components (High-Impact for an Expense Tracker)
| Component | iOS (SwiftUI / HIG) | Android (Compose / MD3) |
| :--- | :--- | :--- |
| **Action sheets** | Cupertino `confirmationDialog` (detached bottom `Cancel` button). | `ModalBottomSheet` with a top drag handle—no detached `Cancel` button (dismiss via scrim tap, swipe down, or back gesture). |
| **Confirmation alerts** | Centered alert, hairline dividers, stacked or side-by-side buttons, red destructive text. | MD3 `AlertDialog`, 28dp radius, left-aligned copy, right-aligned action buttons (`Cancel` left, primary action right). |
| **Date & category pickers** | Inline/graphical `DatePicker`, wheel pickers, `Picker` menus. | `DatePickerDialog` / `DateRangePicker`, `ExposedDropdownMenuBox`, or `ModalBottomSheet` list. |
| **Transient feedback** | Subtle top/bottom banner or toast (rarely interactive). | Bottom `Snackbar` (especially for *“Transaction deleted — Undo”*). |
| **Form controls & search** | Native `Toggle`, segmented `Picker`, `.searchable` bar. | MD3 `Switch`, `SingleChoiceSegmentedButtonRow`, `SearchBar` / `DockedSearchBar`. |
| **Surfaces & typography** | SF Pro for UI chrome, blur/vibrancy materials, thin hairline dividers. | Roboto for UI chrome, tonal surface elevation (`surfaceContainerLow`/`High`) instead of heavy blur. |

---

### 3. Practical Workflow for the Team
To avoid doubling design effort while keeping both platforms native:
1. **Design once, map chrome:** Design canonical screens in Figma for the shared layout, tokens, and custom expense-tracking widgets, and maintain a single **Platform Mapping Sheet** (like the tables above) so iOS and Android engineers automatically swap in native navigation bars, sheets, pickers, and dialogs.
2. **Pitch the founder on "Brand-Identical, Platform-Native":** Keep colors, custom amount typography, charts, card styling, and tab structure 100% unified—and optionally use MD3's `CenterAlignedTopAppBar` on top-level screens—while letting back navigation, swipe-to-delete, FAB, and bottom sheets follow each OS's rules. That preserves the founder's brand consistency without hurting Android usability or inflating Compose maintenance cost.
