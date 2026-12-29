The tool has useful building blocks—a rationale field, keyboard navigation, and written policy docs—but the current spec actively corrupts every comparison and slows shifts down. Worse, defects #3, #4, and #5 form a live corruption loop: forcing 35 words of typing fires bare `a`/`b`/`n` hotkeys mid-sentence, and instant Save locks those misfires in permanently.

Below are the 7 defects ranked worst-first by harm to **dataset validity and throughput**, with concrete fixes.

---

### 1. Unblinded names, fixed side order, and asymmetric panes (Critical)
**Spec:** `Vendor-Alpha` on the left (60% width, bright white card, 16px font) vs. `InHouse-Beta` on the right (40% width, tinted card, 13px font); sides never change.

- **Harm:** Introduces systematic, directional bias on 100% of records that more volume cannot fix. Three cues stack in favor of `Vendor-Alpha`: brand/vendor expectation bias, fixed-position reading-order bias, and visual salience bias (wider, brighter, larger type looks more authoritative). The resulting win rate cannot separate model quality from layout.
- **Concrete fixes:**
  - Strip `Vendor-Alpha` and `InHouse-Beta` labels (plus any logos, token counts, cost, or latency metadata) before submit. Display neutral headers: `Response A` and `Response B`.
  - Randomize left/right placement per record via a server-side coin flip or stored seed, and keep the `side -> candidate` mapping out of the client UI/DOM until after submission (do not reveal model identity item-by-item during an active batch, or reviewers will memorize formatting tells and re-unblind later records). Defer reveals until the batch locks or separate calibration reviews.
  - Make both panes strictly symmetric: `grid-template-columns: 1fr 1fr` (stacking cleanly on narrow viewports), identical background, border, padding, header weight, font family, font size, line height, and scroll styling.
  - Pin the user's tax prompt above both panes so reviewers check exact constraints (tax year, filing status, jurisdiction) rather than fluency alone.

### 2. Bare 1–7 radio row with no anchors, no `Tie`/`Both weak`, and no garbled-prompt exit (Critical)
**Spec:** Single bare 1-to-7 radio row with no tier descriptions, no equal-quality option, no both-unacceptable option, and no exit for garbled prompts.

- **Harm:** Destroys construct validity and consistency across reviewers. Unanchored numbers invite private definitions that drift over a shift, and a single scalar lets polish/tone average away dangerous tax errors (wrong tax year, wrong deduction rule, fabricated citation). Omitting exits forces ties, double-failures, and broken inputs into fake winner picks.
- **Concrete fixes:**
  - **Match format to tax risk:** Separate hard accuracy/compliance failures from subjective preference. Either add a binary accuracy/compliance gate (`Pass` / `Hard fail` / `Unclear`) ahead of the pairwise pick, or use a compact multi-axis anchored rubric (e.g., *Tax Accuracy*, *Completeness*, *Clarity & Tone*) so polish cannot mask a wrong rule.
  - **Anchor every option with observable criteria (no bare numbers):** If keeping a relative pairwise scale, label each choice directly (e.g., `A clearly better`, `A slightly better`, `B slightly better`, `B clearly better`—neither pre-selected) with 1–2 line behavioral definitions (for absolute per-axis scoring, prefer 3 clearly anchored levels—*Weak / Mixed / Strong*—before trying 5 or 7, e.g., *Weak: wrong tax year, incorrect rule, or invented citation; Mixed: core rule accurate with a minor caveat omitted; Strong: accurate rule, scoped cleanly, clear next step*).
  - **Add visually separated escape hatches and operational exits** in a quieter secondary row beside the main verdict controls (never tucked into overflow menus or dumped into `Other` / `Tie`):
    - `Tie` — valid prompt, both responses genuinely equivalent in quality.
    - `Both weak` — valid prompt, neither response is acceptable (keeps failed pairs distinct from strong ties).
    - `Cannot judge / Skip` — garbled prompt, missing tax context, truncated output, or unsupported jurisdiction/language.
    - `Flag guideline gap` — valid prompt, policy is missing or ambiguous; route to rubric owners rather than model scoring.
  - Store each exit under its own status code in the export schema so downstream training/analysis drops broken prompts cleanly.

### 3. Unguarded global `a`, `b`, `n` shortcuts ignoring focus and IME (High)
**Spec:** Bare single-key bindings (`a`, `b`, `n`) attach globally to `document` without checking textarea focus or IME composition.

- **Harm:** Because `a`, `b`, and `n` appear in nearly every English sentence, typing inside the justification textarea silently flips ratings and fires premature record advances—and corrupts non-Latin/IME input mid-composition.
- **Concrete fixes:**
  - Guard the global keydown handler against text fields, dialogs, modifiers, active IME composition, and key repeat:
    ```js
    document.addEventListener('keydown', (e) => {
      if (e.isComposing || e.keyCode === 229) return;
      if (e.ctrlKey || e.metaKey || e.altKey) return;
      const el = e.target instanceof Element ? e.target : null;
      if (el && (el.closest('input, textarea, select') || el.isContentEditable)) return;
      if (document.querySelector('dialog[open], [role="dialog"][aria-modal="true"]')) return;
      if (shortcutsDisabled) return;

      if (e.key === 'n' && e.repeat) return; // guard repeat on advance/submit
      // dispatch shortcut action...
    });
    ```
  - Display compact keycaps directly on frequent core actions only, keep rare exits pointer-driven (or on distinct keys), show a calm status note (*Shortcuts pause while typing*), and offer a toggle to disable single-key shortcuts.
  - Verify with a regression check: typing `"a bad number"` and running an IME composition inside the textarea must not change the selected verdict or advance the record.

