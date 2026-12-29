**Bottom line:** Quarantine the existing dataset. Do **not** use its win rates for model selection or RLHF/DPO training. Because model identity, left/right position, width, background, and font size are 100% collinear, post-hoc debiasing cannot rescue already-collected labels. Fix the P0 items below before collecting another judgment.

Three compounding loops are driving the skew and noise:
1. **Confounded presentation:** Every visual advantage points to `Frontier-v4` on every item.
2. **Triple-fault corruption loop:** Forced 40-word typing × unguarded global keys (`1`, `2`, `s`, `r`) × immediate irreversible Submit turns ordinary prose keystrokes into permanent mis-grades.
3. **Forced-winner pipeline:** Missing `Tie` / `Both Bad` / `Skip` turns equivalent responses, dual policy failures, and corrupted prompts into fake directional wins.

---

### Ranked Audit Summary (Worst-First)

| Rank | Issue | Severity | Validity Harm | Throughput Harm | Primary Fix |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | Unblinded, asymmetric, fixed-order cards | **P0 — Critical** | **Total** (100% confounded, unrecoverable) | Low | Blind labels (`A`/`B`), randomize order per item, enforce identical cards & type |
| **2** | Global unguarded single-key shortcuts (`1`, `2`, `s`, `r`) | **P0 — Critical** | **Severe** (silent live corruption on nearly every item) | **Severe** (misfires, rework, external-editor workarounds) | Scope listener away from editable elements, modifiers, IME, and key repeat |
| **3** | Bare 1–10 slider; no anchors, `Tie`, `Both Bad`, or `Skip` | **P0 — Critical** | **Severe** (even scale has no center; forced fake winners & low κ) | High (paralysis on ungradable items + slider friction) | Replace with anchored 5-point buttons + explicit `Both Bad` and `Skip` |
| **4** | Mandatory 40-word rationale on every item | **P1 — High** | High (filler/boilerplate noise, fatigue satisficing) | **Severe** (10,000+ words per 250-item block) | Conditional rationale (required only for `Both Bad`, flags, `Skip`, or audits) + optional quick tags |
| **5** | Immediate Submit with no Undo or grace period | **P1 — High** | High (locks in misclicks & caught factual mistakes permanently) | Moderate (hesitation/anxiety on borderline items) | Add 5–10s Undo toast + Back to recent items with revision logging |
| **6** | Rubric buried in Confluence (`View full guide`) | **P2 — Medium–High** | Medium–High (criterion drift, unversioned mid-eval edits) | Medium (tab-switching & ambiguity pauses) | Pin concise, versioned rubric inline beside the prompt; log `rubric_version` |
| **7** | No counter or break indicator in 250-item blocks | **P2 — Medium** | Medium (progressive fatigue & late-block satisficing) | Medium (open-ended dread, drop-offs) | Split into 5×50 (or 10×25) batches with progress count & rest checkpoints |

---

### Detailed Findings & Concrete Fixes

#### 1. Unblinded, Asymmetric, Fixed-Order Cards (P0)
- **What’s broken:** Five separate biases all favor the exact same model on 100% of items:
  1. **Label bias:** `Frontier-v4` vs. `Our-Model-v2` triggers prestige deference or internal loyalty/motivated reasoning.
  2. **Position bias:** Never swapping left/right completely confounds reading-order primacy with model quality.
  3. **Width asymmetry (`56%` vs. `44%`):** The right response wraps taller and denser, looking clumsier and harder to scan.
  4. **Surface bias (white vs. tinted):** White reads as canonical/primary; tinted reads as secondary, draft, or fallback.
  5. **Font-size asymmetry (`15px` vs. `13.5px`):** ~11% larger type (~23% larger glyph area) creates a processing-fluency advantage for `Frontier-v4` and reading fatigue on `Our-Model-v2`.
- **Concrete fixes:**
  - **Strict blinding:** Render neutral labels (`Response A` / `Response B`). Keep the model mapping server-side only, revealed *after* submission (or never to annotators).
  - **Per-item randomization:** Coin-flip left/right placement independently per `(prompt, reviewer)` pair. Persist `left_model_id`, `right_model_id`, and `display_seed` in the judgment record.
  - **Visual parity:** Use an exact `grid-template-columns: 1fr 1fr` split (stack vertically on narrow screens), identical background surface, border, padding, line height, and font size (`15px` on both). Use the same Markdown/list renderer on both cards.
  - **Tie-breaker check:** Reserve 5–10% of items as silent flipped duplicates (same pair shown later with A/B swapped) to measure real position bias and self-consistency.

