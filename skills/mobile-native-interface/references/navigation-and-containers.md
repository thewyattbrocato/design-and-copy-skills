# Navigation and containers

Platform navigation feels effortless when users rely on the muscle memory they already built across their phone. Every time an app invents custom chrome or clones another OS's gestures, users mis-tap, lose their place, or fight the system.

## Top-level navigation and thumb reach

- **Default to a bottom bar for 3 to 5 peer destinations.** Use a native bottom tab bar (`TabView` on iOS) or Material 3 bottom navigation bar (Android) with an icon and a short one-word label per tab. Keep each tab's navigation stack independent so switching tabs preserves state, and tapping the active tab returns to its root or scrolls to the top.
- **Avoid hamburger drawers for primary sections.** Side drawers hide top-level destinations in the hardest corner to reach one-handed and frequently conflict with system edge-swipe back. Reserve drawers (or a Material 3 navigation rail on tablets/foldables) for secondary switching across many workspaces or deep account structures where 5 tabs genuinely cannot fit.
- **Keep primary actions in the lower third.** Anchor the main CTA in a bottom safe-area inset bar, a floating action button (Android Material 3), or the lower thumb arc. Keep Settings, overflow menus, and destructive actions out of the primary thumb target so hasty taps do not misfire.
- **Touch target floors (starting points).** Size interactive controls to at least `44×44pt` on iOS and `48×48dp` on Android (visual glyph can be smaller as long as the hit area meets the floor), with roughly `8px/pt` minimum gap between adjacent interactive targets.

## Shared core vs iOS HIG and Android Material 3

Do not clone iOS pixel-for-pixel onto Android or vice versa. Share product architecture, brand palette roles, tone, and core copy; diverge where host OS conventions shape muscle memory:

| Surface | Keep shared | iOS (HIG / SwiftUI) | Android (Material Design 3 / Compose) |
|---|---|---|---|
| **Back navigation** | Predictable stack depth | Interactive left-edge swipe back + top-left back chevron with previous title or `<` | System predictive back gesture (left or right edge) + top-left arrow `←`; never override edge swipe |
| **Top bar** | Clear screen title & minimal actions | Large scrolling title collapsing to centered title; concise trailing actions | Left-aligned title (or centered on top-level tabs) in Top App Bar; overflow menu for secondary items |
| **Primary action** | Visible in lower thumb reach | Bottom safe-area inset bar (`safeAreaInset`) or bottom toolbar button | Floating Action Button (FAB / Extended FAB) for a single dominant creation action, or bottom bar |
| **Bottom navigation** | Same 3–5 peer sections | `TabView` with icon + label, translucent material blur | Material 3 `NavigationBar` with pill active indicator, icon + label; `NavigationRail` on wide screens |
| **Transient feedback & pickers** | Plain, non-blocking updates | Inline menus, confirmation dialogs, detented sheets, subtle banners | Material 3 `ModalBottomSheet`, `Snackbar` with single Undo/Action, Material dialogs |
| **Row actions** | Discoverable without memorizing gestures | Swipe actions allowed as accelerators, paired with tap/context-menu access | Do not rely on hidden swipe-only delete; pair with overflow menu or multi-select action bar |
| **Touch feedback & sizing** | Clear pressed state | Opacity/scale highlight, `44×44pt` minimum | Ripple / state layer highlight, `48×48dp` minimum |

## Presentation containers by task depth

Choose one container per flow based on how much context the person needs and what happens if they dismiss early:

1. **Detented bottom sheet (partial + expandable):**
   - *Use for:* filters, sorting, quick item pickers (2–6 options), single-step confirmations, or lightweight detail previews where seeing the parent screen dimmed behind the sheet keeps the user oriented.
   - *Must include:* visible top drag grabber, tap-scrim or close button dismissal (accessibility alternative to dragging), scrollable interior when expanded, and bottom safe-area inset padding.
   - *Fails when:* used for long multi-step forms or signature capture where downward dragging fights scrolling or discards entered data.
2. **Push onto navigation stack:**
   - *Use for:* hierarchical drill-down (list item -> detail page -> attachment/sub-detail), reading multi-section content, and browsing workflows where back-history should feel linear.
   - *Must include:* preserved native back gesture and clear screen title.
   - *Fails when:* used for a tiny 2-option filter (unnecessary full-screen context jump) or a modal checkout that shouldn't stay in back history after completion.
3. **Full-screen modal (cover):**
   - *Use for:* focused multi-step creation, camera/document capture, signing/consent flows, or high-stakes edits with unsaved state.
   - *Must include:* explicit Cancel / Close button (with discard confirmation if the user entered data), clear step progress if multi-step, and explicit primary completion CTA.
   - *Fails when:* used for read-only detail pages (breaks edge-swipe back expectation) or quick single-choice pickers.
4. **Inline expansion / in-place control:**
   - *Use for:* toggles, segmented controls, steppers, or selecting from 2–4 compact choices directly inside a form without leaving context.
