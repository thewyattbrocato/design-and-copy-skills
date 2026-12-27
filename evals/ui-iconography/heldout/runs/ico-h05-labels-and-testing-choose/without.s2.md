Engineering’s instinct is right for half the toolbar and risky for the other half. Icon-only works when a symbol is a universal convention; for specialized structural engineering concepts, stripping labels turns a toolbar into a guessing game and slows down both new and returning users.

---

### 1. Safe to go icon-only (Universal conventions)
These five have near-universal cross-platform recognition when paired with standard glyphs:
1. **Search** (magnifying glass)
2. **Undo** (curved left arrow)
3. **Redo** (curved right arrow)
4. **Settings** (gear / sliders)
5. **Close** (`×`)

---

### 2. Must keep visible text labels (Custom domain concepts)
These five have **no universal icon standard** and represent distinct, high-precision engineering actions that look nearly identical as 16–24px line art:
6. **Shear Moment Diagram**
7. **Load Path Trace**
8. **Section Modulus**
9. **Gusset Plate**
10. **Clash Check**

**Why:** At toolbar scale, diagrams, load paths, cross-sections, plates, and collision geometry all collapse into tiny boxes, arrows, and intersecting lines. Forcing users to hover-hunt across five unlabeled icons breaks flow and increases misclicks.

**If horizontal space is genuinely tight**, compromise without hiding meaning:
* **Use concise labels** (e.g., *Shear/Moment*, *Load Path*, *Sec. Modulus*, *Gusset*, *Clash*).
* **Group related tools** under a labeled dropdown/ribbon group (e.g., *Analysis ▾* containing Shear Moment Diagram, Load Path Trace, Section Modulus).
* **Offer an opt-in compact mode** for power users who already know the layout, rather than making icon-only the default.

---

### 3. Minimum accessibility & tooltip floor (for the 5 icon-only controls)
"Icon-only" never means "text-free" under the hood. Every icon-only button still needs:
* **Programmatic accessible name:** `aria-label` (web) or native accessibility label (desktop) matching the visible action (e.g., `"Undo"`, not `"back-arrow-icon"`).
* **Hover + keyboard-focus tooltip:** Must appear on both mouse hover and `Tab` focus (not hover-only), dismiss cleanly on `Esc`, and include the keyboard shortcut when one exists (e.g., `Undo (⌘Z)`).
* **Contrast:** At least **3:1** non-text contrast for the icon stroke and focus indicator against the toolbar background (WCAG 2.1 AA).
* **Target size:** Minimum **24×24 px** (WCAG 2.2 AA), ideally **32×32 px** or larger on desktop for comfortable pointer precision.
* **Visible focus ring:** Clear keyboard focus state distinct from hover/active states.

---

### 4. Quick comprehension check before stripping any custom icon label
If engineering pushes to drop a label on a domain icon later, run a **15-minute unlabelled icon test** first:

1. **Recruit 6–8 structural engineers** (a mix of power users and people who haven’t used Quarry CAD recently).
2. **Show the toolbar static, without labels or tooltips** (in context, not isolated, so you catch confusion between similar icons).
3. **Run two quick prompts:**
   * **Meaning test:** Point to each candidate icon and ask, *"What do you expect to happen if you click this?"*
   * **Findability test:** Give a task (*"Find where you'd inspect beam shear and bending moment"*) and record first-click accuracy and hesitation time.
4. **Apply a strict pass bar:**
   * **≥ 85% accurate functional match** (they don't need the exact product name, just the right concept).
   * **No systematic cross-icon confusion** (e.g., users repeatedly clicking *Load Path* when looking for *Shear Moment*).
   * **Fast first click** (no prolonged scanning/guessing).

If a custom icon fails that bar, **the label stays**—and you have objective data rather than an opinion debate.
