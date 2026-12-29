**What to keep:** Pairwise comparison fits subjective support-reply quality (tone, clarity, helpfulness), keyboard shortcuts help speed up repetitive grading, and written rationales add real diagnostic value when targeted. The problem is how this spec executes all three—creating a **compounding failure loop** on top of systemic layout bias: mandatory 40-word typing on every item forces reviewers through unguarded `window` hotkeys (`1`, `2`, `s`, `r`), and instant submit with no Undo permanently locks in any stray keypress.

**Ranking order (worst-first):** confounded systemic bias across all records, then forced/corrupted inputs and silent active overwrites, then irreversible error locking, then high-friction throughput drag and drift, then late-block fatigue.

---

### 1. Unblinded, fixed-side, visually asymmetric panes (`Critical — Validity`)
- **Problem:** Exposing `Frontier-v4` and `Our-Model-v2` before submission introduces brand/version anchoring, and fixing left/right order introduces position bias. Pairing that with a 56% wide white card at 15px on the left and a 44% wide tinted card at 13.5px on the right visually signals that the left response is primary and authoritative. Because model identity, side, width, background tint, and font size are 100% confounded, the skew affects every row and cannot be separated or corrected statistically after collection.
- **Fix:**
  - Strip model names, version strings, vendor tags, costs, token counts, and latencies before submission; label panes neutrally as `Response A` and `Response B`.
  - Randomize A/B placement per item with a server-side coin flip / stored seed, keeping the `A → candidate` mapping out of the client UI during live grading.
  - **Hold back item-by-item post-submit reveals** during an active batch (revealing the winner teaches reviewers surface tells like formatting habits and breaks blinding for remaining items). Defer reveals until the batch closes or to separate calibration sessions.
  - Match container geometry and styling identically: `grid-template-columns: 1fr 1fr` (stacking cleanly on narrow screens), same font family, font size, line height, padding, background tone, header weight, and scroll behavior. Keep the customer prompt/context clearly visible above both panes.

---

### 2. Bare 1–10 slider with no anchors and no escape hatches (`Critical — Validity`)
- **Problem:**
  - A bare 1–10 scale forces reviewers to invent private definitions that drift within and across shifts, producing noise rather than calibrated preference.
  - With no `Tie`, `Both Bad`, or `Skip` / `Cannot judge`, forced choices fabricate confident-looking winners on equivalent replies, double-failures, and corrupted prompts—polluting both evaluation metrics and training labels with bad data.
  - For **Bramble Pay's customer-support assistant**, a single scalar also lets polite tone average away critical defects (wrong refund/fee rules, missed verification steps, fabricated policies, or account/security errors).
- **Fix:**
  - Replace the 1–10 slider with balanced, non-preselected categorical picks (`A is better`, `B is better`). If you need absolute quality scoring—especially for factual/policy accuracy, completeness, and safety—use a **binary pass/fail gate** for hard policy/safety failures plus a **multi-axis rubric** with **3 observable tiers** (`Weak`, `Mixed`, `Strong`) and a 1–2 line behavioral description under each axis (e.g., citing concrete errors like missing a required refund condition rather than vague labels like `Bad / Okay / Good`). Only use 5 levels if reviewers can reliably tell every point apart. Keep hard-fail gates separate instead of averaging them into a total score.
  - Add a visually quieter, always-visible secondary row beside the verdict controls (not buried in an overflow menu, and never mapped into a real class like `Other`):
    - **`Tie`** — valid prompt where both responses are genuinely equivalent.
    - **`Both weak`** (or `Both fail`) — valid prompt where neither response is acceptable (keeps weak ties distinct from strong ties in analytics).
    - **`Cannot judge` / `Skip`** — malformed prompt, missing context, truncated reply, unsupported language, or corrupted input (export with its own status code so pipelines drop broken rows).
    - **`Flag guideline gap`** — valid item where the rubric does not resolve an edge case (route to rubric owners separately from model errors).

---

