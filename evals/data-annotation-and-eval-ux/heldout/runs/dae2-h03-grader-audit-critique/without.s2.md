This spec has compounding validity failures that make the current dataset unusable for model comparison or preference training—even before accounting for throughput drag. Below are all 7 findings ranked worst-first by combined harm to **dataset validity** and **throughput**, followed by compounding interactions and immediate steps for existing data.

---

### 1. Unblinded, fixed-side, visually asymmetric layout — **Critical** *(Validity: catastrophic / uncorrectable; Throughput: minor)*
Three distinct confounds are baked into the exact same slot (`Vendor-Alpha` / left / 60% / white / 16px vs. `InHouse-Beta` / right / 40% / tinted / 13px):
- **Exposed brand labels** (`Vendor-Alpha` vs. `InHouse-Beta`) induce expectation, loyalty, or anti-vendor bias.
- **Fixed sides** confound model identity with position/primacy bias and habitual clicking—and because sides never swap, position bias is **mathematically unidentifiable** and cannot be subtracted out post hoc.
- **Visual asymmetry** (width, contrast, font size) makes the left card look primary and authoritative, improves readability, and changes line-wrapping/perceived verbosity.

**Concrete fixes**
- **Blind labels:** Display neutral `Response A` / `Response B` only; keep the true model mapping server-side (or out of visible DOM/accessibility text) in evaluation metadata.
- **Counterbalanced randomization:** Randomize left/right 50/50 per `(record_id, reviewer_id)` pair so overlap/consensus items swap sides across reviewers. Persist the assignment per review session so a page refresh doesn't flip cards mid-task.
- **Identical presentation:** Equal 50/50 grid (`1fr 1fr`), identical background, borders, padding, typography (e.g., matching font family, 15px size, line-height), and identical Markdown/code rendering so parser differences don't leak identity.
- **Monitoring:** Continuously track left-vs-right win rates overall and per reviewer (should stay near 50% within normal binomial variance) and verify model win rates are invariant by slot.

---

