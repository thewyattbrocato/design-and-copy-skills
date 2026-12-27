For Pebble Ledger, the practical rule is: **share the brand, information architecture, and user flows; diverge on OS-owned navigation chrome, gestures, and system components.** Forcing pixel-for-pixel iOS chrome onto Android breaks muscle memory, fights Android’s system edge-back gesture, and costs extra engineering effort to maintain custom clones of native Compose components.

Here is a clear split the team can align on with your founder.

---

### 1. Keep Shared Across Both Platforms
This is what makes Pebble Ledger unmistakably the same product on iOS and Android:

* **Brand & design tokens:** Color palette and semantic roles (income, expense, over-budget warnings), typography hierarchy, spacing rhythm, illustration/icon style, and product copy/tone.
* **Information architecture:** The exact same 3–5 top-level peer tabs (e.g., *Overview*, *Transactions*, *Budgets*, *Insights*), each with its own independent navigation stack (tapping the active tab returns to root or scrolls to top).
* **Container choices by task depth:**
  * **Push navigation** for hierarchical drill-downs (Transaction list → Transaction detail → Receipt).
  * **Detented bottom sheet** for quick contextual tasks (category filter, sort order, quick account switcher) where seeing the parent screen helps orientation.
  * **Full-screen modal** (with explicit Cancel/Save and discard guard) for multi-step or unsaved-state flows like *Add Expense* or receipt scanning, so an accidental downward swipe can’t lose entered data.
* **Core mobile ergonomics:** Primary actions reachable in the lower thumb zone, flexible heights that grow/reflow cleanly under large accessibility text sizes, proper safe-area insets, and just-in-time permission prompts (e.g., request Camera only when tapping *Scan Receipt*).

---

### 2. Diverge by Platform (iOS HIG vs. Android Material 3)

| Surface | iOS (SwiftUI / HIG) | Android (Jetpack Compose / Material 3) | Why it must diverge |
|---|---|---|---|
| **Bottom Navigation** | `TabView` with icon + short label, translucent material blur | Material 3 `NavigationBar` with active pill indicator, icon + label (`NavigationRail` on foldables/tablets) | Same 3–5 destinations, but native bars handle safe areas, accessibility, and adaptive layouts automatically. |
| **Top Bar & Titles** | Large scrolling title collapsing to a centered title (`NavigationStack` + `.navigationTitle`); concise trailing actions | Material 3 `TopAppBar` with **left-aligned** title on detail screens (centered is fine on top-level tabs if you want parity); `⋮` overflow for secondary actions | Left-aligned titles and `⋮` menus match Android reading flow and system apps. |
| **Back Navigation** | Top-left `<` chevron (with optional previous title) + native interactive **left-edge swipe-back** | Top-left **`←` arrow** (`Icons.AutoMirrored.Filled.ArrowBack`) + native **predictive back** gesture (left *or* right edge) | A `<` chevron looks foreign on Android, and custom edge gestures break Android’s system predictive back. Never override edge swipes. |
| **Row Actions (Swipe-to-Delete)** | `.swipeActions` on `List` rows as an accelerator, paired with tap-to-detail or context menu | Do **not** rely on hidden swipe-to-delete; use a visible row `⋮` menu, long-press multi-select bar, or delete in the detail view, paired with a **`Snackbar` + Undo** | Edge swipes on Android trigger system back, making horizontal row swipes error-prone and less discoverable. |
| **Action Sheets & Feedback** | Cupertino `.confirmationDialog` (bottom-anchored action sheet) and detented `.sheet` with drag grabber | Material 3 `ModalBottomSheet` (with drag handle + scrim tap to dismiss), `AlertDialog` for destructive confirmations, and `Snackbar` for transient updates | Cupertino action sheets on Android break dismiss expectations, typography, and TalkBack focus conventions. |
| **Primary Action ("Add Expense")** | Bottom safe-area inset bar (`safeAreaInset`) or bottom toolbar button | Material 3 `FloatingActionButton` (FAB / Extended FAB) in the lower-right thumb zone | Both stay in the lower thumb zone, using each platform’s established affordance for a dominant creation action. |
| **Touch Targets & Feedback** | `44×44pt` minimum hit target; opacity/scale press highlight | `48×48dp` minimum hit target; Material ripple / state layer highlight | Android’s touch floor is slightly larger (`48dp`), and ripple feedback is the expected confirmation of a tap. |

---

### Practical Takeaway for the Founder & Team
* **One shared spec for *what* the app does:** One IA, one set of flows, one set of semantic tokens (colors, type roles, spacing), and identical copy.
* **Native primitives for *how* it behaves:** Let SwiftUI render `TabView`, `NavigationStack`, `.swipeActions`, and `.confirmationDialog`, and let Compose render `NavigationBar`, `TopAppBar`, `ModalBottomSheet`, `FAB`, and `Snackbar`. You’ll ship faster, avoid fighting OS gestures, and get Dynamic Type, TalkBack/VoiceOver, and predictive back for free.
