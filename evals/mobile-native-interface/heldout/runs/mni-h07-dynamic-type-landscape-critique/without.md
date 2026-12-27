At **AX3 (Accessibility Extra Large)**, iOS scales `Body` from **17pt to ~40pt (~2.35×)** and smaller styles like `Caption` even more aggressively (**12pt to ~34pt, ~2.8×**)—while a standard iPhone’s logical width stays fixed at **375–393pt**. Every bug QA filed comes from the same two anti-patterns: **hardcoded heights** and **rigid horizontal layouts** that assume text stays small.

---

### 1. Top Header (`Back` | `Tempo Run — 5K` | `Pause`)

#### Why it failed
* **Fixed 44pt height:** At AX3, a single line of headline text is ~40pt tall before line spacing or padding, so it immediately overflows a 44pt container.
* **Three-slot horizontal crowding:** A centered title in an `HStack` (or `ZStack` overlay) competes with left/right buttons for ~343–361pt of width. At AX3, `"Tempo Run — 5K"` is far wider than the center slot and collides with both buttons.

#### Adaptive layout rules
* **Default through XXXL (keep current ergonomics):**
  * Use `minHeight: 44` instead of `height: 44`, with vertical padding so the bar grows if needed.
  * Keep Back and Pause as **icon-only controls** (44×44pt minimum hit targets) with clear `accessibilityLabel`s, and attach Apple’s **Large Content Viewer** (`.accessibilityShowsLargeContentViewer`) so AX users can long-press icons for a HUD preview—this is Apple’s HIG pattern for persistent nav chrome.
* **AX1–AX5 (`dynamicTypeSize.isAccessibilitySize`):**
  * **Split into two rows:** Put `Back` and `Pause` on the top utility row (`HStack` with `Spacer()`), and drop the title (`Tempo Run — 5K`) onto a full-width row directly beneath it.
  * Allow the title to wrap (`lineLimit(2)` or unlimited) with `fixedSize(horizontal: false, vertical: true)` and left-aligned text so it reads cleanly without colliding with buttons.
  * *(Alternative if using native `NavigationStack`)*: Use a large navigation title (`.navigationBarTitleDisplayMode(.large)`) with toolbar buttons; iOS handles the two-row split and scrolling collapse automatically.

---

### 2. Three Stat Tiles (`Distance`, `Pace`, `Heart Rate`)

#### Why it failed
* **3-column width starvation:** On a 393pt screen with 16pt margins and 8–12pt gutters, each tile gets ~110pt total width (~86pt inside padding). At AX3, 34pt+ labels only fit 3–4 characters (`Dis…`, `Pac…`, `Hea…`).
* **Fixed 72pt height:** A 34pt label + 40pt+ numeral + vertical padding easily requires **110–130pt+**, clipping the numerals off the bottom.

#### Adaptive layout rules
* **Never hardcode card height:** Replace `frame(height: 72)` with `frame(minHeight: 72)` and content-driven padding (e.g., 12–16pt vertical padding).
* **Reflow columns by size category:**
  * **Default – XXXL:** Keep the **3-column grid** (`LazyVGrid` / `HStack`) so all three metrics stay glanceable at a single look while running.
  * **AX1 – AX5 (`isAccessibilitySize`):** Switch to a **single-column vertical stack** (`VStack`) where each stat tile spans the full width (~361pt).
    * Inside each full-width card, stack **label over value** (left-aligned) so long labels like `"Heart Rate"` and multi-digit values like `"168 bpm"` or `"5:12 /km"` have full width and never truncate.
* **Typography & live-update details:**
  * Apply `.monospacedDigit()` (tabular numerals) to Distance, Pace, and Heart Rate so numbers don’t jitter horizontally every second.
  * Allow labels to wrap (`lineLimit(2)`) rather than truncating with ellipses; avoid `minimumScaleFactor` below `0.85` on primary workout telemetry so AX3 users actually get the large text they asked for.
* **Make the stat region scrollable:** Wrap the body content in a `ScrollView` so stacked AX3 tiles never clip off the bottom of the screen.

---

### 3. Bottom Action Buttons (`Lap` and `Finish Run`)

#### Why it failed
* **50/50 split width:** Two side-by-side buttons each get ~165pt (~133pt inside horizontal padding). At AX3, `"Finish Run"` wraps across 2–3 lines (~120–140pt tall).
* **Fixed 48pt capsule height:** The wrapped text overflows the 48pt frame, and even if the frame grew, a `Capsule` (`cornerRadius = height / 2`) turns into a bloated oval/circle when tall.

#### Adaptive layout rules
* **Never hardcode button height:** Use `frame(maxWidth: .infinity, minHeight: 48)` with internal padding (`padding(.vertical, 12)`, `padding(.horizontal, 16)`) so buttons expand vertically to hug their text.
* **Reflow from side-by-side to stacked:**
  * Use **`ViewThatFits(in: .horizontal)`** (preferred, because it also handles localization like German/French) or `dynamicTypeSize.isAccessibilitySize`:
    * **Fits on 1 line side-by-side (Default – XXXL):** Keep the **2-column `HStack`** (`Lap` | `Finish Run`).
    * **Doesn’t fit / AX1–AX5:** Switch to a **full-width `VStack`**, with the more frequent in-run action (`Lap`) placed closest to the thumb (bottom) or visually differentiated from the destructive/terminal action (`Finish Run`).
* **Switch shape when tall:** Use `Capsule()` at normal sizes, or use `RoundedRectangle(cornerRadius: 16, style: .continuous)` across all sizes (or at AX sizes) so multiline buttons stay clean and don’t lose horizontal text room to giant semicircular endcaps.
* **Text wrapping:** Allow `multilineTextAlignment(.center)` and `lineLimit(2)` with `fixedSize(horizontal: false, vertical: true)` so labels never clip or spill outside their background.

---

### 4. Screen-Level Rules to Preserve Normal-Size Ergonomics

1. **Gate structural changes cleanly:** Using `dynamicTypeSize.isAccessibilitySize` (which flips at **AX1**) or `ViewThatFits` guarantees **zero visual change from Default through XXXL**—your default iPhone layout stays identical.
2. **Prevent footer takeover at AX3+:**
   * At normal sizes, pin the bottom buttons with `.safeAreaInset(edge: .bottom)` so they stay thumb-accessible over the scroll view.
   * At **AX3–AX5**, two stacked large-text buttons can consume 30–40% of an iPhone’s height. Either keep only the primary action pinned and move the secondary action into the scroll view, or let the entire button stack scroll at the bottom of the `ScrollView` so the runner still has room to read live stats.
3. **Never cap core workout telemetry:** It is acceptable (per Apple HIG) to cap *chrome* (like nav bar icons with Large Content Viewer), but **do not** apply `.dynamicTypeSize(... .xxxLarge)` to Distance, Pace, Heart Rate, or action button labels.
4. **QA verification matrix:** Test on a compact width (**375pt**, e.g., iPhone SE / mini) and standard width (**393pt**) at **Default (L)**, **XXXL** (largest non-AX size), **AX1** (reflow threshold), **AX3**, and **AX5**—plus longest realistic values (`"100.00 km"`, `"12:59 /km"`, `"198 bpm"`, and a long workout title).
