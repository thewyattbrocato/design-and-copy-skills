**What to keep:** Pairwise side-by-side grading, rationale capture, and keyboard shortcuts are sound instincts for evaluating support responses; the noise and skew come from how they are wired together.

Below are the 7 defects ranked worst-first by harm to dataset validity and reviewer throughput, followed by the concrete fix for each.

---

### 1. Unblinded, fixed-side, visually asymmetric comparison panes *(Critical — systemic directional bias)*
**Why it’s #1:** Every single item in the dataset is pushed in the same direction by three stacked cues:
- **Brand/expectation bias:** Exposing `Frontier-v4` vs `Our-Model-v2` tells reviewers which answer is supposed to be better.
- **Position bias:** Never randomizing left/right order bakes any reading-order habit directly into model win rates.
- **Visual hierarchy bias:** Giving the left card more width (56% vs 44%), larger type (15px vs 13.5px), and a clean white surface versus a tinted narrower card makes `Frontier-v4` look more authoritative before a word is read.

**Fix:**
- Replace model names (and strip any version tags, latency, token counts, or cost figures) with neutral labels: `Response A` and `Response B`.
- Randomize left/right assignment per record using a server-side coin flip or stored seed, and keep the `A/B -> model` mapping hidden from the client UI until submission.
- Hold back item-level model reveals until the entire blind batch closes (or inside a separate calibration session). Announcing winners after each click teaches reviewers surface tells for the rest of the batch.
- Make both containers strictly identical: `grid-template-columns: 1fr 1fr` (stacking cleanly on narrow viewports), identical font family, font size, line height, padding, background surface, header weight, and scroll behavior. Keep the customer prompt pinned or clearly visible above both panes.

---

### 2. Bare 1–10 slider with no anchors, `Tie`, `Both Bad`, or `Skip` *(Critical — forced noise & polluted classes)*
**Why it’s #2:** A bare scalar forces invalid signals and drops real distinctions across the batch:
- **Scale drift:** With no observable definitions for `1`–`10`, reviewers invent private scales that shift across a shift and disagree across reviewers.
- **Hidden hard failures:** For a payments support assistant like Bramble Pay, a single preference number lets polite wording mask wrong refund rules, policy violations, or hallucinated fee details.
- **Forced false winners:** Without `Tie` or `Both weak`, equivalent answers and doubly broken answers both get recorded as wins for one model. Without `Skip`, corrupted, truncated, unsupported-language, or missing-context prompts contaminate real preference data.

**Fix:**
- Replace the 1–10 slider with a balanced verdict row (nothing pre-selected):
  - **Winner picks:** `A is better` · `B is better`
  - **Valid non-winner exits:** `Tie` (both genuinely equal on a valid prompt) · `Both weak` / `Both bad` (valid prompt, neither meets the support bar)
- Place **operational exits** in a visually distinct secondary row beside the verdict controls (quieter than Submit, never buried in a menu or folded into `Other` or `Tie`):
  - `Cannot judge / Skip` (malformed prompt, missing context, truncated output, unsupported language, corrupted record)
  - `Flag guideline gap` (valid item where scoring rules leave an edge case unresolved)
- Export each exit with its own status code so training/eval pipelines exclude corrupted rows and route guideline gaps to rubric owners instead of counting them as model losses or ties.
- Where absolute quality matters alongside preference—especially factual accuracy and payment-policy compliance—split them out as a binary hard-fail gate (`Pass` / `Fail` / `Unclear / Escalate`) or a **3-point behaviorally anchored rubric** (`Weak` / `Mixed` / `Strong`) with 1–2 line observable criteria directly under each label. Only use a 5-point scale if every single point has a distinct, observable definition reviewers reliably tell apart.

---

### 3. Unguarded global `window` shortcuts (`1`, `2`, `s`, `r`) *(Critical — silent corruption on nearly every item)*
**Why it’s #3:** Because the tool currently forces 40+ words of typing on every item, normal support explanations routinely contain `s`, `r`, `1`, and `2` (*"refund"*, *"response"*, *"step 1"*, *"2 days"*, *"status"*). Listening blindly on `window` lets ordinary typing silently flip selections, trigger submit/skip, or reset state mid-sentence—injecting bad data continuously and colliding directly with issue #4.

