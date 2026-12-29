### Summary Ranking (Worst-First)

| Rank | Spec Flaw | Severity | Validity Harm | Throughput Harm | Why It Ranks Here |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | Unblinded, asymmetric, fixed-side cards (`Vendor-Alpha` left/60%/white/16px vs. `InHouse-Beta` right/40%/tinted/13px) | **P0** | Fatal (unrecoverable) | Moderate | Confounds brand, position, width, contrast, and font size with model identity on 100% of records; cannot be debiased post-hoc. |
| **2** | Global `a`, `b`, `n` shortcuts ignoring focus & IME composition | **P0** | Fatal (silent corruption) | Severe | Fires inside the mandatory justification box on virtually every record, corrupting selections and disrupting input—*even* skewing labels if `a` and `b` select sides. |
| **3** | Bare 1–7 radio row (no anchors, tie, both-unacceptable, or garbled-prompt exit) | **P0** | Severe | Moderate–High | Forces fake winners on ties, rewards wrong/unsafe tax advice when both fail, forces ratings on broken prompts, and drives scale drift/polarity flips. |
| **4** | Mandatory 35-word justification on every record | **P1** | High (fatigue + filler) | **Severe (highest tax)** | 7,700 words/shift (~3.2–3.7 hrs of typing alone), incentivizing boilerplate padding, draining attention from tax accuracy, and constantly triggering `#2`. |
| **5** | Instant Save with no Undo or grace window | **P1** | High | Moderate | Permanently locks in misclicks, double-clicks, accidental hotkeys, and late-caught tax errors; makes reviewers hesitate on every Save. |
| **6** | Policy examples only in an external footer Notion wiki | **P2** | Moderate–High | Moderate | Breaks inter-annotator calibration on tax edge cases, adds tab-switching friction, and lets unversioned rubric edits silently shift standards mid-dataset. |
| **7** | 220-record shifts with no progress count or break reminder | **P2** | Moderate (late-shift drift) | Moderate | Drives fatigue/satisficing in the back half of long shifts, hurts pacing, and hides accidental double-advances. |

> **Why the dataset is both *skewed* and *inconsistent*:** These flaws compound each other. `#4` (35 words/record) guarantees heavy typing → `#2` (unscoped `a`/`b`/`n`) fires mid-sentence, overwriting labels or advancing state → `#5` (instant Save, no Undo) freezes the mistake → `#7` (no counter) hides skips → while `#1` (unblinded, wider, larger, brighter left card) pushes genuine *and* forced choices (`#3`, no tie) toward `Vendor-Alpha`.

---

### Detailed Audit & Concrete Fixes

#### 1. Unblinded, Asymmetric, Fixed-Side Cards (`Vendor-Alpha` vs. `InHouse-Beta`)
* **Harm:**
  * **Validity (Fatal):** Three independent confounds are permanently fused to model identity: **brand bias** (visible `Vendor-Alpha` vs. `InHouse-Beta` labels), **position bias** (fixed left/right), and **visual salience bias** (60% width / bright white / 16px vs. 40% width / tinted / 13px). Larger text in a wider card looks clearer and more authoritative—especially for tax tables, brackets, and step-by-step math—while a tinted narrow card reads as secondary or flagged. Even perfect reviewers produce systematically skewed data that no statistical cleanup can separate from true model quality.
  * **Throughput:** Cramped 40% width at 13px slows reading and forces extra scrolling/re-reading on dense tax outputs.
* **Concrete Fixes:**
  * **Blind completely:** Display neutral labels (`Response A` / `Response B`). Keep true `model_id` strictly server-side.
  * **Counterbalance per record per reviewer:** Randomize side assignment 50/50 stratified by model pair and prompt category. Persist `left_model_id`, `right_model_id`, and `presentation_order` on every row so position bias can be monitored continuously.
  * **Make cards pixel-identical:** Exact 50/50 split width, identical background, border, padding, font family, font size (14–15px), line height, contrast (WCAG AA+), and shared markdown/table renderer. On narrow viewports, stack vertically with randomized top/bottom order.
  * **Audit continuously:** Seed 3–5% duplicated pairs later in the queue with swapped sides (blind test-retest) and alert if aggregate left-vs-right win rate deviates meaningfully from 50%.

#### 2. Global Single-Key Bindings (`a`, `b`, `n`) Without Focus or IME Guards
* **Harm:**
  * **Validity (Fatal):** Every mandatory 35-word English justification (~180–220 characters) hits `a`, `b`, and `n` repeatedly. If reviewers don't re-check controls after typing, saved labels reflect keystroke collisions rather than judgment—and if `a`/`b` map to sides, `a` appears roughly ~5× more often than `b` in English prose (~8.2% vs. ~1.5%), creating directional skew toward `a`, not just random noise. If `n` triggers Next/Save or Neutral, typing interrupts mid-word or prematurely submits/alters state. Ignoring IME composition corrupts non-ASCII and CJK input.
  * **Throughput (Severe):** Reviewers constantly fight unintended state jumps, re-select ratings, and re-type lost text.
