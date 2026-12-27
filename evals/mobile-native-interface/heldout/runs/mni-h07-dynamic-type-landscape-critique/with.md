Assuming native iOS (SwiftUI or UIKit) on standard iPhone widths (~375–430pt), all three failures stem from the same root cause: **fixed container heights paired with horizontal layouts that never reflow when Dynamic Type enters accessibility sizes (AX1–AX5).**

Below is the diagnosis for each area and concrete adaptive rules that preserve your compact default-size layout while scaling cleanly through AX3 (and AX5).

---

### 1. Top Header (`Back` · `Tempo Run — 5K` · `Pause`)

**Why it failed**
- A hard-coded `44pt` bar height only fits single-line text at default sizes (~17pt).
- Centering a multi-word title between two horizontal text buttons leaves minimal width once AX3 scales text up ~2×, causing immediate horizontal collision with nowhere to wrap vertically.

**Adaptive layout rules**
- **Drop the fixed height:** Replace `height: 44pt` with a minimum height (`minHeight: 44pt`) plus vertical padding, or use the system `NavigationStack` / `UINavigationBar`.
- **Separate controls from the title at accessibility sizes:**
  - *Default through `xxxLarge`:* Keep the compact single-row bar (`Back` · `Tempo Run — 5K` · `Pause`).
  - *Accessibility sizes (`dynamicTypeSize.isAccessibilitySize` / `isAccessibilityCategory`):* Switch to a two-tier header—keep `Back` and `Pause` on the top utility row (with `>=44×44pt` hit targets; if using icon-only buttons, add clear `accessibilityLabel`s and `.accessibilityShowsLargeContentViewer()`), and place `Tempo Run — 5K` in a full-width, multi-line wrapping title region directly below it (or use `.navigationBarTitleDisplayMode(.large)`).
- **Use semantic text styles:** Bind the title to `.headline` (compact) or `.title2` (below-bar) rather than fixed point sizes, with `lineLimit(nil)` or `lineLimit(2)` and `.fixedSize(horizontal: false, vertical: true)`.

---

### 2. Stat Tiles (`Distance`, `Pace`, `Heart Rate`)

**Why it failed**
- A rigid 3-column grid on a ~390pt viewport leaves ~105–115pt per card after outer margins and inter-card spacing. At AX3, even short labels exceed column width and truncate to 3 characters (`Dis…`, `Pac…`, `Hea…`).
- A fixed `72pt` card height cannot contain both scaled labels and enlarged live numerals, clipping numbers off the bottom edge.

**Adaptive layout rules**
- **Replace fixed `72pt` height with intrinsic sizing:** Use `frame(minHeight: 72)` + vertical padding (`12–16pt`) so cards expand vertically to hug their content at every text size.
- **Reflow columns by Dynamic Type tier:**
  - *Default through `xxxLarge`:* Keep the 3-column grid so runners can scan all three live metrics at a glance without scrolling.
  - *Accessibility sizes (`AX1`–`AX5`):* Reflow to a **1-column vertical stack** (`VStack`) inside a `ScrollView`. Stack the label cleanly above the numeric value (full card width, `lineLimit(nil)`) so `"Heart Rate"` and `"Distance"` never truncate.
- **Format live numerals for stability:** Use semantic styles with monospaced digits (e.g., `.subheadline` for labels, `.title2.monospacedDigit()` for metrics) so ticking numbers don't jitter horizontally during a run. Avoid `minimumScaleFactor` on labels; only use a modest floor (e.g., `0.8`) on oversized numerals if needed.

---

### 3. Bottom Action Bar (`Lap`, `Finish Run`)

**Why it failed**
- Splitting the bottom row into two equal-width pills gives each button ~170pt width minus padding. At AX3, `"Finish Run"` wraps to 3 lines, blowing past the fixed `48pt` capsule height and overflowing its container.

**Adaptive layout rules**
- **Replace fixed `48pt` height with flexible sizing:** Use `frame(minHeight: 48)` (above the `44pt` iOS touch floor) with comfortable internal padding (e.g., `12pt` vertical, `16pt` horizontal) and `multilineTextAlignment(.center)`.
- **Use a continuous rounded rectangle instead of a strict capsule when wrapping:** A `Capsule()` bloats awkwardly on 2-line buttons; use `RoundedRectangle(cornerRadius: 24, style: .continuous)` (or `16–20pt` radius) so single-line buttons still read as pills while multi-line buttons stay well-proportioned.
- **Reflow side-by-side pills into a vertical stack at accessibility sizes:**
  - *Default through `xxxLarge`:* Keep `Lap` and `Finish Run` side by side in the lower thumb zone for quick one-handed reach mid-run, with clear visual hierarchy (e.g., secondary fill for `Lap`, distinct primary/destructive-guarded styling for `Finish Run`).
  - *Accessibility sizes (`AX1`–`AX5`):* Switch to a **full-width `VStack(spacing: 12)`** so both labels fit on 1–2 lines without cramping. Keep `Lap` (frequent in-run action) easily reachable in the lower thumb zone, with clear separation from `Finish Run` to prevent accidental taps.
- **Pin with safe-area insets:** Attach the footer via `.safeAreaInset(edge: .bottom)` (or safe-area bottom padding) so buttons clear the home indicator while the stat tiles above scroll smoothly underneath when vertical space gets tight.

---

### Screen-Level Implementation Rules

| Concern | Rule |
| :--- | :--- |
| **Single reflow trigger** | Branch on `@Environment(\.dynamicTypeSize).isAccessibilitySize` (SwiftUI) or `traitCollection.preferredContentSizeCategory.isAccessibilityCategory` (UIKit). SwiftUI's `AnyLayout` (`HStackLayout` ↔ `VStackLayout`) or `ViewThatFits` keeps transitions clean without duplicating view code. |
| **Vertical scrollability** | Wrap the main body (stat tiles + any secondary run info) in a `ScrollView` so enlarged AX3–AX5 layouts never push content off-screen. |
| **Proportional spacing & icons** | Use `@ScaledMetric` for padding and inline icon sizes, capped at a sensible max so spacing doesn't crowd out text at AX4–AX5. |
| **QA verification matrix** | Check **Default (`Large`)**, **`xxxLarge`** (largest non-accessibility size, where horizontal layouts still apply), **AX3**, and **AX5** on a compact width (375pt) to confirm zero truncation, zero clipping, and `>=44×44pt` hit areas everywhere. |