**Fix:**
- Guard the global `keydown` handler so single-key shortcuts never fire while typing, composing, holding modifiers, or holding down a key:
  ```js
  window.addEventListener("keydown", (event) => {
    if (event.isComposing || event.keyCode === 229) return;
    if (event.metaKey || event.ctrlKey || event.altKey) return;
    const target = event.target;
    if (target instanceof Element && target.closest(
      'input, textarea, select, [contenteditable="true"], [role="dialog"], dialog'
    )) return;
    if (event.repeat && (event.key === "s" || event.key === "Enter")) return;
    // handle shortcuts here
  });
  ```
- Show compact keycaps directly on frequent action buttons (`1`, `2`, etc.), keep rare actions off single-key bindings, add a subtle note (*"Shortcuts pause while typing"*), and offer a toggle to disable single-key shortcuts altogether.

---

### 4. Immediate auto-advance on Submit with no Undo or grace period *(High — irreversible error lock-in)*
**Why it’s #4:** Any misclick, misread prompt, or misfired hotkey becomes permanent database corruption the instant Submit fires. Reviewers cannot recover even when they catch a mistake a second later, locking in noise from issues #2 and #3.

**Fix:**
- Keep advancement fast, but pair every Submit with an immediate, non-blocking Undo affordance naming the previously saved item (e.g., `Item #42 saved — Undo`), visible long enough to catch slips (and/or backed by a brief grace period or editable window before the batch locks).
- Clicking Undo should restore that exact record with its prior verdict, exit/flags, and written rationale ready to revise.
- Save in-progress draft state if a reviewer pauses mid-record to check a rule or step away.

---

### 5. Forced 40-word minimum explanation on every item *(High — primary throughput drag & fatigue multiplier)*
**Why it’s #5:** Requiring 40+ words on obvious wins stalls reviewer throughput across 250-item blocks, pressures reviewers into copy-pasting boilerplate filler just to unlock Submit (destroying the signal value of rationales), accelerates fatigue-driven rushing on the actual verdict, and increases how often reviewers trigger the unguarded `s`/`r`/`1`/`2` shortcuts.

**Fix:**
- Make written rationales **optional** on clear wins (`A is better` / `B is better` with no flags).
- Require one concise sentence citing the specific flaw, policy issue, or tie-breaker **only where rationales carry diagnostic signal**: `Tie`, `Both weak`, `Cannot judge / Skip`, `Flag guideline gap`, policy/safety hard-fails, or adjudication disagreements.
- Reserve universal written rationales only for small calibration pilots.

---

### 6. Scoring instructions hidden behind an external Confluence link *(Medium–High — rubric drift & broken context)*
**Why it’s #6:** Pushing rules to a separate tab pulls reviewers away from the prompt and responses during long shifts. On Bramble Pay edge cases (refund eligibility, dispute timelines, verification wording), reviewers quickly stop checking Confluence and grade from memory or personal intuition.

**Fix:**
- Put concise, searchable scoring rules in a **collapsible inline drawer or side strip** reachable by both mouse and keyboard directly beside the panes (never rely solely on an external wiki link or vanishing hover tooltips).
- Include: a short decision checklist at the top, 1–2 line observable anchors, worked boundary examples (*"Label this / Do not label this"*), and a visible version stamp so reviewers notice rule updates. Keep the Confluence link inside the drawer only as secondary archival reading.

---

### 7. No progress counter or break indicator during 250-item blocks *(Medium — late-block fatigue decay)*
**Why it’s #7:** Running 250 items blind gives reviewers no sense of remaining work or pacing, compounding fatigue across a long session (especially alongside forced explanations) and eroding focus late in the block.

**Fix:**
- Show an explicit item counter (e.g., `42 / 250`, paired optionally with a subtle bar rather than a bare percentage).
- Insert a quiet, non-blocking break cue after reasonable sub-blocks—for example, every 50–75 items as a starting point.
- Avoid modal nagging, countdown timers, streak badges, or clicks-per-minute targets, which incentivize guessing over accurate judgment.

---

### Suggested rollout order
1. **Fix before collecting another label:** #1 (blind + randomize + symmetric panes), #2 (anchored verdict + `Tie` / `Both weak` / `Cannot judge` / `Flag guideline gap` exits), and #3 (focus/IME-guarded hotkeys). Existing data gathered under #1–#3 should not be trusted for model selection.
2. **Fix immediately after to stop permanent slips and recover throughput:** #4 (Undo + draft state) and #5 (conditional 1-sentence rationale).
3. **Polish for shift consistency:** #6 (inline guidelines drawer) and #7 (queue counter + gentle break cues).