### 4. Instant Save advance with no Undo or grace window (High)
**Spec:** Clicking Save advances immediately to the next record with no Undo and no recovery window.

- **Harm:** Turns every mis-click and accidental keypress into permanent corrupted data. Reviewers either lose trust in the tool or leave known-wrong labels behind because fixing them requires manual engineering intervention.
- **Concrete fixes:**
  - Pair Save with a non-blocking Undo affordance naming the previously saved item (e.g., `#104 saved — Undo`) that stays visible long enough to catch a mis-click (or remains available as an `Edit previous` control until superseded).
  - Clicking Undo restores that exact record, verdict, exit status, and rationale text, and updates/supersedes the prior submission record cleanly (no duplicate rows).
  - Maintain draft state on the current record so opening guidelines or pausing mid-item does not wipe partial work.
  - Debounce Save / ignore `event.repeat` during transition to prevent accidental double-submission.

### 5. Mandatory 35-word justification on every record (High–Medium)
**Spec:** Save stays disabled until the reviewer writes at least 35 words, even on obvious winners.

- **Harm:** Drags down per-item throughput across 220-record shifts and degrades validity: reviewers pad obvious items with boilerplate copy-paste filler just to unlock Save, accelerating fatigue and multiplying exposure to defect #3 (`a`/`b`/`n` firing while typing).
- **Concrete fixes:**
  - Remove the blanket 35-word minimum. Make written justification **optional** on straightforward `A is better` / `B is better` picks.
  - Require **one concise diagnostic sentence** (no arbitrary multi-sentence word floor) only where it carries signal: `Tie`, `Both weak`, `Cannot judge / Skip`, `Flag guideline gap`, hard-fail tax-accuracy marks, and disagreement adjudication.
  - Reserve all-item required rationales strictly for small calibration pilots when aligning new reviewers or testing a revised rubric.
  - Optionally add lightweight one-click reason chips (e.g., *Wrong tax rule*, *Outdated year*, *Missing caveat*, *Hallucinated citation*, *Unclear wording*) to capture structured signal on routine items without hurting speed.

### 6. Policy examples only in an external Notion wiki link (Medium)
**Spec:** Guidelines and worked examples live only behind a footer link to Notion.

- **Harm:** Leaving the tab breaks context against the prompt and responses, so reviewers skip checking borderline tax rules mid-shift and guess from memory—causing silent drift across reviewers and whenever policy changes.
- **Concrete fixes:**
  - Keep concise, searchable rules in a **collapsible inline drawer or side panel** reachable by mouse and keyboard (never solely an external link or vanishing hover tooltip).
  - Lead with a quick decision checklist, short paired boundary examples (*Prefer / Do not prefer*, *Hard tax error vs. acceptable general caveat*), and a visible version stamp so reviewers know when rules changed.
  - Keep the 1–2 line behavioral anchor inline directly under each rating option, and demote the full Notion link to secondary archival reference for deep dives.

### 7. 220-record shifts with no progress count or break reminder (Medium)
**Spec:** Reviewers work through 220-record shifts with zero count progress indicator or break cue.

- **Harm:** Blind long shifts hide remaining workload and drive progressive fatigue, accelerating late-shift rushing and careless satisficing across the final portion of each batch.
- **Concrete fixes:**
  - Show a concrete count progress indicator (e.g., `64 / 220`, optionally paired with a subtle bar)—not just a percentage or blank header.
  - Add a gentle, non-blocking break reminder at paced intervals (for example, every 50–75 records as a starting point; tune with ops) with clean pause/resume that preserves current draft state.
  - Avoid countdown timers, streak badges, or clicks-per-minute incentives that reward rushing on ambiguous items.

---

### Before running the next batch
- **Quarantine existing skewed records:** Do not pool preferences collected under the unblinded asymmetric spec with newly blinded data; re-evaluate a blinded sample before acting on `Vendor-Alpha` vs. `InHouse-Beta` comparisons.
- **Verify consistency independently:** If you assign multiple reviewers to check consistency, keep peer labels and identities hidden until both submit, keep any benchmark/calibration check items visually indistinguishable from live items, and adjudicate disagreements with neutral aliases (`Annotator 1`, `Annotator 2`) and no pre-filled verdict.
- **Preserve clean export metadata:** Emit distinct fields for `response_side_map` (hidden during labeling), `verdict_or_exit_status` (`a`, `b`, `tie`, `both_weak`, `cannot_judge`, `guideline_gap`), `hard_fail_flags`, and `rubric_version` so analytics can isolate model failures from damaged prompts and policy gaps.
