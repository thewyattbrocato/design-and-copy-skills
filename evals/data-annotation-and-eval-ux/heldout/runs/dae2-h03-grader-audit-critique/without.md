The existing dataset generated under this spec is **not reliable for comparing `Vendor-Alpha` vs. `InHouse-Beta` or training/tuning a preference model**—it combines unrecoverable systematic confounding with active label corruption during normal typing. Quarantine existing records (tag with the legacy tool version) and fix the spec before collecting another batch.

---

### Ranked Findings (Worst-First by Harm to Dataset Validity & Throughput)

#### 1. Unblinded, Asymmetric, Fixed-Side Presentation — *Critical (Validity)*
* **Spec:** `Vendor-Alpha` fixed left, 60% width, bright white card, 16px font; `InHouse-Beta` fixed right, 40% width, tinted card, 13px font.
* **Why #1:** Injects **brand bias, left-side primacy bias, and visual-salience/readability bias** into 100% of records simultaneously. Because side, styling, and model identity are completely collinear, you cannot separate real model quality from UI bias post-hoc—not even via regression. Reviewers also spend more effort squinting at 13px low-contrast text, nudging skimmers toward the left card.
* **Concrete fix:**
  * **Blind labels:** Replace model names with neutral labels (`Response A` / `Response B`). Keep true model IDs server-side only.
  * **Randomize sides per `(record, reviewer)`:** Deterministic 50/50 hash seed so refreshes keep sides stable within a session, and log `presented_left_model`, `presented_right_model` on every submission.
  * **Enforce strict visual parity:** Equal CSS grid columns (`grid-template-columns: minmax(0, 1fr) minmax(0, 1fr)`), identical background/contrast, font size (e.g., 14–15px), line height, padding, markdown/citation formatting, and container height.
  * **Add swap-consistency checks:** Inject ~3–5% duplicate pairs with swapped sides across a shift to measure residual position bias and self-consistency.

#### 2. Global Bare Single-Key Shortcuts (`a`, `b`, `n`) Without Focus or IME Guards — *Critical (Validity + Throughput)*
* **Spec:** `a`, `b`, and `n` attach globally to `document` without checking textarea focus or IME composition state.
* **Why #2:** Nearly every English 35-word justification contains `a`, `b`, and `n` (e.g., *"and"*, *"based"*, *"not"*, *"bank"*, *"return"*). Normal typing fires those handlers repeatedly—silently flipping the selected preference to the last `a`/`b` typed or triggering `n` (whether `n` maps to Next, Neutral, or Neither, it corrupts either label state or navigation mid-sentence) and breaking non-Latin/IME input. It also creates a spec mismatch against the 1–7 radio row (no clear mapping from 3 keys to 7 tiers).
* **Concrete fix:**
  * **Guard every shortcut handler** on `event.isComposing`, `event.keyCode === 229`, modifier keys (`event.metaKey || event.ctrlKey || event.altKey`), `event.repeat`, and editable targets (`event.target.closest('input, textarea, select, [contenteditable="true"]')`).
  * **Align keys to the actual rating control:** Remove ambiguous `a`/`b`/`n` bindings in favor of explicit keys matching the final control (e.g., `1`–`5` for preference tiers, `0` for both-unacceptable, `s` for skip, and `Cmd/Ctrl+Enter` for Save).
  * **Allow an opt-out toggle** and display keycaps directly on the buttons they trigger.

#### 3. Bare 1–7 Radio Row With No Anchors, Tie, Both-Unacceptable, or Skip Exit — *Critical (Validity)*
* **Spec:** Single unlabeled 1–7 radio row; no tier descriptions, no equal-quality option, no both-unacceptable option, and no exit for garbled prompts.
* **Why #3:** Destroys construct validity and inter-annotator agreement (IAA). Without labels, reviewers diverge on direction (1 = Left vs. 1 = Poor) and on whether `4` means "tie" or "slight preference." For **Redwood Tax Assist**, omitting **Both Unacceptable** is especially damaging: when both models fabricate a deduction, cite the wrong tax year, or give non-compliant advice, forced choice tells downstream training pipelines that the *less bad* hallucination is a preferred response. Missing a skip path turns corrupt/unanswerable prompts into pure label noise.
* **Concrete fix:**
  * **Replace with an explicitly labeled 5-point relative preference scale** (fewer calibration splits than 7 points):
    1. `Response A much better`
    2. `Response A slightly better`
    3. `Equal quality (tie)`
    4. `Response B slightly better`
    5. `Response B much better`
  * **Add two mutually exclusive disposition buttons** outside the preference scale:
    * `Both unacceptable` (with required tax-specific failure tags: *Wrong calculation/law*, *Wrong tax year/jurisdiction*, *Hallucinated citation*, *Missing required disclaimer/caveat*, *Unsafe/non-compliant advice*).
    * `Unratable / Skip prompt` (with tags: *Garbled/truncated*, *Missing context*, *Out of scope*, *Rendering bug*), routing the record to a quarantine queue rather than training data.
  * **Store `rating`, `disposition`, and `reason_tags` as separate schema fields** (never overload a numeric midpoint like `4` for ties or failures).

#### 4. Instant Advance on Save With No Undo or Grace Window — *High (Validity + Throughput)*
* **Spec:** Clicking Save immediately loads the next record with no Undo or grace period.
* **Why #4:** Converts every misclick, second-thought catch upon seeing a subtle tax error, or shortcut misfire into permanent corruption. Without a way to recover, cautious reviewers slow down to double-check every click while hurried reviewers just move on and leave bad labels behind.
* **Concrete fix:**
  * **Add a 5–8 second Undo toast / grace queue** that delays server commit (or commits as `pending` with a `revise` endpoint), letting reviewers press `Undo` (`Cmd/Ctrl+Z` when outside text input) to jump right back with all fields preserved.
  * **Expose a "Previous" / History drawer** showing the last 5–10 submitted records in the current shift as editable (versioned audit log: store `original_submission`, `edited_submission`, `edited_at`).
  * **Add a lightweight confirmation guard only on high-risk edge actions** (e.g., submitting `Unratable` twice consecutively or rapid-fire submissions under a sanity threshold like `< 5s`).