### 2. Unguarded global single-key bindings (`a`, `b`, `n`) — **Critical** *(Validity: catastrophic; Throughput: severe)*
Binding bare `a`, `b`, and `n` directly on `document` collides with normal English typing inside the **mandatory 35-word justification box** (`a` and `n` appear in virtually every sentence; `b` in most).
- Without a focus guard, typing normal prose either silently overwrites the selected label (`a`/`b` flipping to whichever fired last) or fires `n` mid-sentence (the spec doesn't say whether `n` maps to Next/Skip/Save, but any navigation/submission action corrupts flow or discards work). If handlers call `preventDefault()`, reviewers literally cannot type `a`, `b`, or `n` at all.
- Without an IME composition guard, CJK/dead-key/accent candidate selection fires hotkeys mid-keystroke.

**Concrete fixes**
- **Guard the listener:** Return immediately when:
  - `event.isComposing || event.keyCode === 229` (active IME composition),
  - `event.metaKey || event.ctrlKey || event.altKey` (don't hijack OS/browser shortcuts like `Cmd+A` / `Ctrl+N`),
  - `event.repeat` (held key),
  - `event.target` (or `document.activeElement`) is editable: `closest('input, textarea, select, [contenteditable="true"], [role="textbox"]')`.
- **Replace bare letters for submission/navigation:** Use `1` / `2` or `[` / `]` for A/B (still guarded), require `Cmd/Ctrl+Enter` for Save & Next, display keycaps inline, and include a shortcut-disable toggle.
- **Regression test:** Add an automated test that types a sentence containing `a`, `b`, `n` and dispatches a `compositionstart` → `keydown` (`isComposing: true`) → `compositionend` sequence inside the justification box, asserting neither selection nor active record changes.

---

### 3. Bare 1-to-7 radio row with no anchors, tie, both-bad, or unrateable exit — **Critical / High** *(Validity: severe; Throughput: moderate–high)*
- **No tier descriptions or polarity labels:** Reviewers invent incompatible meanings (e.g., whether `4` is a tie, how `2` differs from `3`, or even which end maps to which card), collapsing inter-rater reliability (weighted κ / Krippendorff's α).
- **No tie option:** Forces fake winners on equivalent responses, funneling uncertainty straight into the biases from #1.
- **No "both unacceptable" option:** Dangerous in a tax assistant—if both answers hallucinate a rule, cite the wrong tax year, or give non-compliant guidance, forced preference turns a wrong tax answer into a *positive* training label.
- **No exit for garbled/incomplete prompts:** Forces fabricated ratings and wastes time writing 35 words justifying a rating on broken input.

**Concrete fixes**
- **Anchored comparative scale tied to card labels** (consider simplifying to 5 points if reviewers struggle to separate "better" from "much better"):
  - `1` A much better · `2` A better · `3` A slightly better · `4` Tie (roughly equal) · `5` B slightly better · `6` B better · `7` B much better, with concise 1-line inline criteria per tier.
- **Separate mutually exclusive dispositions** (kept visually distinct from the A-vs-B row):
  - **Tie / Both acceptable** vs. **Both unacceptable** (never merge these), plus quick defect tags (*Incorrect tax rule/calc*, *Wrong tax year/jurisdiction*, *Hallucinated citation*, *Unsafe/non-compliant*, *Missed question*).
  - **Cannot rate / Skip** with a 1-click reason (*Garbled/truncated prompt*, *Missing context*, *Out of scope*, *Rendering error*, *Escalate to tax SME*). Route skipped items to a triage queue and exclude them from preference training.
- **Per-response critical-error flag:** Let reviewers mark a factual/tax-law error independently of writing quality so "more polished but legally wrong" responses can be filtered out.

---

### 4. Mandatory 35-word justification on every record — **High** *(Throughput: catastrophic; Validity: moderate–high)*
- **Massive throughput tax:** `35 words × 220 records = 7,700+ words per shift`, easily adding 2–4+ hours of typing per shift.
- **Goodhart's Law / rationale corruption:** On obvious winners and forced ties, reviewers pad with copy-paste templates and filler prose, turning justifications into noisy boilerplate and incentivizing rushed ratings just to clear the gate.
- **Compounding load:** Forces constant typing into the unguarded textarea (#2) and sharply accelerates fatigue (#6).

**Concrete fixes**
- **Risk- and ambiguity-based requirements** instead of a blanket 35-word floor:
  - *Obvious winners (no defect flags)*: 1-click structured reason tags (e.g., *Accuracy*, *Completeness*, *Tax year/jurisdiction*, *Citation*, *Clarity*, *Safety*), free text optional.
  - *Required brief note (~1 sentence / 8–15 words + tag)* only when high-signal: **close/slight preferences**, **Both unacceptable**, **critical factual/tax-error flags**, or **SME escalations**.
  - *Random audit sample (10–15% of items)*: request a short rationale to maintain calibration and collect genuine explanatory data without taxing 100% of records.
- **Explain disabled Save inline:** State what's missing (e.g., *"Select a preference or disposition"*) rather than enforcing a blind word quota, and monitor near-duplicate justification text as a QA signal rather than rewarding raw length.

---

### 5. Instant Save with no Undo and no grace window — **High** *(Validity: high irreversible noise; Throughput: moderate)*
- Every misclick, double-click, misfired key (#2), or immediate realization (*"Wait, that limit applies to a different tax year"*) permanently locks in a bad label.
- Without self-serve recovery, reviewers either silently accept corrupt labels or interrupt engineers/ops to patch database rows.

**Concrete fixes**
- **Non-blocking Undo grace window (5–10s):** Advance smoothly to keep flow fast, show a toast (`"Saved — Response B better [Undo · Z]"`), and delay final commit (or append a revision) until the window expires.
- **Step-back edit queue:** Allow reviewing and amending at least the last 3–5 submitted records via a `Previous` control / recent-items drawer.
- **Append-only revision log:** Never overwrite silently; store `original_rating`, `amended_rating`, `amended_at`, and `revision_reason`. Track Undo rate as a UX/fatigue signal.
- **Double-click debounce:** Briefly disable Save (300–500 ms) on record transition so double-clicking cannot immediately submit the next item.

---

### 6. 220-record shifts with no progress indicator or break reminder — **Medium-High** *(Validity: broad late-shift drift; Throughput: high slowdown & burnout)*
- Blind marathon shifts trigger **vigilance decrement**, decision fatigue, and late-shift satisficing (falling back on superficial cues like length or left-card preference).
- No progress visibility feels endless, hurts morale/retention, and prevents pacing. Even after removing the 35-word gate, 220 tax-verification items in a single shift likely exceeds sustained accuracy capacity.

**Concrete fixes**
- **Progress + micro-batches:** Show overall count (`42 / 220`) grouped into 25–30 record batches (`Batch 2 of 8`) with rolling-median ETA. Avoid speed leaderboards, which reward rushing.
- **Scheduled break prompts & auto-saved drafts:** Prompt a 5–10 min break every 25–30 records or 45–50 minutes (plus a longer midpoint break) without losing draft state.
- **Calibrate shift quota empirically:** After fixing #2 and #4, measure actual median seconds/record *including tax lookups*, then cap shifts to realistic net focus capacity (e.g., 5–6 hours total including breaks).
- **Measure fatigue effects:** Log `shift_position_index` and `elapsed_shift_minutes`; compare accuracy/agreement and dwell time across shift quartiles and lower the cap wherever quality drops.

---

### 7. Policy examples buried on an external Notion wiki — **Medium-High** *(Validity: edge-case divergence & rubric drift; Throughput: moderate)*
- Out-of-sight rules mean reviewers guess on nuanced tax edge cases (federal vs. state scope, outdated vs. current rules, partial correctness, citation accuracy) rather than tab-switching mid-flow.
- A live Notion page creates **unversioned rubric drift**: later edits silently change annotation rules with no link between a label and the policy revision active when it was scored.

**Concrete fixes**
- **In-app collapsible rubric drawer:** Place a toggleable quick-reference panel (accessible via button or properly guarded `?` key) beside the controls with concise decision rules and 3–5 worked Redwood Tax Assist examples (*clear win*, *tie*, *both-bad tax error*, *garbled prompt*).
- **Inline micro-copy:** One-line tooltips on rating tiers and defect tags so common rules never require leaving the page.
- **Versioned rubric snapshots:** Keep the rubric in repo/config, stamp `rubric_version` on every record, treat Notion as editorial drafting only, and show a brief *"Rubric updated — key changes"* banner on version bumps.

---

### Compounding interactions to keep in mind
- **`#1 + #3`:** With no tie option, every genuinely equal pair falls back onto the fixed left, bright, 16px `Vendor-Alpha` card.
- **`#2 + #4 + #5`:** Forced 35-word typing maximizes hits on `a`, `b`, and `n`; no focus/IME guard corrupts selection or navigation; no Undo makes those corruptions permanent.
- **`#4 + #5 + #6`:** 7,700+ words across an unpaced 220-record shift drives exhaustion, compounding misclicks (#5) and boilerplate/rushed labels (#4).

### Recommended immediate actions (existing data & new telemetry)
1. **Quarantine the current dataset — do not train or run model selection on it.** Because blinding, side, and styling were completely confounded, statistical reweighting cannot recover true model preference.
2. **Run quick sanity diagnostics** on existing records to quantify damage before re-labeling: (a) win-rate skew vs. length, (b) correlation between final label and last `a`/`b` character typed in the justification (#2), (c) duplicate/near-duplicate justification rate (#4), and (d) dwell-time/label drift from early to late shift records (#6).
3. **Add baseline QA controls in v2:** Persist `slot_mapping`, `rubric_version`, `dwell_ms`, `shift_position_index`, `undo_count`, and `defect_tags` on every record; seed **5–10% blinded overlap items** (side-swapped across reviewers for Krippendorff's α and position-bias checks) plus **known-bad tax canary items** to catch fatigue or rubber-stamping.