#### 2. Global Unguarded Single-Key Shortcuts (P0)
- **What’s broken:** Listening globally for `1`, `2`, `s`, and `r` on `window` without focus guards hijacks ordinary English prose (`s` and `r` appear in nearly every sentence; `1`/`2` appear in fees, counts, and steps). Whatever `s` and `r` map to (the spec doesn't state their exact bindings—e.g., Submit/Skip, Reset/Reject), typing a single rationale mutates ratings, triggers state transitions, or submits half-finished items. Reviewers quickly learn to draft in Notepad and paste, destroying throughput.
- **Concrete fixes:**
  - Guard all single-key handlers against editable elements, modifier keys (`Cmd`/`Ctrl`/`Alt` so `Cmd+R` and `Ctrl+S` keep working), IME composition, and key-repeat spam.
  - Require a modifier (`Cmd/Ctrl+Enter`) for **Submit**, and avoid single-letter destructive/advancing keys (`s`, `r`) altogether. Keep `1`/`2` strictly for verdict selection when focus is outside inputs.

```js
window.addEventListener('keydown', (e) => {
  if (e.defaultPrevented || e.isComposing || e.keyCode === 229 || e.repeat) return;
  if (e.metaKey || e.ctrlKey || e.altKey) return;

  const target = e.target;
  if (
    target instanceof Element &&
    target.closest('input, textarea, select, [contenteditable]:not([contenteditable="false"]), [role="textbox"]')
  ) {
    return;
  }

  switch (e.key.toLowerCase()) {
    case '1': selectLeft(); break;
    case '2': selectRight(); break;
    case 't': selectTie(); break;
    case 'b': selectBothBad(); break;
    case 'k': openSkipMenu(); break;
    default: return;
  }
  e.preventDefault();
});
```

#### 3. Bare 1–10 Slider Missing Anchors, `Tie`, `Both Bad`, and `Skip` (P0)
- **What’s broken:**
  - **No anchors or direction:** Reviewers don't know if 1 = left win / 10 = right win, or absolute quality vs. preference, so every rater invents a private rubric (crushing inter-rater κ).
  - **Even-numbered scale with no midpoint:** A 1–10 scale has no neutral center (`5` and `6` straddle `5.5`), forcing a directional lean on exact ties.
  - **No `Both Bad`:** In Bramble Pay support, a pair where both responses hallucinate a refund policy, quote wrong fees, or expose PII *must* never produce a fake "winner."
  - **No `Skip`:** Truncated prompts, missing account/tool context, duplicates, or corrupted records force arbitrary guesses that poison evaluation metrics.
  - **Slider mechanics:** Continuous/10-step sliders start at an arbitrary thumb position (anchoring bias), are slower than click/key buttons, and imply false precision humans can't reliably distinguish.
- **Concrete fixes:**
  - **Separate relative preference from absolute failure.** Replace the slider with **5 discrete, anchored buttons** (no default pre-selected):
    - `A much better` · `A slightly better` · `Tie (both acceptable)` · `B slightly better` · `B much better`
    - *Anchor microcopy:* Define "slightly" (minor clarity/tone/formatting edge, same factual accuracy) vs. "much" (substantive correctness, policy, completeness, or safety advantage).
  - **Add explicit non-preference actions** in a visually distinct secondary row:
    - `Both bad` (forces at least one quick failure chip: `Wrong policy/fee`, `Hallucinated action`, `PII/safety issue`, `Off-topic / incomplete`).
    - `Skip (ungradable)` (forces one reason: `Corrupted/truncated`, `Missing context`, `Duplicate`, `Unsupported language`). Route skipped prompts out of the eval denominator and into a data-hygiene queue.
  - **Optional hard-fail checkbox even on wins:** `Winner still has a policy/accuracy error` — stops reward datasets from learning "least-bad dangerous answer = good."

#### 4. Mandatory 40-Word Explanation on Every Item (P1)
- **What’s broken:** 40 words × 250 items = **10,000+ words per block**. On obvious wins, forcing prose buys almost zero signal while multiplying time per item (often 3–5× slower), accelerating burnout, and rewarding boilerplate filler ("Response A is clearly better because it addresses the customer's question clearly and politely..."). It also triggers item #2 on nearly every single submission.
- **Concrete fixes:**
  - **Make prose conditional, not universal.** Always offer optional 1-click **reason chips** (fast, structured, analyzable): `More accurate/policy-safe`, `Followed instructions`, `Complete steps`, `Clearer/concise`, `Better tone`, `Avoided hallucination`.
  - **Require a short rationale (~10–25 words, not 40) only when it earns its cost:**
    - `Both Bad` verdicts (without an error tag) or hard-fail flags.
    - Optional `Policy/edge-case note` / `Escalate to rubric owner` items.
    - Random **10–15% audit sample** (indicated upfront so it doesn't feel capricious) to check reviewer calibration.
  - **Never** gate `Skip` behind a 40-word explanation—one dropdown reason is enough.
  - Replace hard word-count padding with a concise prompt placeholder (`"Which specific claim, step, or policy drove your call?"`) so captured notes are concrete instead of bloated.

#### 5. Immediate Submit with No Undo or Grace Period (P1)
- **What’s broken:** With zero recovery path, every misclick, premature `Enter`/shortcut misfire, or factual error noticed one second too late becomes permanent noise. It also creates anxiety on borderline support cases, slowing reviewers down—or making them shrug and abandon corrections.
- **Concrete fixes:**
  - **Optimistic commit + 8–10 second `Undo` toast** (`Submitted — Undo [Z]`) holding the queue transition or letting the user snap straight back with their selections and notes intact.
  - **Allow `Back` to the last 3–5 submitted items** within the current batch. Never overwrite silently in the DB: record immutable revisions (`replaces_judgment_id`, `edited_after_submit: true`, `edit_reason`) so QA can audit excessive flip rates while keeping the active label clean.
  - **Autosave draft state** locally/server-side so tab refreshes or accidental closes never wipe a typed rationale.
  - **Disable Submit** until an explicit verdict (or `Skip` reason) is chosen—and require a brief pause only if an item is submitted in `< 1.5s` (soft check against blind spam clicking, not a friction nag).

#### 6. Rubric Buried in an External Confluence Doc (P2)
- **What’s broken:** Reviewers rarely leave a queue to re-read Confluence. Criteria drift silently over a session (some optimize for friendliness/length, others for terse policy compliance). Worse, linking to a live wiki page means **mid-eval edits retroactively change the rules** with no version stamp separating old vs. new labels.
- **Concrete fixes:**
  - **Pin a compact 4–6 line decision hierarchy inline** (collapsible sticky panel or slim side drawer, open by default on session start), tailored to Bramble Pay support:
    1. Safety, compliance, PII, and no hallucinated promises/actions.
    2. Factual/policy accuracy (fees, refunds, disputes, timelines).
    3. Actionable resolution completeness.
    4. Clarity, conciseness, and empathetic tone.
  - Include 2–3 expandable *tie-break examples* directly inside the panel (e.g., *"concise & right beats warm & slightly wrong"*).
  - **Version the rubric in the tool/repo** (`rubric_v3.2`), stamp `rubric_version` on every saved judgment, and keep `View full guide` as a deep link to the exact versioned snapshot—not an unversioned wiki homepage.

#### 7. No Counter or Break Indicator in 250-Item Blocks (P2)
- **What’s broken:** 250 consecutive judgments with no visible progress creates an open-ended grind that spikes drop-off, vigilance decrement, and late-block satisficing (missing subtle fee/policy bugs and defaulting to surface cues like length or politeness).
- **Concrete fixes:**
  - **Chunk 250 items into 5 batches of 50** (or 10 of 25 if items are long multi-turn support threads). Show calm, chunk-level progress (`Batch 2 of 5 · Item 14 of 50`), not a raw `14 / 250` countdown wall.
  - **Persist session state** so reviewers can pause/resume cleanly at any point.
  - **Prompt a short break** after every batch (or ~25–30 minutes elapsed): show a simple rest checkpoint screen (`"50 done — take 5 minutes before Batch 3"`).
  - **Avoid speed gamification:** Do **not** show live items-per-hour leaderboards, countdown timers, or streaks—those push rushing and hurt accuracy.

---

### Minimum Telemetry & QA Guardrails to Add Alongside the Fixes
- **Log per judgment:** `judgment_id`, `replaces_judgment_id`, `reviewer_id`, `rubric_version`, `left_model_id`, `right_model_id`, `verdict`, `both_bad_flags[]`, `winner_has_error`, `skip_reason`, `reason_chips[]`, `rationale_text`, `time_to_submit_ms`, `batch_index`, `item_in_batch`, `is_gold_check`, `is_flipped_duplicate`.
- **Calibration checks:** Seed ~5% known gold items (clear policy/safety winners and clear `Both Bad` pairs) plus ~5–10% silent A/B-flipped duplicates. Use them to catch drift or reviewer confusion early—without waiting until 250 items are done.

---

### Recommended Rollout Order & Sanity Checks

1. **Before collecting 1 more label (P0):** Fix blinding/randomization/card parity (#1), fix keyboard focus guards & remove bare `s`/`r` triggers (#2), replace the slider with anchored 5-point buttons + `Both Bad` + `Skip` (#3), and quarantine the prior dataset.
2. **Same sprint (P1):** Replace mandatory 40-word prose with reason chips + conditional rationales (#4) and add Undo toast + recent-item revisioned Back (#5).
3. **Next iteration (P2):** Move versioned rubric inline (#6), add batched progress & break checkpoints (#7), and wire gold/flipped-duplicate seeding.
4. **Pilot re-grade gate (100–200 stratified prompts) before resuming 250-item blocks.** Verify:
   - **Left vs. Right win rate** sits near **50% / 50%** (within sampling noise) across the blinded pool.
   - **Flipped-duplicate agreement** is high (consistent preference regardless of side; low swap flip rate).
   - **Inter-rater reliability** (e.g., Fleiss’/Krippendorff’s α on a shared overlap set) climbs substantially over the old baseline.
   - **Fatigue flatline:** Agreement and median dwell time in items `41–50` match items `1–10`.
   - **Operational sanity:** `Skip` and `Both Bad` rates are nonzero and inspectable; Undo rate is low (single digits) once shortcuts stop misfiring.
