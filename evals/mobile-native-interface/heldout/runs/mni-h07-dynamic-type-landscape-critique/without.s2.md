At **AX3 (`accessibilityExtraLarge`)**, iOS body text scales to roughly **2.35×** its default size (17pt → ~40pt). Every failure QA found stems from the same underlying mistake: **hard-coded dimensions (`44pt`, `72pt`, `48pt`) and rigid horizontal layouts** that assume text stays small and single-line.

Below is a diagnosis of each failure and concrete adaptive rules that preserve your normal-size running ergonomics while scaling cleanly through AX3 (and up to AX5).

---

### 1. Top Header (`Tempo Run — 5K` colliding with Back & Pause)

#### Why it fails
* **Fixed `44pt` height** prevents the bar from expanding vertically when the title scales.
* **Single-row 3-slot layout** forces a centered title to compete horizontally with leading/trailing buttons. At AX3, `Tempo Run — 5K` is wider than the entire screen, so it overlaps the left/right controls.
* **Custom chrome scaling:** If Back/Pause use scaled text labels or un-capped symbols, they grow and squeeze the center slot even further.

#### Adaptive layout rules
1. **Prefer native navigation bar chrome** (`NavigationStack` / `UINavigationBar`) where possible—iOS automatically keeps bar buttons compact and supports the **Large Content Viewer** (long-press to magnify) for accessibility users.
2. **If using a custom header:**
   * Replace `height: 44` with **`minHeight: 44`** (never fix the height).
   * Keep **Back** and **Pause** as icon-only (or compact) buttons with a minimum **`44×44pt`** hit target, **cap their visual scale** at `.xxxLarge` (`.dynamicTypeSize(...DynamicTypeSize.xxxLarge)`), and attach `.accessibilityShowsLargeContentViewer` so AX users can still inspect them comfortably.
   * **Switch from 1-row to 2-row layout** when `dynamicTypeSize.isAccessibilitySize` (AX1–AX5) or via `ViewThatFits`:
     * **Default–XXXL:** `[Back]   Tempo Run — 5K   [Pause]` (single row, centered).
     * **AX1–AX5:** Row 1 holds `[Back]   <spacer>   [Pause]`; Row 2 holds `Tempo Run — 5K` full-width, left-aligned, with unlimited wrapping (`fixedSize(horizontal: false, vertical: true)`).

---

### 2. Three Stat Tiles (Distance, Pace, Heart Rate)

#### Why it fails
* **Locked 3-column grid** splits ~358pt of usable iPhone width (390pt minus 16pt margins) into ~110pt tiles. At AX3, 40pt+ text cannot fit even a 4-letter word in 110pt, causing `"Dis…"`, `"Pac…"`, `"Hea…"`.
* **Fixed `72pt` card height** clips vertically: at AX3, a scaled label + spacing + scaled metric easily requires 120–150pt.
* **No vertical scroll escape hatch:** If the whole screen is pinned to one viewport, cards cannot grow without clipping.

#### Adaptive layout rules
1. **Remove fixed card height:** Replace `height: 72` with **`minHeight: 72`** and intrinsic vertical padding (e.g., `12pt` top/bottom). Wrap the main screen body in a **`ScrollView`** so taller cards never clip off-screen at AX sizes.
2. **Reflow the grid by Dynamic Type tier:**
   * **Default–XXXL:** Keep the **3-column grid** (`HStack` / 3-column `LazyVGrid`) so all three live metrics stay glanceable at a single look while running.
   * **AX1–AX5 (`dynamicTypeSize.isAccessibilitySize`):** Switch to a **1-column vertical stack** (`VStack`) of full-width cards. Inside each card, stack the label above the numeral (`VStack(alignment: .leading, spacing: 4)`), giving both full horizontal width.
3. **Typography rules for live metrics:**
   * Allow stat labels to wrap (`lineLimit(2)` or `nil`) rather than truncating.
   * Apply `.monospacedDigit()` to live values so numbers don't jitter horizontally as pace/distance ticks.
   * **Cap *only* already-large display numerals** if needed (e.g., if a numeral is already 34pt at default, cap it around `.accessibility2` or `.accessibility3` so it stays legible without turning into 90pt+ single digits), while letting semantic labels (`subheadline` / `caption`) scale freely.
4. **Use `@ScaledMetric` selectively:** Scale internal spacing/padding modestly, but keep outer screen horizontal margins fixed at `16pt` so AX text gets maximum line width.

---

### 3. Bottom Pill Buttons (`Lap` and `Finish Run`)