#### 5. Mandatory 35-Word Justification on Every Record — *High (Throughput + Indirect Validity)*
* **Spec:** Save stays disabled until at least 35 words are typed, even on obvious winners.
* **Why #5:** Over a 220-record shift, 35 words/record forces **7,700+ words of composed text per shift** (~15 pages). On clear-cut cases (e.g., one response refuses or hallucinates), reviewers pad with filler, repeat the prompt, or paste canned boilerplate—crushing throughput and drowning useful diagnostic rationales in noise, while worsening late-shift fatigue and triggering finding #2 on every record.
* **Concrete fix:**
  * **Make rationale requirement conditional on ambiguity/severity:**
    * *Required (concise, e.g., 10–15 words or structured tag + 1 sentence):* `Both unacceptable`, `Equal` on subtle pairs, or disagreements with model/rubric checks (and optionally a random 10–20% audit sample).
    * *Optional:* Obvious wins (`much better`) or `slightly better`—replace prose requirements with fast **structured reason chips** (*Accuracy/tax law*, *Correct year/jurisdiction*, *Calculations*, *Completeness*, *Clarity/formatting*, *Tone/caveats*, *Grounded citations*), keeping a free-text box optional for nuance.
  * **Gate Save on meaningful input** (valid rating/disposition + required chip when applicable), not arbitrary word counts. Log `justification_source` / paste events to spot boilerplate without blocking legitimate pasting of quoted excerpts.

#### 6. Policy Examples Buried in an External Notion Wiki Link — *Medium-High (Validity + Throughput)*
* **Spec:** Policy examples live only in an external Notion wiki linked in the footer.
* **Why #6:** Tax-domain adjudication turns on edge cases (federal vs. state applicability, tax year cutoffs, citation strictness, hedging vs. giving actionable guidance). External links create tab-switching friction, so reviewers skip checking them under shift pressure and rely on gut feel—driving inter-annotator drift. Worse, live Notion edits break reproducibility because you can't tell which policy version governed a batch.
* **Concrete fix:**
  * **Embed a collapsible in-app rubric drawer** (toggleable via `?` hotkey) beside the workspace, plus concise **inline tooltips** on every scale tier and failure chip.
  * **Surface 1–2 pinned tax-specific worked examples per criterion** (e.g., *"Accurate math for wrong tax year → Both unacceptable / Wrong tax year"* vs. *"Minor formatting difference → Slightly better"*).
  * **Version the policy JSON/markdown in-repo** and stamp every saved evaluation with `rubric_version` so policy changes remain auditable.

#### 7. 220-Record Shifts With No Progress Indicator or Break Reminders — *Medium (Throughput + Late-Shift Validity)*
* **Spec:** 220-record shifts with no count/progress display and no break prompts.
* **Why #7:** Without pacing visibility, reviewers lose situational awareness and slip into late-shift fatigue, satisficing (favoring default/middle choices or fastest paths), and declining accuracy on dense tax prose—creating systematic drift between records 1–50 and 150–220. Paired with the 35-word rule, a single unpaced shift spans several continuous hours of heavy reading and typing.
* **Concrete fix:**
  * **Break 220 records into manageable blocks/batches** (e.g., 4 blocks of 55 or 5 blocks of 44) with a clear persistent counter (`Block 2 of 5 · Record 18 / 44 · Total 62 / 220`).
  * **Auto-prompt a brief break between blocks** (or every ~45–60 minutes of active review time, e.g., gentle modal with resume/snooze—never hard-lock mid-record) and save queue state seamlessly.
  * **Show non-punitive pace context** (session elapsed time + completed count; avoid per-record countdown timers, which incentivize rushing over tax accuracy).

---

### How These Flaws Compound

The worst damage comes from the interaction chain:
1. **#5 (Mandatory 35 words)** forces heavy typing on all 220 records →
2. **#2 (Unguarded `a`/`b`/`n` keys)** silently flips the rating/state during that typing →
3. **#4 (No Undo)** locks the corrupted label in permanently →
4. **#1 (Unblinded asymmetric UI)** biases whatever signal remains, while **#3 (No tie/both-bad/skip)** forces bogus winners on flawed tax answers and **#7 (Unpaced 220-record shift)** + **#6 (Hidden policy)** erode consistency further.

---

### Recommended Rollout & Verification Metrics

1. **Immediate (stop collecting bad data):** Pause labeling, quarantine legacy records, and ship fixes **#1, #2, #3, and #4** together as release blockers.
2. **Next (throughput & calibration):** Ship **#5, #6, and #7**, then run a small calibration pilot (~30–50 overlapping tax records across reviewers) before resuming full shifts.
3. **Monitor in telemetry:**
   * **Left vs. right win rate** (should stay near 50/50 within sampling noise after randomization).
   * **Shortcut-vs-click rating distribution** and **hotkey events while textarea is focused** (target: `0`).
   * **Self-consistency on swapped-side duplicates** and **IAA (Krippendorff's alpha / weighted Cohen's kappa)** by tax topic.
   * **Shift-position drift:** compare rating entropy, tie/`both unacceptable` rate, median dwell time, and duplicate-rationale rate across quartiles of the 220-record shift (records 1–55 vs. 166–220).
   * **Median active seconds/record** and **Undo click rate** (sudden spikes flag confusing prompts or UI friction).
