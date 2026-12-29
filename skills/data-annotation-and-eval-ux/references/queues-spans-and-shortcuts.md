# Queues, spans and shortcuts

Use this guide when building text-span or entity labeling canvases, organizing large taxonomies, adding inline guidelines, wiring keyboard shortcuts and Undo, or pacing long annotation shifts.

## Large label taxonomies

Dumping 25–50 flat alphabetical classes forces reviewers to re-scan the whole list on every item and invites mis-clicks between lookalike labels.

- **Group into shallow categories** (roughly 4–7 logical families with clear headings, e.g., for a botanical-photo sorter: *Leaf Shape*, *Bark & Stem*, *Flower Color*, *Habitat*, *Condition*). Keep nesting to at most two levels so labels stay scannable in one glance.
- **Add instant type-ahead filtering** so experienced labelers jump straight to a class without scrolling.
- **State single-label vs multi-label explicitly** right in the selector header (radio buttons for mutually exclusive classes, checkboxes or chips when multiple classes apply).
- **Show boundary hints beside easily confused siblings** (for example, one concise phrase explaining where *Wilted* ends and *Dormant* begins).

## Inline guidelines that stay reachable

- **Avoid external-only wiki links and vanishing hover tooltips**: moving away from the screen breaks context and hover tooltips disappear before reviewers can check the target text or keyboard-tab to them.
- **Put concise decision rules inside a collapsible inline drawer or side panel** (defaulting to a calm collapsed toggle when space is tight, or narrow persistent reference on wide screens).
- **Structure guidelines for mid-shift lookup**: quick decision checklist at top, short boundary examples ("Label this / Do not label this") for frequent confusions, and a version stamp so annotators know when a rule changed.

## Overlapping and nested text spans

Semi-transparent background highlights layered directly on top of each other turn two clear colors into an unreadable third tint (e.g., red + blue turning muddy brown/purple), hiding which tags actually apply.

- **Disambiguate overlaps structurally, not by blending fills**:
  - **Stacked underlines or offset horizontal rails** below the text line (each active tag gets its own lane at a distinct vertical offset and color).
  - **Bracketed inline chips or tiny numbered/initialed tag pills** anchored cleanly beside or below the span so labels stay readable even in grayscale.
- **Never rely on color alone**: pair every tag color with a distinct text label, short code, icon shape, or numbered badge (`1`, `2`, `3`, `4`) matching the toolbar.
- **Show active span focus cleanly**: clicking a span or tag pill highlights its exact boundaries and opens quick edit/remove controls without shifting surrounding lines violently.
- **Keep long documents calm**: constrain line measure (`60–75ch` starting point) with generous line height (`1.7–2.0` starting point when stacked span rails sit underneath lines) so underlines never collide with the next line of text.

## Separating operational exits from valid classes

Never use a real taxonomy class such as `Other`, `Misc`, or `None` as a dumping ground for bad data.

- Keep a **visually distinct exit row** separated from the label picker and primary Submit button:
  - `Skip / Unclear` — reviewer lacks confidence or needs another pass.
  - `Corrupted / Blank` — broken text, truncated record, unreadable scan.
  - `Out-of-scope language` — written in a language outside the task's supported scope.
  - `Flag guideline gap` — valid item, missing or conflicting rubric rule.
- Give each exit its own export status code so downstream training pipelines exclude damaged rows instead of teaching the model that broken records mean `Other`.

## Guarded keyboard shortcuts and Undo

Fast single-key shortcuts dramatically cut repetitive strain across long queues — as long as they cannot corrupt data silently.

- **Show compact numbered keycaps (`1`–`4`, etc.) directly on the label buttons** (only on frequent core tags; keep rare actions inside search or pointer controls).
- **Guard every global shortcut listener**:
  - Ignore events when focus is inside `<input>`, `<textarea>`, `<select>`, `[contenteditable]`, or an open modal dialog.
  - Ignore keystrokes during active IME composition (`event.isComposing === true` or legacy `event.keyCode === 229`) and suppress `event.repeat` on submit actions.
  - Pair keyboard hints with a calm status note (e.g., *Shortcuts pause while typing*) and a way to turn bare single-key bindings off when needed.
- **Support pausing mid-record with a draft state** on multi-step or dense span records so partial work is never lost if a reviewer checks a rule or steps away before final submission.
- **Build an immediate Undo buffer on every submission**: show a compact, non-blocking confirmation cue naming the previously saved item (`#63 saved — Undo`) that stays visible long enough to catch a mis-click and restores the exact prior record and tags for editing. Avoid irreversible instant-advance with zero recovery.

## Queue progress and fatigue pacing

- **Display concrete counts, not just a bare percentage** (`64 / 210` alongside an optional subtle progress bar) so reviewers know what remains in the batch.
- **Build gentle pacing cues into long blocks** (e.g., quiet break reminder after a block of 50–75 items as a starting point, without nagging popups or gamified streak pressure that rewards rushing).
- **Never tie bonus badges or countdown timers to raw clicks per minute**, which encourages careless guessing on ambiguous records.
