*Assumes native iOS (SwiftUI/UIKit) on iPhone viewports (375–430pt wide), targeting default Dynamic Type through AX3 (and scaling safely through AX5).*

---

### 1. Root-Cause Diagnosis

At AX3, iOS body text scales to roughly **2.3×** its default size (~40pt vs. 17pt). Every bug comes from combining **fixed container heights** with **rigid horizontal space budgets** that only fit default text:

1. **Top header (`44pt` fixed height; centered title colliding with `Back` and `Pause`)**
   - A fixed `44pt` bar cannot expand vertically when button labels or titles grow.
   - Placing a multi-word centered title (`Tempo Run — 5K`) between two text buttons splits ~390pt of width three ways. Once `Back` and `Pause` scale up, the center slot collapses to zero and the views overlap.
2. **Stat tiles (3-column grid; fixed `72pt` height)**
   - A permanent 3-column grid leaves roughly **100–110pt per tile** after margins and gutters. At AX3, even single words (`Distance`, `Pace`, `Heart Rate`) exceed 110pt and truncate to three letters (`Dis…`, `Pac…`, `Hea…`).
   - A fixed `72pt` height cannot fit a scaled label + scaled live numeral + vertical padding, so the numerals clip off the bottom.
3. **Bottom pill buttons (`Lap` and `Finish Run`; fixed `48pt` capsule)**
   - A 50/50 horizontal split gives each button ~170pt of width. At AX3, `Finish Run` wraps onto 2–3 lines, requiring far more than `48pt` of height and overflowing its fixed container.
   - Using a strict `Capsule` shape compounds the problem: its corner radius is `height / 2`, so as a button grows taller to fit wrapped lines, the rounded ends eat even more horizontal width.

---

### 2. Concrete Adaptive Layout Rules

#### Global rules (apply across the whole screen)
- **Replace all fixed heights with `minHeight` + padding:** Never set `height: 44`, `72`, or `48` on text containers. Use `minHeight` (preserving the iOS `44×44pt` touch floor) plus vertical padding so containers grow naturally as text scales.
- **Bind to semantic text styles:** Use iOS Dynamic Type styles (`.headline`, `.subheadline`, `.title2`, `.body`) and `.monospacedDigit()` on live running metrics so updating numbers don't jitter horizontally. Scale supporting icons moderately with `@ScaledMetric` (or cap icon growth) so icons don't crowd out text.
- **Make the body vertically scrollable:** Wrap the main workout content in a `ScrollView`. When AX3 pushes content past the viewport height, the user can scroll instead of seeing clipped or overlapping views.
- **Reflow at accessibility sizes:** Keep the compact horizontal layout for standard sizes (`xSmall`–`xxxLarge`), and switch to vertical stacks when `dynamicTypeSize.isAccessibilitySize` is true (AX1–AX5) or via `ViewThatFits` when horizontal space runs out.
- **Pin bottom controls with safe-area insets:** Use `.safeAreaInset(edge: .bottom)` so bottom actions stay above the home indicator and visually separated from scrolling content.

---

#### Region 1: Top Header (`Back`, `Tempo Run — 5K`, `Pause`)
- **Default sizes (`≤ xxxLarge`):**
  - Prefer a standard `NavigationStack` / `UINavigationBar` (which preserves the OS left-edge swipe-back gesture and handles system bar sizing + Large Content Viewer automatically).
  - Keep top-bar actions concise: chevron/back on the left, icon or short `Pause` action on the right, each with at least a `44×44pt` hit target and clear `.accessibilityLabel`.
