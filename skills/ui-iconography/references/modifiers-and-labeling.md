# Modifiers and labeling

Large apps quickly outgrow standalone object icons and run into two classic failure modes: inventing dozens of inconsistent composite pictures, or stripping text labels off specialized actions until users hover every button to guess what it does.

## Compositional modifier grammar

When a system combines a set of base objects (bookmark, calendar, message, pin, chart, layer) with recurring actions or states (add, remove, edit, lock, error, off/offline), teach **one predictable visual grammar** instead of drawing ad-hoc combinations:

1. **Keep base objects compact and recognizable.** Give each base object a clean silhouette that stays legible even when one corner is cropped or knocked out.
2. **Assign one fixed badge corner (default: bottom-right).** Place action and state modifiers (`+` add, `−` remove, small padlock, pencil, exclamation/warning) consistently in the bottom-right quadrant of the `24×24` grid (roughly an `8×8` to `9×9` sub-zone as a starting point). Consistent placement lets users scan *what* (base silhouette) and *action/state* (corner badge) independently.
3. **Cut a clear halo / knockout behind every modifier.** Never draw a `+`, padlock, or diagonal slash directly on top of crossing base strokes. Either break the underlying base path with a `1.5px`–`2px` gap around the modifier, or mask/knock out the corner so the badge reads cleanly on any background surface (using path gaps or SVG `<mask>` rather than hardcoding a white background fill that breaks in dark mode).
4. **Use a diagonal slash for antithesis / off / disconnected.** A clean top-left-to-bottom-right diagonal line (with a matching parallel knockout gap on the base shape) works consistently for "off", "muted", "hidden", or "offline" across unrelated base icons.
5. **Hard complexity ceiling: one base + at most one modifier.** Never stack two modifiers on one icon (such as "locked + syncing + error").
6. **Know when NOT to bake modifiers into SVGs:**
   - If the icon already sits inside a labeled button ("Create workspace", "Archive project"), use either a plain `+` / archive action icon or the bare base icon—do not double-encode both in a cramped composite glyph.
   - For live, changing states (syncing spinner, unread count, warning dot), render a separate UI indicator or status pill beside the bare icon instead of baking every state into static SVGs.
   - Move infrequent secondary actions into a labeled overflow menu rather than minting dozens of custom toolbar icons.

## Bare-icon vs visible-label threshold

An icon without a text label is a memory test. Pass that test only when convention is already universal.

- **Safe to keep bare (with `aria-label`, fast tooltip + keyboard shortcut, and full hit target):**
  - High-convention utility controls: **Search** (magnifier), **Close** (`×`), **Menu** (hamburger), **Back / Forward**, **Settings** (gear), **Undo / Redo**, **Home**, **Share**, **More** (`⋯`).
  - Universal compact media controls: **Play / Pause**, **Previous / Next**, **Volume / Mute**, **Fullscreen**—adding text labels underneath a compact media bar clutters it without helping recognition.
  - High-frequency, repetitive canvas toolbars where users work daily *and* hover tooltips appear immediately.
- **Must carry a visible text label:**
  - Any domain-specific, technical, or abstract command (chemical formulas, legal clauses, accounting audits, multi-word product features).
  - Peer navigation items whose meanings sit close together (for example, distinguishing "Bookings", "History", and "Saved Places" in a bottom bar or sidebar).
  - Infrequent or destructive actions where a wrong guess costs work.
- **If horizontal space is tight:** group secondary commands into a labeled dropdown or overflow menu instead of deleting labels to squeeze 10 bare mystery icons onto one bar.

## Fast 5-person comprehension check

Before shipping any custom unlabeled icon (or choosing between candidate metaphors):

1. Recruit roughly **5 people** from the target audience who have not seen the icon drafts.
2. **Free-naming test:** show each candidate icon alone at actual size (`24px`) without labels and ask, *"What do you think clicking this does?"*
3. **Matching test (in context):** show the full toolbar strip of candidate icons alongside the list of real task names and ask participants to match each task to an icon, watching for hesitation or swaps between neighbors.
4. **Decision rule:** keep the visible text label unless recognition is near-unanimous without hints (and never invent or quote pass percentages you did not actually measure).
