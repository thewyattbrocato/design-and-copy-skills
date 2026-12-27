Push back on pixel-for-pixel cloning. Pebble Ledger should feel unmistakably like **one product** in brand, structure, and tone, while respecting each OS's navigation chrome, gestures, and system controls so Android users don't fight their phone's muscle memory.

---

### 1. What should stay shared across both platforms
Keep these identical in one shared design spec so the brand and UX stay cohesive:
- **Information architecture & tab structure:** Same 3–5 peer top-level destinations (e.g., *Overview, Transactions, Budgets, Settings*), same tab labels, and independent navigation stacks per tab (tapping the active tab pops to root / scrolls to top).
- **Brand visual system:** Color palette & semantic tokens (income, expense, over-budget, destructive), typography hierarchy/roles, iconography style, spacing rhythm, and card/list layouts.
- **Content & microcopy:** Screen titles, category names, empty states, error copy, and confirmation wording.
- **Task-depth container logic:** Both platforms use the same rule for *when* to push a screen (transaction detail), open a bottom sheet (category/date filter, quick actions), or open a full-screen modal (multi-step receipt capture or unsaved expense entry with a discard guard).
- **Thumb-zone ergonomics & accessibility:** Primary actions live in the lower third, never in the top corner; text containers use flexible heights so Dynamic Type (iOS) and Android font scaling never clip.

---

### 2. Where to diverge: iOS (SwiftUI / HIG) vs. Android (Compose / Material 3)

| Area | iOS (HIG / SwiftUI) | Android (Material Design 3 / Compose) |
|---|---|---|
| **Bottom navigation** | `TabView` with icon + short label and translucent material blur. | `NavigationBar` with M3 pill active indicator, icon + label (`NavigationRail` on tablets/foldables). |
| **Top app bar titles** | Large scrolling title collapsing to a **centered** inline title (`navigationBarTitleDisplayMode`). | **Left-aligned** title in `TopAppBar` (centered only on top-level tabs if desired; left-aligned on sub-screens), with overflow menu (`⋮`) for secondary actions. |
| **Back button & gesture** | Top-left `< Back` chevron (with previous title or `<`) + interactive left-edge swipe back. | Top-left `←` arrow (`Icons.AutoMirrored.Filled.ArrowBack`) + system **predictive back** gesture (left or right edge). Never intercept edge swipes. |
| **Row actions (Swipe-to-delete)** | `.swipeActions` as a familiar accelerator—still paired with tap-to-detail or `.contextMenu` so actions aren't hidden. | **Do not rely on swipe-only delete** (it collides with Android's edge-back gesture). Use an overflow menu (`⋮`), long-press multi-select contextual bar, or swipe paired with a `Snackbar` + **Undo**. |
| **Action sheets & confirmations** | `.confirmationDialog` (Cupertino action sheet) or detented `.sheet` (`presentationDetents`) for short contextual picks. | `ModalBottomSheet` (with drag handle and scrim tap-to-dismiss) for action lists/pickers; Material `AlertDialog` for high-stakes destructive confirms (e.g., "Delete account"). |
| **Primary "Add Expense" CTA** | Bottom `.safeAreaInset` button or bottom toolbar action in the lower thumb zone. | `FloatingActionButton` or `ExtendedFloatingActionButton` anchored bottom-end (classic M3 pattern for a single dominant creation action). |
| **Transient feedback** | Subtle inline banner or toast; confirmation dialogs for destructive actions. | M3 `Snackbar` anchored above the bottom bar with a single **Undo** action (especially after deleting an expense). |
| **Touch feedback & target floor** | Opacity/scale highlight; **`44×44pt`** minimum hit target. | Material ripple / state layer; **`48×48dp`** minimum hit target (~8dp gap between adjacent targets). |

---

### 3. Addressing the founder's 5 specific requests

1. **iOS-style bottom tab bar on Android → Diverge the component, share the tabs.**
   Keep the exact same tabs and icons, but render SwiftUI `TabView` on iOS and Compose M3 `NavigationBar` (with pill indicator) on Android. Cloning iOS's translucent blur bar on Android looks dated and breaks Material theming/adaptive rail behavior.
2. **Centered nav-bar titles everywhere → Diverge on sub-screens.**
   iOS defaults to centered inline titles; Android Material 3 defaults to left-aligned titles next to the `←` arrow (`TopAppBar`), leaving room for trailing actions and reading naturally on Android.
3. **Top-left `< Back` chevron on Android → Diverge.**
   Always use the `←` arrow on Android and preserve system predictive back (which works from *both* left and right screen edges). A `< Back` label feels alien on Android and crowds the top bar.
4. **iOS swipe-to-delete rows on Android → Diverge.**
   On Android, swiping from the right or left edge triggers the OS back gesture, so iOS-style swipe-to-delete causes accidental back-navigation and frustration. Make delete discoverable via the transaction detail screen, row overflow menu, or long-press multi-select—and back it with a `Snackbar` **Undo** button.
5. **Cupertino-style action sheets on Android → Diverge.**
   Replace Cupertino's floating bottom-grouped sheet with a Material 3 `ModalBottomSheet` (full-width sheet with top drag handle, scrim tap-to-dismiss, and bottom safe-area padding) for quick picks, and a standard `AlertDialog` for destructive confirmations.

---

### 4. Practical team workflow
- **Design (Figma):** Maintain one shared token library (colors, type scale, spacing, icons) and design core flows once using shared IA/copy, with lightweight platform component swaps only for the chrome layer (top bar, bottom bar, FAB vs. inset CTA, sheets/dialogs, row actions).
- **Engineering:** Let SwiftUI (`NavigationStack`, `TabView`, `.sheet`, `.confirmationDialog`) and Compose (`Scaffold`, `TopAppBar`, `NavigationBar`, `FloatingActionButton`, `ModalBottomSheet`, `SnackbarHost`) handle native chrome, gestures, safe areas, and touch feedback out of the box—you ship faster, avoid gesture bugs, and get OS updates (like Android predictive back) for free.