#### Why it fails
* **Side-by-side 50/50 split** leaves ~165pt per button; subtracting capsule end-cap insets leaves ~120pt of text width. `"Finish Run"` wraps to 3 lines at AX3.
* **Fixed `48pt` height** causes multi-line text to spill vertically outside the capsule (or get clipped if `.clipped()` is applied).
* **Capsule geometry breaks on tall buttons:** A `Capsule` sets `cornerRadius = height / 2`. When a button grows to 120pt tall, the rounded ends eat 60pt on each side, squeezing text into an even narrower column and triggering *more* wrapping.

#### Adaptive layout rules
1. **Remove fixed `48pt` height:** Use **`minHeight: 48`** (or `52pt` for mid-run thumb accuracy) with `.padding(.vertical, 12)` and `.padding(.horizontal, 16)` so the button always expands to hug its label.
2. **Reflow from side-by-side to stacked:**
   * **Default–XXXL:** Keep `HStack` (`[ Lap ]  [ Finish Run ]`) for fast two-thumb reach.
   * **AX1–AX5 (or via `ViewThatFits(in: .horizontal)`):** Switch to a full-width **`VStack(spacing: 12)`**. `ViewThatFits` is especially effective here because it automatically stacks the moment either label would wrap—even for longer localizations (e.g., German) at default text size.
3. **Swap `Capsule` for `RoundedRectangle` at AX sizes:**
   * **Default–XXXL:** `Capsule()` (or `RoundedRectangle(cornerRadius: 24, style: .continuous)`).
   * **AX1–AX5:** **`RoundedRectangle(cornerRadius: 16, style: .continuous)`** so taller multi-line buttons don't lose horizontal text space to semicircular end-caps.
4. **Prevent accidental taps & viewport takeover:**
   * Keep `Lap` and `Finish Run` visually distinct (primary vs. destructive/secondary style) with at least `12pt` vertical separation when stacked so a runner doesn't accidentally end a workout.
   * **Unpin the footer at AX sizes:** At default size, pinning the buttons via `.safeAreaInset(edge: .bottom)` is great. At AX3–AX5, two stacked buttons can consume 35–45% of the screen—move them into the bottom of the `ScrollView` (or keep only the primary `Lap` action pinned) so live stats remain readable.

---

### Summary Breakpoint Matrix

| Component | Default – XXXL (Standard) | AX1 – AX5 (Accessibility, incl. AX3) |
| :--- | :--- | :--- |
| **Header** | 1-row (`minHeight: 44`), centered title, side icons | 2-row: icons on top (scale-capped + Large Content Viewer), full-width wrapping title below |
| **Stat Tiles** | 3-column grid, `minHeight: 72`, intrinsic vertical sizing | 1-column `VStack` of full-width cards inside a `ScrollView`, no truncation |
| **Bottom Actions** | 2-column `HStack`, `minHeight: 48`, `Capsule` | Full-width `VStack` (`ViewThatFits`), `minHeight: 48`, `RoundedRectangle(cornerRadius: 16)`, unpinned or scrollable |

---

### Reference SwiftUI Pattern

```swift
@Environment(\.dynamicTypeSize) private var dynamicTypeSize

private var isAX: Bool { dynamicTypeSize.isAccessibilitySize }

var body: some View {
    ScrollView {
        VStack(spacing: 20) {
            // 1. Adaptive Header
            headerView

            // 2. Adaptive Stat Grid -> Stack
            let statsLayout = isAX
                ? AnyLayout(VStackLayout(spacing: 12))
                : AnyLayout(HStackLayout(spacing: 12))

            statsLayout {
                StatTile(title: "Distance", value: "3.42 km")
                StatTile(title: "Pace", value: "4:35 /km")
                StatTile(title: "Heart Rate", value: "164 bpm")
            }

            // 3. Actions scroll with content at AX sizes
            if isAX {
                actionButtons
            }
        }
        .padding(.horizontal, 16)
    }
    .safeAreaInset(edge: .bottom) {
        if !isAX {
            actionButtons
                .padding(.horizontal, 16)
                .padding(.vertical, 8)
                .background(.ultraThinMaterial)
        }
    }
}

private var actionButtons: some View {
    ViewThatFits(in: .horizontal) {
        HStack(spacing: 12) {
            lapButton
            finishButton
        }
        VStack(spacing: 12) {
            lapButton
            finishButton
        }
    }
}
```

**QA tip:** Test at **AX5 (`accessibilityExtraExtraExtraLarge`)** as well as **AX3**, and test with **Pseudolocalization / German** at default size—the `ViewThatFits` + `minHeight` rules above will catch both accessibility and localization overflows automatically.
