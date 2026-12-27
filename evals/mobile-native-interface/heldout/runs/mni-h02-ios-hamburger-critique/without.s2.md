Here are the 5 issues ranked **worst-first** by user impact, iOS platform friction, and App Store risk, along with what to change in SwiftUI before v1 ships.

---

### 1. Back-to-back OS permission alerts on first launch (Worst)
**Why it’s a problem:**
- **Burned permissions:** iOS only lets you trigger each system prompt once. Asking for Notifications, Camera, and Location before the user has even seen the app causes reflex denials—and recovering requires sending users into the iOS Settings app.
- **High drop-off & App Store Review risk:** Asking for Location and Camera with no visible purpose violates Apple’s Human Interface Guidelines (HIG) and can trigger rejection under App Store Review Guideline 5.1.1(iv) (especially Location if it isn't obviously essential).

**What to change:**
- Let users into the app first, then request each permission **just-in-time** at the moment of intent, preceded by a short in-app explanation (a sheet or inline card):
  - **Camera:** Ask only when the user taps **Identify** or **Add Photo**.
  - **Notifications:** Ask right after the user adds their first plant or enables a watering schedule (*“Want reminders when your Monstera needs water?”*).
  - **Location:** Question whether v1 needs it at all. If it's for local climate/weather care tips, ask only when enabling that feature (request `When In Use`, never `Always`), and offer a manual city/ZIP fallback.

---

### 2. Left-edge swipe opens the drawer on every screen (including detail pages)
**Why it’s a problem:**
- **Breaks iOS muscle memory:** On iOS, swiping from the left edge on any pushed screen is the system **interactive Back gesture**. Hijacking it on plant detail pages to open a global drawer feels immediately broken and disorienting.
- **Engineering debt:** Fighting `NavigationStack`’s built-in interactive pop gesture in SwiftUI requires fragile custom gesture overrides.

**What to change:**
- Drop the custom edge-swipe drawer completely (see #3). Use a standard SwiftUI `NavigationStack` for each top-level section so the native interactive swipe-back gesture works automatically on every plant detail page.

---

### 3. Top-left hamburger menu + slide-out drawer for 4 main areas
**Why it’s a problem:**
- **Anti-pattern on iOS:** Hamburger drawers hide top-level destinations, hurt discoverability (especially core features like *Identify* and *Watering*), add an extra tap to every switch, and put navigation in the hardest-to-reach corner of modern tall iPhones.
- **Exact fit for a Tab Bar:** Four peer destinations (`My Plants`, `Watering`, `Identify`, `Journal`) is the textbook iOS Tab Bar count (HIG recommends 3–5 tabs on iPhone).

**What to change:**
- Replace the drawer with a native SwiftUI `TabView`, giving each of the 4 areas its own tab with clear SF Symbols and its own `NavigationStack` (so each tab preserves its navigation history).
- If you plan to support iPad later, `.tabViewStyle(.sidebarAdaptable)` gives you an automatic floating tab bar/sidebar for free.

---

### 4. Primary “Log Watering” action as a 32×32pt top-right toolbar icon next to Settings
**Why it’s a problem:**
- **Fails minimum touch target:** Apple’s HIG requires at least **44×44pt** tap targets. Two 32×32pt icons side by side invite mis-taps.
- **Worst ergonomics & hierarchy:** The most frequent action on a plant page is tucked in the hardest-to-reach top-right corner with the same visual weight as a low-frequency Settings icon.
- **Misplaced Settings:** App-wide Settings shouldn't live on individual plant detail pages.

**What to change:**
- Move **Log Watering** into the thumb zone as a prominent, labeled button (e.g., `Label("Log Watering", systemImage: "drop.fill")` with `.buttonStyle(.borderedProminent)` and `.controlSize(.large)`), either pinned at the bottom via `.safeAreaInset(edge: .bottom)` or placed prominently in the top action card of the plant page.
- Keep the top-right `.toolbar` for secondary **plant-specific** actions (e.g., an `Edit` button or a single `ellipsis.circle` `Menu` for Edit / Archive / Delete). Move app-wide Settings to the top-right of the root **My Plants** screen.

---

### 5. Fixed 68pt plant cards, single-line truncated titles, and 11pt care badges
**Why it’s a problem:**
- **Breaks Dynamic Type & Accessibility:** Hardcoding `68pt` height clips text as soon as a user bumps their iOS text size up.
- **Unreadable metadata:** `11pt` is the absolute floor of the iOS type scale (`Caption 2`) and too small for scannable care status badges (*“Water today”*, *“Low light”*).
- **Truncated plant names:** Real houseplant names (*“Monstera deliciosa ‘Thai Constellation’”*, *“Fiddle Leaf Fig – Living Room”*) quickly become useless with single-line truncation.

**What to change:**
- Replace fixed `.frame(height: 68)` with `.frame(minHeight: 68)` (or intrinsic sizing + vertical padding) so cards grow naturally with text size.
- Use semantic SwiftUI text styles instead of fixed point sizes: `.headline` for plant names and `.footnote` or `.subheadline` for care badges (not `11pt`).
- Allow titles to wrap (`.lineLimit(2)` at standard sizes; unlimited at accessibility sizes), and check `@Environment(\.dynamicTypeSize)` to switch horizontal card rows (`HStack`) to vertical stacks (`VStack`) when `dynamicTypeSize.isAccessibilitySize` is true.

---

### Quick v1 summary for engineering
- **Navigation:** `TabView` (4 tabs) + per-tab `NavigationStack` (no drawer, no custom edge-swipe).
- **Plant Detail:** Bottom or prominent in-content **Log Watering** button (≥44pt tall); plant-only `Edit` / `•••` menu in the top-right toolbar.
- **Plant Cards:** Dynamic height, semantic fonts (`.headline` / `.footnote`), wrapping titles, Dynamic Type-aware layout.
- **Permissions:** Zero prompts on launch; contextual pre-prompts for Camera, Notifications, and (only if truly needed) Location.
