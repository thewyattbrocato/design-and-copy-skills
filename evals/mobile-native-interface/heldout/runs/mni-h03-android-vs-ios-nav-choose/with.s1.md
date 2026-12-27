Do not ship pixel-for-pixel iOS screens on Android. Cloning iOS chrome and gestures onto Android breaks system muscle memory—especially Android's bidirectional predictive back gesture—and makes the app feel foreign on the host OS.

Instead, keep **product architecture and brand identity shared**, and let **navigation chrome, gestures, and system containers diverge** to SwiftUI (iOS HIG) and Jetpack Compose (Material Design 3).

---

### 1. Keep Shared Across Both Platforms

Design and specify these once for both teams:

- **Information architecture & tab structure:** The same 3–5 peer destinations in the bottom bar (e.g., *Overview*, *Transactions*, *Budgets*, *Reports*), each maintaining an independent navigation stack where tapping the active tab scrolls to top or returns to root.
- **Brand identity & content:** Color palette roles, typography hierarchy (mapped to semantic system text styles that scale with Dynamic Type / Android font scale), icon style, tone, and core copy.
- **Container depth per flow:** Match the container to the task on both platforms:
  - *Detented bottom sheet* for quick filters, category pickers, or single-step confirmations where parent context helps.
  - *Push stack* for hierarchical drill-down (transaction list → expense detail → receipt).
  - *Full-screen modal* (with explicit Cancel/Save and discard guard) for multi-step expense or receipt capture so an accidental downward swipe can't lose unsaved work.
  - *Inline controls* for small in-place toggles or segmented switches.
- **Ergonomics & layout resilience:** Keep the primary action ("Add expense") in the lower thumb zone, keep Settings and destructive actions out of accidental thumb reach, and avoid fixed heights on text rows/cards so large accessibility fonts reflow cleanly.

---

### 2. Diverge by Platform (iOS HIG vs. Android Material 3)

Here is the concrete split for the founder's specific requests plus the closely coupled native conventions:

| Surface | iOS (HIG / SwiftUI) | Android (Material Design 3 / Compose) |
|---|---|---|
| **Bottom navigation** | Native `TabView` with icon + one-word label and translucent material blur. | Material 3 `NavigationBar` with active pill indicator, icon + label (and `NavigationRail` on tablets/foldables). Do not clone iOS's translucent tab bar. |
| **Top bar & titles** | Large scrolling title collapsing to a centered inline title; concise trailing actions. | Material 3 `TopAppBar` with a **left-aligned** title on pushed screens (`CenterAlignedTopAppBar` is optional on root tabs only) and a trailing overflow menu (`⋮`) for secondary actions. |
| **Back button & gesture** | Top-left `<` chevron (with previous title or `< Back`) + interactive **left-edge** swipe back. | Top-left arrow `←` (never `< Back` chevron) + system **predictive back** gesture (works from **both** left and right edges). Never override edge swipes. |
| **Row actions (delete/edit)** | Trailing swipe-to-delete (`.swipeActions`) is idiomatic as an accelerator, paired with tap or context-menu access. | Do **not** rely on hidden iOS-style swipe-to-delete rows (horizontal edge swipes also fight Android's bidirectional back gesture). Use a row overflow menu (`⋮`), detail-screen delete, or long-press multi-select action bar, paired with a `Snackbar` offering **Undo**. |
| **Action sheets & pickers** | Native `.confirmationDialog` (action sheet), detented `.sheet`, and inline `Menu`. | Replace Cupertino action sheets with Material 3 `ModalBottomSheet` (with drag handle, scrim tap-to-dismiss, and bottom safe-area padding) and Material `AlertDialog` for high-stakes confirmations. |
| **Primary CTA ("Add expense")** | Bottom safe-area inset bar (`safeAreaInset`) or bottom toolbar button. | Material 3 `FloatingActionButton` / `ExtendedFloatingActionButton` in the lower right, or a bottom bar. |
| **Transient feedback** | Subtle banners or inline state updates. | Material 3 `Snackbar` with a single optional action (e.g., *Undo*). |
| **Touch feedback & hit targets** | Opacity/scale highlight; `44×44pt` minimum touch target (~`8pt` gap). | Ripple / state-layer highlight; `48×48dp` minimum touch target (~`8dp` gap). |

---

### Practical Workflow Rule for the Team

Have design maintain **one shared flow spec and token set** (screens, IA, copy, brand tokens, and container depth) rather than pixel-identical mocks for both OSes. Let SwiftUI and Compose engineers implement bars, back stacks, sheets, dialogs, and touch feedback with **first-party native components**—if a component requires custom code on Android just to look like iOS (Cupertino action sheets, `< Back` chevrons, swipe-only row deletes), that's the signal to use the Material 3 equivalent instead.
