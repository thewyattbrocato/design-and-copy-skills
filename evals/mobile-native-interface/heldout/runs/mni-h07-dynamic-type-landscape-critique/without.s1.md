### Root-Cause Diagnosis

At iOS **AX3**, Dynamic Type scales body text from `17pt` to roughly `40pt` (~2.35×). All three bugs stem from the same root cause: **fixed point heights paired with rigid horizontal layouts** that only have enough space at default text sizes.

1. **Top Header (44pt height; title colliding with Back & Pause)**
   - **Fixed height:** `44pt` barely fits a single `17pt` line plus padding; at AX3 the text height alone approaches or exceeds `44pt`, leaving no vertical breathing room.
   - **Overlay/absolute centering:** Centering `'Tempo Run — 5K'` independently of the leading/trailing controls (e.g., a `ZStack` or center-X constraint without leading/trailing inequalities) ignores the expanded widths of `Back` and `Pause`, causing direct overlap.

2. **3-Column Stat Tiles (truncation + clipped numerals at 72pt)**
   - **Insufficient column width:** On a `390pt` iPhone with `16pt` outer margins and `12pt` gutters, each of 3 columns gets only `~111pt`. At AX3, words like `"Distance"` or `"Heart Rate"` are far wider than `111pt`, forcing truncation (`Dis…`, `Pac…`, `Hea…`).
   - **Fixed card height:** Two stacked scaled text lines (label + large numeral) plus internal padding easily exceed `100pt` at AX3. A fixed `72pt` container clips the bottom numerals.

3. **Bottom Pill Buttons (3-line wrapping + spillover outside 48pt capsules)**
   - **50/50 horizontal split:** Splitting the bottom bar gives each button `~170pt`. At AX3, `"Finish Run"` wraps onto 2–3 lines (`~120–140pt` tall).
   - **Fixed height + capsule geometry:** A fixed `48pt` height lets multi-line text overflow outside the background shape. Even if height grows, a strict `Capsule` (`cornerRadius = height / 2`) eats horizontal inset on tall buttons, making wrapping worse.

---

### Concrete Adaptive Layout Rules

Use two mechanisms together:
- **Accessibility breakpoint:** `dynamicTypeSize.isAccessibilitySize` (SwiftUI) / `traitCollection.preferredContentSizeCategory.isAccessibilityCategory` (UIKit) — triggers at **AX1 and above**.
- **Content-driven fallback:** `ViewThatFits` (SwiftUI) or intrinsic-width checks so narrow screens (e.g., iPhone SE) adapt cleanly even at **XXXL** before AX1.

#### Global Rules (Apply Across the Screen)
- **Minimum heights, never fixed heights:** Replace `height == 44 / 72 / 48` with `minHeight: 44 / 72 / 48` so containers hug content as text scales.
- **Scrollable body:** Place the stat section inside a `ScrollView` so vertical growth at AX1–AX3 never crushes the header or bottom actions.
- **No forced single-line clipping:** Default labels to `lineLimit(nil)` (or `2` with graceful wrapping) and `fixedSize(horizontal: false, vertical: true)` inside cards and buttons.
- **Preserve numeral stability:** Apply `.monospacedDigit()` to live metrics (Distance, Pace, Heart Rate) so numbers don't jitter horizontally while running.

---

#### 1. Top Header
- **Default – XXXL (Normal ergonomics):**
  - Keep a single-row bar with **`minHeight: 44`**.
  - Use a real horizontal layout (`HStack` / `UIStackView` or native `NavigationStack` toolbar) rather than a `ZStack` overlay. Give `Back` and `Pause` higher compression-resistance / `layoutPriority(1)` so the title is bounded between them and can never overlap.
- **AX1 – AX3 (and overflow fallback):**
  - **Switch to a 2-row header** (matching iOS Large Title ergonomics):
    - **Row 1:** Leading `Back` and trailing `Pause` controls.
    - **Row 2:** Full-width `'Tempo Run — 5K'` title, left-aligned, wrapping cleanly up to 2 lines.
  - **Compact chrome + Large Content Viewer:** For `Back` and `Pause`, use SF Symbols (`chevron.backward`, `pause.fill`) with clear `accessibilityLabel`s, cap chrome scaling at `.xxxLarge`, and attach `.accessibilityShowsLargeContentViewer` / `UILargeContentViewerInteraction` so long-pressing reveals the enlarged HUD. Let the workout title itself scale freely.