* **Concrete Fixes:**
  * **Guard every shortcut handler** before acting:
    * Ignore if `event.target` is (or is inside) `input`, `textarea`, `select`, or `[contenteditable="true"]`.
    * Ignore during IME composition (`event.isComposing || event.keyCode === 229`).
    * Ignore modifier chords (`event.metaKey || event.ctrlKey || event.altKey`) and key repeats (`event.repeat`).
  * **Prefer scoped/modified bindings for destructive or navigation actions:** Keep bare selection keys strictly non-submitting, or require modifiers (e.g., `Alt+1`/`Alt+2` or `Cmd/Ctrl+Enter` for Save). Never bind bare `n` to an instant commit.
  * **Show clear focus & active key hints** directly on buttons/controls (plus a subtle toggle to disable shortcuts entirely for accessibility/screen-reader users).
  * **Add automated UI tests** covering typing a full sentence containing `a`, `b`, `n` inside the textarea and firing synthetic IME composition events.

#### 3. Bare 1–7 Radio Row With No Anchors, Tie, Both-Unacceptable, or Exit
* **Harm:**
  * **Validity (Severe):**
    * **No tier descriptions:** Reviewers invent private meanings for 1–7 and drift over time, tanking inter-annotator agreement (weighted κ / Krippendorff's α). Unlabeled endpoints also invite **polarity flips** (e.g., thinking `1 = best`) and ambiguity over whether `4` means tie or slight preference.
    * **No tie option:** Forces arbitrary picks on equivalent tax answers, feeding noise into preference training (DPO/RLHF) and converting ties directly into phantom wins for the visually favored side.
    * **No both-unacceptable option:** *Critical risk for Redwood Tax Assist.* If both answers hallucinate a statute, cite the wrong tax year, or miss a filing exception, forced choice trains your dataset to **reward dangerous/incorrect tax advice** as a "winner," while hiding overall failure rates.
    * **No garbled-prompt exit:** Forces invented ratings (and 35 words of filler) on truncated, non-tax, or corrupt prompts.
  * **Throughput:** Reviewers stall agonizing over unlabeled gradations and broken prompts.
* **Concrete Fixes:**
  * **Replace bare integers with an explicitly anchored scale:** e.g., 5-point labeled bipolar choices (`A much better`, `A slightly better`, `Equal / Tie`, `B slightly better`, `B much better`) with 1-line inline descriptors anchored directly to tax criteria. Store **semantic enums** (e.g., `a_much_better`, `tie_good`, `tie_bad`), never raw `1..7` ints.
  * **Decouple absolute acceptability from relative preference:** Add explicit per-response acceptability/fail flags (`A Acceptable?`, `B Acceptable?`) or distinct mutually exclusive `Both Good (Tie)` vs. `Both Unacceptable` outcomes so incorrect tax responses never appear as unqualified winners.
  * **Add a `"Cannot Rate / Flag Prompt"` exit** with structured reason codes (`Garbled/truncated`, `Missing context/attachment`, `Out-of-scope/non-tax`, `Contains PII`, `Unsupported language`, `Duplicate`). Bypass justification minimums and route flagged records to a data-hygiene queue.
  * **Seed gold/calibration traps** (known-consensus pairs, including subtle tax errors where both fail) to catch polarity flips and uncalibrated raters early.

#### 4. Mandatory 35-Word Justification on Every Record
* **Harm:**
  * **Throughput (Severe — single largest ongoing tax):** Across 220 records, 35 words/record = **7,700 words per shift** (~3.2–3.7 hours of pure typing at 35–40 WPM *before* reading or verifying tax rules).
  * **Validity (High):** Hard word floors trigger **Goodhart's Law**: reviewers pad obvious winners with repetitive templates or external LLM filler, degrading rationale signal while burning cognitive bandwidth that should go toward checking calculations, thresholds, and citations. It also forces padding on garbled prompts and drives maximum exposure to `#2`.
* **Concrete Fixes:**
  * **Remove the blanket 35-word floor.** Shift to **risk-tiered justifications:**
    * **Obvious winners & skipped prompts:** 0 mandatory prose; use 1-click **structured reason chips** (`Wrong tax year`, `Calculation error`, `Hallucinated citation`, `Missed exception`, `Incomplete`, `Unsafe/unauthorized advice`, `Clarity/formatting`).
    * **Close calls, ties, and `Both Unacceptable`:** Structured chips + a short specific note (e.g., soft prompt for 1 concise sentence / ~10+ words citing the deciding tax detail).
    * **Sampled QA / disagreement items (e.g., 10–15%):** Request a fuller rationale for coaching and rubric refinement.
  * **Add inline span-highlighting** so reviewers can click/highlight the exact erroneous figure or citation instead of writing prose to locate it (faster *and* higher training signal).
  * **Monitor rationale uniqueness** (duplicate/template ratio) in QA rather than rewarding word count.

#### 5. Instant Save With No Undo or Grace Window
* **Harm:**
  * **Validity (High):** Misclicks, double-clicks, accidental key presses (amplified by `#2`), and post-click realizations ("wait, that deduction cap is from the wrong tax year") are permanently written to the dataset—requiring manual DB patches or leaving bad labels in place.
  * **Throughput:** Triggers defensive over-checking before every Save click and generates out-of-band correction tickets.
* **Concrete Fixes:**
  * **Non-blocking Undo toast (5–10s)** after advancing (`Undo · Cmd/Ctrl+Z`) backed by a soft-commit/delayed finalize or versioned update.
  * **Recent History / Edit Previous drawer** (e.g., last 5–10 items in the current shift). Never overwrite silently—append revisions (`revision_number`, `previous_value`, `final_value`, `edited_at`) so auditability stays intact.
  * **Double-submit protection:** Disable Save briefly during submit and require an explicit `record_id` / submission token server-side so rapid double-clicks can't commit record `k` *and* `k+1`.
  * **Avoid blocking confirmation modals** ("Are you sure?") on Save—those add 220 extra clicks/shift with little safety gain over Undo.

#### 6. Policy Examples Only on an External Notion Wiki
* **Harm:**
  * **Validity (Moderate–High):** Under shift pressure, reviewers rarely leave the app to search a footer-linked wiki for tax edge cases (e.g., federal vs. state scope, outdated threshold severity, general info vs. personalized tax advice). Decisions diverge across reviewers. Worse, **live Notion edits silently change the rubric mid-sprint** with no version tag stored in the dataset, breaking cross-time comparability.
  * **Throughput:** Tab-switching breaks reading flow and can fail completely for contractors/new hires hit by SSO or permission gaps.
* **Concrete Fixes:**
  * **Embed searchable policy & golden examples in-app** via a collapsible right-rail drawer (`?` / `Shift+/`) and contextual hover/popover examples beside each rubric tier and error chip (showing concrete `A wins`, `Tie`, `Both Fail`, and `Flag` tax examples).
  * **Version the rubric (`rubric_version`, e.g., `2026.12.v3`):** Treat Notion as the authoring draft if preferred, publish explicit versioned snapshots into the app, stamp `rubric_version` on every saved annotation row, and display a brief inline changelog banner (with a 2-minute micro-calibration check on major rule updates).

#### 7. 220-Record Shifts With No Progress Indicator or Break Reminder
* **Harm:**
  * **Validity (Moderate):** Tax verification is high-vigilance work. Running 220 uninterrupted pairs (even *after* removing the 35-word floor, ~3.7–7+ hours of reading/checking) induces progressive fatigue drift, satisficing, and default-option regression in later records, silently mixed with fresh early-shift rows.
  * **Throughput:** Without count visibility, reviewers can't pace their work, feel higher fatigue/anxiety, and can't spot accidental double-advances (`#5`).
* **Concrete Fixes:**
  * **Chunk shifts into batches** (e.g., 25–40 records or ~30–45 min per block) with a clear, non-punitive progress indicator (`Batch 2 of 6 · 14/35` and `49/220` total). Avoid countdown timers or live items/hr leaderboards that pressure speed over tax correctness.
  * **Add gentle between-batch break prompts** (5–10 min micro-break every 45–60 min; longer mid-shift break) with automatic queue-position persistence.
  * **Right-size daily caps empirically:** Measure median handling time after shipping `#1–#4` and set caps by prompt complexity rather than a flat 220.
  * **Log shift context on every row** (`session_index`, `time_since_last_break`, `dwell_time_ms`) and place gold/canary checks across early, mid, and late shift positions to measure actual fatigue drop-off and tune batch size from data.

---

### Immediate Next Steps

1. **Quarantine the existing dataset** — Do not pick a vendor or train a reward/preference model on it. As a quick forensic check before discarding/re-collecting, compare saved labels against (a) the **last `{a, b}` letter** in each existing justification and (b) explicit model mentions in the prose to quantify `#2`'s corruption rate.
2. **Ship P0 (`#1–#3`) plus `#4–#5` before re-collecting** — Re-annotate a stratified pilot batch (with dual-reviewer overlap to measure Krippendorff's α / weighted κ and swapped-side test-retest consistency) before scaling back up to full shifts.
3. **Add schema fields up front** — Persist `left_model_id`, `right_model_id`, `rating_enum`, `a_acceptable`, `b_acceptable`, `error_tags[]`, `rubric_version`, `revision_history`, `session_index`, `dwell_time_ms`, and `time_since_last_break` so future skew or drift is caught automatically.
