This spec is **ready to build**—it is already idiomatic for iOS/SwiftUI and handles all the key mobile fundamentals cleanly:

- **Navigation & gestures:** A 4-tab `TabView` with icon + text labels and standard `NavigationStack` drill-downs preserves iOS conventions and interactive edge-swipe back.
- **Thumb reach & safe areas:** Anchoring "Buy Ticket" in `.safeAreaInset(edge: .bottom)` puts the primary CTA in the thumb zone above the 44pt floor while clearing the home indicator.
- **Dynamic Type:** Semantic text styles, `HStack` → `VStack` reflow at accessibility sizes, and avoiding fixed card heights prevent text clipping.
- **Permissions & haptics:** Just-in-time location priming with a searchable fallback and restrained, semantic haptics (silent on scroll) are spot on.

### Three optional edge checks before locking

1. **Use `minHeight: 50` on the "Buy Ticket" button:** Treat 50pt as a minimum height (with vertical padding) rather than a fixed `height: 50` so the button text can grow or wrap cleanly at the largest accessibility Dynamic Type sizes.
2. **Hide the tab bar on trip detail:** Consider `.toolbar(.hidden, for: .tabBar)` on the pushed trip detail view so the bottom `.safeAreaInset` "Buy Ticket" bar sits cleanly above the home indicator instead of stacking on top of the tab bar.
3. **Match the permission pattern for Alerts:** If the **Alerts** tab uses push notifications for ferry delays or cancellations, defer the OS notification prompt until the rider turns on an alert for a route/sailing, just as you are doing for Location.
