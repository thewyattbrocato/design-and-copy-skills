### Summary: Why the data is both skewed and noisy

This spec produces **unrecoverable directional skew** (from unblinded, fixed-order, asymmetric cards and a midpoint-less 1–10 slider) *and* **heavy random/corrupted noise** (from unguarded keyboard shortcuts firing during mandatory typing, zero Undo, missing rating categories, an off-screen rubric, and 250-item fatigue blocks). Because issue #1 confounds model identity with layout, position, and readability on every item, **you cannot statistically de-bias the existing dataset**—it should be quarantined and re-collected after fixing the P0 items.

**Ranking lens:** Ordered worst-first by harm to **dataset validity first, then throughput**, breaking ties toward active corruption/unrecoverable bias over fixable noise.

| Rank | Severity | Spec Issue | Primary Harm | Recoverable Post-Hoc? |
|---:|---|---|---|---|
| **1** | **P0 · Fatal** | Unblinded, fixed-order, asymmetric cards (`Frontier-v4` 56% white/15px left vs `Our-Model-v2` 44% tinted/13.5px right) | **Validity:** Systematic directional skew across 100% of items | **No** |
| **2** | **P0 · Critical** | Global single-key shortcuts (`1`, `2`, `s`, `r`) with no editable-focus check | **Both:** Active label/text corruption on routine typing + severe friction | **No** |
| **3** | **P0 · Critical** | Bare `1–10` slider (no anchors, midpoint, Tie, Both Bad, or Skip) | **Validity:** Forced polarity on ties, conflated failure modes, noisy inter-rater agreement | **No** |
| **4** | **P1 · High** | Mandatory ≥40-word explanation on every item | **Both:** ~3–5× throughput loss + filler gaming, justification bias, fatigue | Partially (tags missing) |
| **5** | **P1 · High** | Immediate Submit with no Undo or grace period *(P0 until #2 is fixed)* | **Both:** Every slip or misfire becomes permanent noise; slows borderline calls | **No** |
| **6** | **P1/P2 · Med-High** | Scoring guide buried in external Confluence doc (`View full guide`) | **Validity + drag:** Rubric drift, unversioned policy changes, tab-switching friction | **No** |
| **7** | **P2 · Medium** | No progress counter or break prompts across 250-item blocks | **Both:** Late-block vigilance decay, abandonment, position-in-session noise | Partially (if shuffled + logged) |

> **Compounding failure chain (`#2 + #4 + #5`):** Forcing reviewers to type ≥40 words of English support commentary guarantees constant keystrokes containing `s`, `r`, `1`, and `2` (*status, refund, receipt, response, $12, 1–2 days*). Global unguarded shortcuts intercept those keystrokes mid-sentence, and zero Undo permanently locks the mangled vote and truncated rationale into the database.

---

### Ranked Findings & Concrete Fixes

#### 1. Unblinded, asymmetric, fixed-order comparison cards (`P0 · Fatal`)
- **Why it harms validity & throughput:** Four separate confounds are stacked onto the same model comparison and are completely collinear (`r = 1.0`) with model identity:
  1. **Identity leakage:** Showing `Frontier-v4` vs `Our-Model-v2` invites either prestige bias (assuming the frontier model is better) or in-group loyalty bias (favoring the team's own model).
  2. **Fixed left/right order:** Position/primacy bias can never be separated from model quality because `Our-Model-v2` is never on the left.
  3. **Layout width asymmetry:** `56%` vs `44%` gives `Frontier-v4` **12 percentage points (~27% more horizontal width)**, fewer line wraps, and the visual weight of a "primary" answer vs. a secondary sidebar.
  4. **Surface & typography asymmetry:** Pure white + `15px` vs. tinted card + `13.5px` gives the left model **~11% larger type** (~23% more character area at matched line height) and cleaner contrast—creating a processing-fluency advantage unrelated to answer quality.
  *(Throughput impact per item is minor, but the entire run's compute and reviewer hours are wasted.)*
- **Concrete fixes:**
  - **Blind labels:** Replace model names with neutral `Response A` / `Response B` (or randomized session-scoped tokens). Keep model identity strictly server-side until post-grading export.
  - **Enforce visual parity:** Equal `50% / 50%` split grid (`grid-template-columns: repeat(2, minmax(0, 1fr))`), identical background surface, padding, border, font family, size (`15px`), line height (`1.5–1.6`), and markdown rendering. Strip distinguishing vendor formatting quirks (e.g., extra metadata pills or timestamps) before rendering.
  - **Randomize per assignment, not just once:** Flip A/B placement with a seeded 50/50 coin flip per `(rater_id, prompt_id)` assignment (stratified so each reviewer sees ~50% of each model on the left). Log `left_model_id`, `right_model_id`, and `position_seed`.
  - **Measure residual position bias:** Re-inject **5–10% of prompt pairs** later in the study with **left/right swapped** (with a cooldown gap) to compute flip-consistency rate and catch residual position bias directly.

---

#### 2. Unguarded global single-key shortcuts (`1`, `2`, `s`, `r`) (`P0 · Critical`)
- **Why it harms validity & throughput:** The spec doesn't list the exact bindings of `s` and `r`, *but regardless of whether they map to Submit/Skip/Save/Reset/Regenerate*, firing unguarded single-key handlers while a reviewer types normal Bramble Pay prose (`support`, `refund`, `status`, `receipt`, `$12`, `1–2 days`) silently flips votes, wipes drafts, skips items, or submits half-written gibberish. Reviewers are forced to fight the keyboard, rewrite lost text, or draft rationales in an external notepad—crushing both throughput and label integrity.
- **Concrete fixes:**
  - **Centralize a single keyboard-shortcut guard** on `keydown` before dispatching any shortcut:
    - Ignore when `event.target` matches `input, textarea, select, [contenteditable="true"], [role="textbox"]` (use `.closest(...)` so nested spans are caught).
    - Ignore when `event.isComposing` is `true` (IME composition), when `event.repeat` is `true` (key held down), or when any modifier (`metaKey`, `ctrlKey`, `altKey`) is active—unless the shortcut explicitly requires that modifier.
    - Disable grading shortcuts while a modal, rubric drawer, or confirmation popover is open.
  - **Use unambiguous, non-prose bindings for mutating actions:** Keep `Submit` on `Cmd/Ctrl + Enter` (works safely even inside textareas); put `Undo` on `Cmd/Ctrl + Z`; restrict bare letter/number keys (`1–5`, `b` for Both Bad, `k` for Skip) strictly to non-editable focus. Show keycaps on each control so reviewers aren't guessing.
  - **Add automated regression tests:** Type a canned string containing `"1 2 s r refund status error $12"` into the focused textarea and assert zero vote changes, skips, resets, or submissions.

---

#### 3. Bare `1–10` slider with no labels, Tie, Both Bad, or Skip (`P0 · Critical`)
- **Why it harms validity & throughput:**
  - **No integer midpoint:** `(1 + 10) / 2 = 5.5`. A `1–10` integer slider literally cannot represent neutral equivalence—`5` leans left and `6` leans right—forcing false polarity onto genuine ties.
  - **Ambiguous construct:** With no labels, reviewers disagree on whether the scale is relative preference (`1 = A much better, 10 = B much better`) or standalone quality, and Reviewer A's `7` maps to Reviewer B's `9`, tanking inter-annotator agreement.
  - **Conflated edge cases:** Without separate `Tie (both good)` and `Both bad` choices, two accurate policy-compliant answers look identical to two hallucinated refund promises—useless for both eval reporting and DPO/RLHF filtering.
  - **Corrupted prompts pollute the score:** Without a `Skip / Unrateable` option, broken prompts (truncated context, missing transaction data, PII-redaction artifacts, identical outputs) force fabricated ratings into the numerator and denominator.
  - **Sliders add motor drag & default bias:** Dragging to an unlabeled tick is slower than clicking a labeled discrete button or pressing `1–5`, and if the slider starts at `1` or `5`, accidental submits lock in a phantom bias.
- **Concrete fixes:**
  - **Replace the slider with a 5-point symmetric discrete scale** (radio cards/segmented buttons, **no default selection**—Submit disabled until explicitly chosen):
    1. `A much better` — Materially more accurate/safe/complete; B has a clear flaw
    2. `A slightly better` — Both acceptable; A is clearer, more concise, or better toned
    3. `Tie (both good)` — Functionally equivalent quality
    4. `B slightly better`
    5. `B much better`
  - **Add two distinct out-of-band outcomes** (never placed on the ordinal axis):
    - `Both bad` — Neither response is acceptable to send to a customer
    - `Skip / Unrateable` — Opens a 1-click required reason (`Corrupted/truncated`, `Missing context`, `PII redaction broke prompt`, `Duplicate`, `Render bug`)
  - **Add optional 1-click Bramble Pay red-flag checkboxes** (`Wrong refund/fee policy`, `Hallucinated account state`, `PII/compliance risk`, `Unauthorized promise`) so critical fintech errors are tracked separately from stylistic preference.

---

#### 4. Forced ≥40-word explanation on every single item (`P1 · High`)
- **Why it harms validity & throughput:**
  - **Severe throughput collapse:** 250 items × 40 words = **10,000+ words minimum per grading block**. Factoring in reading both support replies and composing coherent prose (~60–90 seconds per item as a rough estimate), the word gate alone adds **~4–6 hours** per block even before reading time—turning a ~45–60 minute eval block into a multi-shift slog.
  - **Validity distortion (gaming + effort bias):** Forced prose on obvious wins triggers boilerplate copy-paste, filler padding, prompt paraphrasing, and **post-hoc rationalization** (inventing plausible-sounding words to clear the gate rather than reporting real preference). Worse, it creates **effort bias**—if one choice feels quicker to defend in 40 words, reviewers gravitate toward it—and burns attention early in the block.
- **Concrete fixes:**
  - **Replace mandatory prose with 1-click structured reason tags** (required on non-Tie votes, optional on Tie): e.g., `Policy/accuracy`, `Completeness`, `Safety/PII`, `Tone/empathy`, `Conciseness`, `Formatting`, `Follow-up clarity`. Tags are faster, cleaner to aggregate, and far harder to pad with fluff.
  - **Require free-text notes conditionally** (and lower the floor to ~1 sentence / ~15–20 words max, no artificial padding), only when:
    - choosing `Both bad` or checking a safety/policy red flag,
    - choosing `Skip` with `"Other"`,
    - landing on a **random 10–15% audit sample** (flagged transparently for calibration), or
    - adjudicating a **multi-rater disagreement** in a second-pass queue.
  - Keep free-text **optional** everywhere else so reviewers can still flag subtle edge cases without paying a 40-word tax on obvious wins.

---

#### 5. Immediate Submit with no Undo or grace period (`P1 · High`)
- **Why it harms validity & throughput:** *(Note: while #2 remains unfixed, this is effectively P0.)* Even after shortcuts are fixed, human misclick rates in sustained grading aren't zero. Permanent one-click submission turns every second thought, misread policy clause, or double-tap into irrecoverable noise. It also slows throughput because careful reviewers hover and double-check borderline items out of fear of making an unfixable mistake.
- **Concrete fixes:**
  - **Advance immediately, stay reversible:** Do **not** add a blocking 5-second countdown before the next prompt (that kills throughput). Instead, advance immediately and display a non-blocking toast (`Saved · Undo [Cmd/Ctrl+Z]`) with an **8–10 second Undo window**, *plus* a `Previous item` button letting reviewers reopen and revise any of the last **3 submitted items** in the current batch before finalizing the batch.
  - **Use append-only event logging:** Never destructively overwrite raw submissions. Write `submitted` → `edited` (with `supersedes_id`) so your analytics export always takes the latest finalized judgment while preserving auditability and letting you monitor Undo spikes by rater or UI change.
  - **Soft-confirm only destructive/unusual paths** (e.g., submitting with no interaction change? Disallow; leaving mid-unsaved edit).

---

#### 6. Scoring guide buried in an external Confluence doc (`P1/P2 · Med-High`)
- **Why it harms validity & throughput:** Almost no reviewer leaves the grading screen to check Confluence repeatedly during a long block—context-switching breaks concentration and adds 10–20 seconds per lookup. Reviewers default to personal intuition ("vibes"), creating drift between how different raters weigh Bramble Pay priorities (e.g., refund policy correctness vs. empathy vs. brevity). Worse, editing Confluence over time silently changes what "good" means **with no version link in the eval data**, mixing incompatible rubric epochs.
- **Concrete fixes:**
  - **Put a concise 5-line rubric cheat sheet directly on the grading screen** (collapsible after onboarding, always visible by default for new raters): exact priority order (e.g., *1. Policy/account accuracy & safety → 2. Resolves customer request → 3. Clarity & next steps → 4. Tone*), plus short definitions of `Much better` / `Slightly better` / `Tie` / `Both bad`.
  - **Add an inline `?` side drawer** (keeps the prompt visible, zero tab switch) with **searchable Bramble Pay policy snippets and 3–5 calibrated golden examples** (1 clear win, 1 subtle slight win, 1 Tie, 1 Both Bad, 1 Skipped prompt).
  - **Version-stamp every vote** with `rubric_version` (and optionally surface a brief "Rubric updated" banner requiring acknowledgment when policy changes) so analytics can segment pre- vs. post-change evaluations.

---

#### 7. No progress counter or break indicator across 250-item blocks (`P2 · Medium`)
- **Why it harms validity & throughput:** Grading 250 unbroken customer-support pairs induces vigilance decrement—careful reading on items 1–30 deteriorates into length-heuristic skimming and fatigue clicks by items 150–250. Without progress feedback, reviewers can't pace effort, don't know whether they're 15% or 90% done, and are more likely to abandon sessions or rush blindly. If prompts aren't shuffled across session positions, the *same* prompt categories systematically absorb late-block fatigue noise.
- **Concrete fixes:**
  - **Break 250-item blocks into 50-item batches (or ~30–40 min sprints)** with persistent save-and-resume state. Show a calm, non-pressuring header counter (`Batch 2 of 5 · Item 18 / 50`) and a soft estimated remaining range (`~15–20 min left in batch`).
  - **Insert a mandatory-pause/soft-break checkpoint** between batches (e.g., *"Batch complete — take a 5-minute break before starting Batch 3"*), showing no per-item countdown timer (countdown timers encourage speed-gaming).
  - **Shuffle prompt order per rater** (stratified by issue type/severity) and log `session_id`, `batch_index`, `item_index_in_block`, and `time_on_item_ms` so QA can detect late-session quality decay (e.g., drop in agreement or sudden median time collapse below reading floor) and re-route degraded tail batches.

---

### Missing From the Spec (Verify Next — Not Confirmed Bugs)

- **Exact `s` / `r` shortcut bindings** and **initial default value of the `1–10` slider** (if initialized at `1` or `5` without requiring a drag, unmoved submits create large phantom skew).
- **Multi-rater overlap & gold checks:** No mention of double-annotation overlap (to track Cohen's κ / Krippendorff's α) or seeded calibration/honeypot items.
- **Length/formatting mismatch:** Even with equal card widths, verbose answers systematically attract preference clicks in LLM evals unless reviewers are explicitly instructed on verbosity and outputs are rendered cleanly (no raw markdown vs rendered markdown mismatch).
- **Downstream use:** Confirm whether this tool feeds **offline model evaluation** only, **DPO/RLHF preference training**, or both—`Tie` and `Both bad` stay separated cleanly either way, and you won't accidentally train on ambiguous pairs.

---

### Recommended Rollout Order

1. **Today (Stop & patch P0s before collecting another label):** Fix global shortcut focus guards (`#2`), blind/equalize/randomize cards (`#1`), and swap the bare `1–10` slider for the discrete 5-point + `Both bad` + `Skip` control (`#3`).
2. **Existing dataset disposition:** Quarantine current scores from release decisions and training exports—use them only for qualitative defect discovery (e.g., finding recurring policy failures).
3. **This sprint (Ship P1/P2 + run a calibration pilot):** Replace mandatory 40-word prose with reason tags + conditional notes (`#4`), add immediate Undo toast + 3-item `Previous` (`#5`), inline rubric drawer with `rubric_version` (`#6`), and 50-item batching with break checkpoints (`#7`). Pilot **50–100 items** with 2–3 overlapping reviewers to verify swap-consistency (~balanced left/right win rate on flipped repeats) and inter-rater agreement before reopening 250-item queues.