---

#### 2. Stat Tiles (Distance, Pace, Heart Rate)
- **Default – XXXL (Normal ergonomics):**
  - Keep the **3-column grid** (`minHeight: 72`, equal row height across all 3 cards) so all three metrics stay compact above the fold.
- **AX1 – AX3 (Reflow to 1 column):**
  - Switch from a **3-column grid to a 1-column vertical stack** (`LazyVStack` / vertical `UIStackView`), giving every tile full screen width (`~358pt+`).
  - **Internal tile layout:** Use `ViewThatFits(in: .horizontal)`:
    1. **Preferred (compact vertically):** Horizontal key-value row — full label on the leading edge, metric + unit on the trailing edge — so all 3 stats remain visible with minimal scrolling.
    2. **Fallback (at AX3+ or long values):** Stacked vertical layout — full label on top, bold numeral + unit below.
  - **Card sizing:** Use `minHeight: 72` with `12pt` vertical / `16pt` horizontal padding (either fixed or `@ScaledMetric` capped at `24pt` so padding doesn't consume the screen). Never apply `clipsToBounds` / fixed height to text containers.

---

#### 3. Bottom Pill Buttons (`Lap` and `Finish Run`)
- **Default – XXXL (Normal ergonomics):**
  - Keep the **side-by-side equal-width `HStack`** (`minHeight: 48`, `Capsule` shape) for quick one-thumb access.
- **AX1 – AX3 (or when `ViewThatFits` detects wrapping):**
  - **Reflow to a 1-column vertical stack** of full-width buttons so `'Finish Run'` and `'Lap'` stay on 1 line (or at most 2 clean lines at AX5).
  - **Button order:** Stack `Lap` above `Finish Run` (keeping the destructive/end-session action separated from the frequent in-run tap).
  - **Dynamic height & shape:** Replace fixed `48pt` height with `minHeight: 48` and `padding(.vertical, 12)` / `padding(.horizontal, 16)`. Switch the shape from `Capsule` to `RoundedRectangle(cornerRadius: 20, style: .continuous)` at accessibility sizes so multi-line buttons stay rectangular with generous horizontal text width.
  - **Small-viewport safeguard:** On shorter screens (e.g., iPhone SE at AX3), if a pinned bottom stack exceeds ~35% of the viewport height, move the buttons into the main `ScrollView` below the stats (or pin only `Lap` and scroll `Finish Run`) so the runner can still read live metrics without obstruction.

---

### Summary Spec Matrix

| Region | Default – XXXL | AX1 – AX3 (and narrow overflow) | Sizing Rule |
| :--- | :--- | :--- | :--- |
| **Header** | 1-row `HStack` (Back · Title · Pause) | 2-row: controls on row 1, full-width title on row 2; icon chrome + Large Content Viewer | `minHeight: 44`, no overlay centering |
| **Stat Tiles** | 3-column equal-height grid | 1-column full-width stack (`ViewThatFits`: horizontal row → vertical stack) | `minHeight: 72`, `lineLimit(nil)`, scrollable |
| **Bottom Actions** | 2-column side-by-side `Capsule` | 1-column full-width stack, `RoundedRectangle(cornerRadius: 20)` | `minHeight: 48`, vertical padding `12pt`, scrollable if >35% screen height |

### Quick QA Verification Checklist
Test on both a compact screen (**iPhone SE**) and a standard screen (**iPhone 16 / 16 Pro**) at **Default**, **XXXL**, **AX3**, and **AX5**:
- Zero text truncation (`…`) on `Distance`, `Pace`, `Heart Rate`, `Lap`, `Finish Run`, and the workout title.
- Zero overlapping elements in the header or clipping at the bottom of stat cards and buttons.
- Every interactive control maintains at least a `44 × 44pt` hit target.
- Live stats remain readable and scrollable without being trapped behind the bottom action bar.