- **Title placement & AX1–AX3+ adaptation:**
  - Do not cram `Tempo Run — 5K` between two bar buttons in a fixed `44pt` row. Put the workout title in a **large-title / header row directly beneath the top bar** (inside the `ScrollView`), with `lineLimit(nil)` and `fixedSize(horizontal: false, vertical: true)` so it wraps cleanly across full width.
  - Keep the top action bar itself `minHeight: 44` with flexible height, and at `isAccessibilitySize` switch `Back` / `Pause` to compact icon buttons (with full `44×44pt` hit targets, `.accessibilityLabel`, and `.accessibilityShowsLargeContentViewer()` so long-press shows the enlarged label) if text buttons would still crowd each other.

---

#### Region 2: Stat Tiles (`Distance`, `Pace`, `Heart Rate`)
- **Default sizes (`≤ xxxLarge`):**
  - Keep the 3-column horizontal grid for fast, glanceable scanning mid-run.
  - Change fixed `height: 72` to `minHeight: 72` with vertical padding (e.g., `12pt`), so intermediate sizes (`xLarge`–`xxxLarge`) expand vertically without clipping numerals.
- **Accessibility sizes (`isAccessibilitySize`, AX1–AX3+):**
  - Reflow the 3-column grid into a **1-column vertical stack** (`VStack` / single-column `LazyVGrid`) inside the `ScrollView`.
  - Give each tile full width, `minHeight: 72`, and stack **label above value** (both with `lineLimit(nil)` and no truncation). Full width (~358pt) easily fits `Heart Rate` and `162 bpm` at AX3 without clipping or ellipsis.
  - Align any inline tile icon to `.firstTextBaseline` beside the label so multi-line labels stay balanced.

---

#### Region 3: Bottom Action Buttons (`Lap` and `Finish Run`)
- **Default sizes (`≤ xxxLarge`):**
  - Keep the two side-by-side buttons anchored in the lower thumb zone via `.safeAreaInset(edge: .bottom)` with `minHeight: 48`, `12pt` horizontal padding, `12pt` vertical padding, and `>=12pt` spacing between buttons.
  - Switch from a strict `Capsule` to a **continuous rounded rectangle** (`RoundedRectangle(cornerRadius: 16, style: .continuous)` or `24pt` max corner radius) so wrapped text at larger sizes doesn't lose horizontal space to oversized curved ends.
- **Accessibility sizes (`isAccessibilitySize`, AX1–AX3+):**
  - Reflow the `HStack` into a **full-width `VStack` (`spacing: 12`)** so each button gets the full screen width and grows vertically as needed (`minHeight: 48`, `lineLimit(nil)`, `multilineTextAlignment(.center)`).
  - Differentiate hierarchy clearly: keep `Lap` (frequent mid-run action) as the primary filled button, and style `Finish Run` distinctly (secondary/destructive, ideally with a confirmation sheet or hold-to-finish guard) to prevent accidental taps while running.
  - **Viewport budget guard on small phones (e.g., iPhone SE at AX3):** If a stacked 2-button sticky footer consumes more than ~30% of the screen height, keep only the primary mid-run action (`Lap`) pinned in `.safeAreaInset(edge: .bottom)` and move `Finish Run` to the bottom of the `ScrollView` so live stats remain readable without excessive scrolling.

---

### 3. Quick SwiftUI Pattern Reference

- **Adaptive grid/button layout:**
  ```swift
  @Environment(\.dynamicTypeSize) private var dynamicTypeSize

  var body: some View {
      let layout = dynamicTypeSize.isAccessibilitySize
          ? AnyLayout(VStackLayout(spacing: 12))
          : AnyLayout(HStackLayout(spacing: 12))

      layout {
          // 3 stat tiles OR Lap / Finish Run buttons
      }
  }
  ```
- **Flexible button container (never clips):**
  ```swift
  Button(action: finishRun) {
      Text("Finish Run")
          .font(.headline)
          .multilineTextAlignment(.center)
          .frame(maxWidth: .infinity, minHeight: 48)
          .padding(.horizontal, 16)
          .padding(.vertical, 12)
  }
  .clipShape(RoundedRectangle(cornerRadius: 16, style: .continuous))
  ```