### 3. Unguarded global `window` hotkeys (`1`, `2`, `s`, `r`) (`Critical — Validity & Integrity`)
- **Problem:** Because the spec forces a 40-word rationale, reviewers regularly type `s`, `r`, `1`, and `2` (dates, amounts, "status", "refund", "card"). Global listeners fire mid-sentence, silently flipping verdicts, skipping items, or triggering resets/submits without the reviewer noticing.
- **Fix:**
  - Guard the `keydown` listener against editable elements, open dialogs/modals, modifier combos, IME composition, and key repeat:
    ```js
    window.addEventListener('keydown', (e) => {
      if (!shortcutsEnabled) return;
      if (e.isComposing || e.keyCode === 229) return;
      if (e.ctrlKey || e.metaKey || e.altKey) return;
      const el = e.target;
      if (
        (el instanceof HTMLElement && el.isContentEditable) ||
        (el instanceof Element &&
          el.closest('input, textarea, select, dialog, [role="dialog"], [aria-modal="true"]'))
      ) {
        return;
      }
      if (e.repeat) return; // blocks repeated skip/submit when a key is held
      // handle guarded bindings
    });
    ```
  - Put compact numbered keycaps (`1`, `2`, `3`, `4`) only on the core high-frequency verdict buttons (`A is better`, `B is better`, `Tie`, `Both weak`); keep destructive or rare operational exits (`Skip`, `Flag guideline gap`, reset) off bare single letters like `s`/`r` (or give them explicit modifier/pointer controls) so stray taps cannot discard items.
  - Display a short inline note (*"Shortcuts pause while typing"*) and provide a toggle to turn single-key bindings off.

---

### 4. Immediate Submit with no Undo or grace period (`High — Integrity & Validity`)
- **Problem:** Auto-advancing irreversibly converts every mis-click, double-tap, or stray shortcut into permanent dataset noise—forcing reviewers to either absorb known errors or ping engineers to patch the database.
- **Fix:**
  - Never auto-advance on a verdict click alone; require explicit Submit (and suppress `event.repeat` on the submit key).
  - Show a persistent, non-blocking **Undo** affordance naming the previously saved item (e.g., `Item #63 saved — Undo`) long enough to catch mistakes, restoring the exact prior selection, rubric scores, and rationale for editing.
  - Add an `Edit previous` link for unsealed items in the current session, plus **automatic draft saving** for in-progress items so stepping away or checking a guideline never loses partial work.

---

### 5. Mandatory 40-word rationale on every item (`High — Throughput & Signal`)
- **Problem:** Requiring 40 words on obvious wins slows review severely, drives copy-pasted boilerplate filler just to unlock Submit, adds fatigue, and maximizes exposure to the unguarded typing bug above.
- **Fix:**
  - Remove the 40-word floor entirely.
  - Make written rationales **optional** on clear wins and clean passes.
  - Require only a **short rationale** (one concise sentence citing the specific flaw or tie-breaker—no padded minimum) on high-signal outcomes: `Tie`, `Both weak`, `Cannot judge` / `Skip`, `Flag guideline gap`, and policy/safety hard fails. Optional quick-tag chips (e.g., *Wrong policy/fee*, *Missing step*, *Fabricated detail*, *Tone*) capture structured failure reasons faster than free text.
  - Limit mandatory all-item rationales to small, time-boxed calibration pilots.

---

### 6. Guidelines trapped in an external Confluence doc (`High — Validity & Drift`)
- **Problem:** Sending reviewers away from the grading canvas via `View full guide` breaks context, discourages checking edge cases under time pressure, and leaves reviewers guessing from memory when Bramble Pay policy nuances come up—creating inconsistent standards across reviewers and over time.
- **Fix:**
  - Replace the external-only link with a **collapsible inline guidelines drawer or narrow side strip** reachable by both mouse and keyboard (never exclusively an external wiki link or vanishing hover tooltip). Keep Confluence linked inside the drawer only as secondary reference.
  - Organize it for mid-shift scanning:
    - 1–2 line observable anchor directly beneath each scoring axis/option on the main screen.
    - A short decision order at the top of the drawer (e.g., hard policy/safety failures before tone preferences).
    - Concrete boundary examples (*"Choose A vs. Tie"*, *"Both weak vs. Skip"*).
    - A visible **rubric version stamp** logged with each exported judgment so rule changes stay traceable.

---

### 7. No counter or break indicator during 250-item blocks (`Medium — Fatigue & Late-Block Validity`)
- **Problem:** Grading 250 support replies with no sense of remaining work or pacing invites fatigue, rushing, and silent quality decay toward the end of a block—making late-block judgments noisier than early-block ones.
- **Fix:**
  - Show concrete queue counts (`42 / 250` paired with a subtle progress bar, never a bare percentage alone).
  - Add a calm **Save & pause** action and gentle, non-modal break reminders at sensible checkpoints (for example, every 50–75 items as a starting point, or split 250-item assignments into shorter sessions).
  - Avoid countdown timers, streak badges, or items-per-hour targets, which push reviewers to guess quickly on ambiguous replies.

---

### Before relaunching
- **Quarantine existing data:** Mark rows collected under the current spec as pilot/confounded and exclude them from clean post-fix comparisons rather than pooling them with re-graded data.
- **Run a short calibration pass first:** After shipping blinding, symmetry, anchored exits, inline rules, Undo, and guarded shortcuts, run a small pilot batch to confirm reviewers interpret the `Tie`, `Both weak`, `Skip`, and Bramble Pay hard-fail rules consistently before opening full queues.
