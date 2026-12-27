*Assuming native iOS (SwiftUI or UIKit) targeting standard 375–390pt iPhone widths, with `dynamicTypeSize.isAccessibilitySize` (UIKit: `traitCollection.preferredContentSizeCategory.isAccessibilityCategory`) as the layout reflow threshold.*

Every bug comes from the same root cause: **fixed container heights paired with rigid horizontal layouts** that only have enough width/height budget at default Dynamic Type (`Large`, ~17pt body). At AX3, system text scales roughly 2.5×–3×, so horizontal rows starve for width and fixed heights clip multi-line text.

Below is the diagnosis and concrete adaptive rules for each region, keeping the compact layout intact from default size through `xxxLarge`.

---

### 1. Top Header (`Back` | `Tempo Run — 5K` | `Pause`)

**Why it failed**
- A fixed `44pt` bar height leaves zero vertical headroom once AX3 text alone approaches or exceeds 44pt.
- Centering a 14-character title between two text-labeled buttons splits ~390pt three ways; at AX3, the three strings expand horizontally into each other.

**Adaptive layout rules**
- **Remove fixed height:** Replace `height == 44` with `minHeight >= 44` plus vertical padding, inset below the top safe area (status bar / Dynamic Island).
- **Move the title out of the crowded row at AX sizes:**
  - *Default–`xxxLarge`:* Keep the compact single-row bar with centered title.
  - *AX1–AX5 (`isAccessibilitySize`):* Promote `Tempo Run — 5K` into a full-width, multi-line header region below the top action row (native `.navigationBarTitleDisplayMode(.large)` or a wrapping `Text` block below the toolbar) so it wraps cleanly onto 2 lines without touching buttons.
- **Keep top-bar controls icon-first with full hit targets:** Use the native back button (preserving iOS interactive edge-swipe back) and an icon-only `Pause` button (`pause.fill`) with a `>=44×44pt` hit area, an explicit accessibility label (`"Pause run"`), and Large Content Viewer support (`.accessibilityShowsLargeContentViewer()` / `UILargeContentViewerInteraction`) so long-pressing shows an enlarged HUD.

---

### 2. Three Side-by-Side Stat Tiles (`Distance`, `Pace`, `Heart Rate`)

**Why it failed**
- A rigid 3-column grid gives each tile ~105–115pt of width on a 390pt iPhone. At AX3, labels like `Distance` and `Heart Rate` cannot fit in ~100pt and truncate to 3 characters (`Dis…`, `Pac…`, `Hea…`).
- Fixed `72pt` card height cannot contain a scaled label + scaled numeral + vertical padding, clipping the bottom of the numerals.

**Adaptive layout rules**
- **Reflow 3 columns → 1 column at accessibility sizes:**
  - *Default–`xxxLarge`:* Keep the 3-column horizontal grid for at-a-glance scanning.
  - *AX1–AX5:* Switch to a **1-column vertical stack** (`VStack` or single-column `LazyVGrid` / vertical `UIStackView`) so every tile gets full screen width.
- **Use intrinsic height, never fixed `72pt`:** Replace `frame(height: 72)` with `frame(minHeight: 72)` plus padding (`12–16pt` vertical and horizontal). Allow labels to wrap (`lineLimit(nil)` / `numberOfLines = 0`) instead of truncating.
- **Use semantic text styles + tabular numerals:** Bind labels to `.subheadline` (or `.caption`) and values to `.title2` / `.title` with `.monospacedDigit()` so live pace/distance updates don't jitter horizontally. If a wide metric (e.g., `1:04:22`) still risks wrapping on 375pt screens at AX5, allow `minimumScaleFactor(0.8)` on the numeral only—never on the label.
- **Put the stat region inside a `ScrollView`:** Stacked AX3 cards will exceed viewport height; vertical scrolling prevents bottom clipping.

---

### 3. Bottom Action Buttons (`Lap` and `Finish Run`)

**Why it failed**
- Splitting the bottom row 50/50 leaves ~165pt per pill minus horizontal capsule padding. At AX3, `Finish Run` wraps to 3 lines and exceeds `48pt` in height.
- A fixed `48pt` height clips or overflows the wrapped label, and a true `Capsule()` shape scales its corner radius to `height / 2`, wasting even more horizontal space when a button grows tall.

**Adaptive layout rules**
- **Reflow horizontal pair → vertical stack at accessibility sizes:**
  - *Default–`xxxLarge`:* Keep `Lap` and `Finish Run` side-by-side in the bottom thumb zone.
  - *AX1–AX5:* Stack them vertically as full-width buttons (`VStack(spacing: 12)`), keeping clear visual separation between the frequent action (`Lap`) and the session-ending action (`Finish Run`) to avoid accidental taps while running.
  - *Tip for borderline sizes:* Wrap the pair in SwiftUI's `ViewThatFits(in: .horizontal)` (horizontal `HStack` first, vertical `VStack` fallback) so narrow devices (375pt) or longer localized strings also stack gracefully before AX1.
- **Use `minHeight: 48` + padding and a bounded corner radius:** Replace `frame(height: 48)` with `frame(minHeight: 48)` and `12–14pt` vertical / `16–20pt` horizontal padding. Prefer `RoundedRectangle(cornerRadius: 16, style: .continuous)` (or `.buttonStyle(.borderedProminent)` with `.controlSize(.large)`) over `Capsule()` at AX sizes so multi-line buttons stay compact horizontally.
- **Prevent the footer from swallowing the viewport:**
  - *Default–`xxxLarge`:* Pin the single-row action bar above the home indicator with `.safeAreaInset(edge: .bottom)` (UIKit: `safeAreaLayoutGuide.bottomAnchor`).
  - *AX1–AX5:* A stacked 2-button pinned footer can consume 35–45% of the screen. Either let the action buttons live at the bottom of the main `ScrollView` (with bottom safe-area padding) or pin only the single primary live action (`Lap`) while `Finish Run` scrolls below the stats.

---

### Quick Summary Matrix

| Region | Default – `xxxLarge` | AX1 – AX5 (`isAccessibilitySize`) |
|---|---|---|
| **Header** | Single row (`minHeight: 44`), centered title, Back + Pause | Top row holds icon-backed Back + Pause (`>=44×44pt`, Large Content Viewer); title wraps full-width below |
| **Stat Tiles** | 3-column grid, `minHeight: 72`, intrinsic height | 1-column vertical stack inside `ScrollView`, full width, wrapping labels, `monospacedDigit()` |
| **Bottom Actions** | Side-by-side pills (`minHeight: 48`), pinned via `.safeAreaInset` | Full-width `VStack` (`minHeight: 48`, bounded corner radius); scroll with content or pin only primary action |

**QA verification points:** Test at `Large` (default), `xxxLarge` (pre-reflow stress test), `AX1` (reflow boundary), `AX3` (QA target), and `AX5` on both 375pt and 390pt widths.
