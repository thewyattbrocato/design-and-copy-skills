*Assumed context: internal production evaluation for Redwood Tax Assist (high factual/compliance stakes alongside tone/clarity) over 220-record shifts.*

**What already works:** A side-by-side comparison layout with a written justification field is a reasonable starting structure for judging relative clarity and readability (though factual tax correctness should not rely on a single preference score alone). None of the seven implementation choices listed below should ship as specified.

Below are the defects ranked **worst-first by harm to dataset validity and throughput**, with concrete fixes.

---

### 1. Unblinded, fixed-side, visually asymmetric panes *(Critical — systematic bias)*
- **Why it harms the dataset:** Showing `Vendor-Alpha` vs. `InHouse-Beta` primes allegiance and expectation bias. Locking sides forever adds position bias and muscle memory. Giving the left card 60% width, bright white fill, and `16px` text vs. 40% width, tinted fill, and `13px` text makes the left option look primary and easier to read on every record. Because this bias pushes in the same direction across the entire dataset, it cannot be averaged out or cleaned up reliably post-hoc.
- **Concrete fixes:**
  - Strip vendor/model names, version tags, token counts, costs, and latencies before submission. Label panes neutrally as `Response A` and `Response B`.
  - Randomize left/right assignment per record using a server-side coin flip or stored seed, and keep the `A/B → candidate` mapping hidden from the client UI during live judging.
  - **Do not reveal model identity per item after Save** — item-level reveals teach reviewers surface tells (formatting quirks, citation styles, phrasing) and compromise blinding for the rest of the shift. Defer reveals to post-batch analysis or isolated calibration sessions.
  - Match pane geometry and styling identically: `grid-template-columns: 1fr 1fr` on wide screens (stacked on narrow screens), identical background surface, padding, font family, font size, line height, header weight, and scroll styling.
  - Pin the user prompt (and relevant tax year / jurisdiction context) clearly above both panes so reviewers do not judge fluency in isolation.
  - Store `presented_left_model`, `presented_right_model`, and the assignment seed server-side in the export so position effects can be audited after the batch closes.

---

### 2. Bare `1–7` radio scale, missing escape hatches, and single-scalar flattening *(Critical — structural invalidity & forced noise)*
- **Why it harms the dataset:**
  - Unanchored numbers (`1–7`) let every reviewer invent private definitions that drift across shifts, directly causing inconsistent labels.
  - No equal-quality option forces arbitrary winners on genuine ties.
  - No both-unacceptable option lumps double failures (e.g., two wrong tax answers) into fake winners or indistinguishable ties.
  - No exit for garbled prompts dumps broken/unjudgeable inputs into real model preference classes, poisoning training data.
  - For Redwood Tax Assist specifically, a single scalar lets writing polish silently average away factual tax or compliance errors.
- **Concrete fixes:**
  - Replace the bare `1–7` row with balanced, non-preselected verdict picks (`A is better`, `B is better`) paired with **behaviorally anchored** criteria describing observable qualities (not adjectives like "Good" or "Bad").
  - Separate factual/compliance risk from subjective preference: put **Tax Accuracy & Compliance / Safety** as its own binary pass/fail gate or dedicated multi-axis anchored rubric (using **3 observable tiers** — `Weak`, `Mixed`, `Strong` — per axis unless reviewers consistently distinguish more, in which case anchor *every* point, never endpoints only). Keep pairwise A/B preference for relative clarity, tone, and helpfulness.
  - Add a calm, visibly separated **escape-hatch row** beside the verdict controls (quieter visually than `Save`, never tucked into an overflow menu or lumped into `Other`):
    - `Tie` — valid prompt, both responses equivalent in quality.
    - `Both weak` — valid prompt, neither response is acceptable.
    - `Cannot judge` / `Skip` — garbled/corrupted prompt, missing context, truncated output, or unsupported language.
    - `Flag guideline gap` — valid prompt, ambiguous or conflicting policy rule.
  - Export each exit as its own distinct status code (`tie`, `both_weak`, `cannot_judge`, `guideline_gap`) so training pipelines filter out damaged rows and route guideline gaps to policy owners instead of penalizing models.

---

### 3. Unguarded global `a`, `b`, `n` key bindings *(Severe — active, silent corruption & throughput disruption)*
- **Why it harms the dataset:** Attaching bare `a`, `b`, and `n` listeners globally on `document` causes normal typing in the justification textarea to flip winners (`a`/`b`) and jump records (`n`) constantly. Paired with the mandatory 35-word textarea (#5) and instant no-Undo Save (#4), reviewers can corrupt records mid-sentence without realizing it. Mid-IME composition users hit misfires when selecting candidate characters.
- **Concrete fixes:**
  - Guard every global key handler before running any action: ignore editable targets, open dialogs/drawers with search inputs, active IME composition (`isComposing` or legacy `keyCode === 229`), modifier chords, and repeated submit keys (`event.repeat`).
  - Keep single-key bindings limited to frequent core verdict choices (e.g., `1`/`2` or `A`/`B` with compact keycaps displayed right on those buttons), and move rare exits or destructive actions off bare single letters. Avoid binding `n` without a modifier or explicit non-typing guard.
  - Display a short legend cue (*"Shortcuts pause while typing"*) plus a toggle allowing reviewers to disable single-key bindings altogether.

```js
function shouldIgnoreHotkey(event) {
  if (event.isComposing || event.keyCode === 229) return true;
  if (event.metaKey || event.ctrlKey || event.altKey) return true;

  const target = event.target;
  if (target instanceof HTMLElement) {
    if (target.closest('input, textarea, select, [contenteditable="true"], [role="dialog"]')) {
      return true;
    }
  }
  return false;
}

document.addEventListener('keydown', (event) => {
  if (shouldIgnoreHotkey(event)) return;
  if (event.key === 'n' && event.repeat) return; // prevent key-hold rapid advance
  // dispatch verdict/navigation shortcut
});
```

---

### 4. Instant auto-advance on Save with no Undo or grace window *(High — permanent mis-clicks & no recovery)*
- **Why it harms the dataset:** Any accidental click, misfired hotkey (#3), or error noticed the moment `Save` is pressed becomes permanent. Across 220 records, even occasional slips quietly inject unrecoverable label errors.
- **Concrete fixes:**
  - Show a compact, non-blocking confirmation cue after every Save naming the prior record (e.g., `#63 saved — Undo`) with enough grace window — or persistent "Undo last" control until the next Save — to catch accidental submissions.
  - Make **Undo** restore the exact previous record, selected verdict, rubric scores, escape hatch, and draft rationale for editing (and bind guarded `Cmd+Z`/`Ctrl+Z` outside text inputs if helpful).
  - Auto-save in-progress **draft state** when a reviewer pauses mid-record to check guidelines or returns to an item, so work is never dropped.
  - Avoid adding modal "Are you sure?" confirmations on every Save (which hurts throughput unnecessarily); rely on non-blocking Undo instead.

---

### 5. Mandatory 35-word justification minimum on every record *(High — throughput drag & boilerplate noise)*
- **Why it harms the dataset and throughput:** Enforcing 35 words on obvious winners dramatically slows a 220-record shift, increases fatigue, and trains reviewers to pad answers with copy-pasted filler just to unlock `Save` — burying genuinely informative edge-case notes. It also directly amplifies defect #3 by forcing heavy typing on 100% of items.
- **Concrete fixes:**
  - Make written justification **optional on clear wins** (`A is better` / `B is better` with no hard-fail flags).
  - Require a brief rationale **only where it adds diagnostic value**: `Tie`, `Both weak`, `Cannot judge` / `Skip`, `Flag guideline gap`, hard-fail / tax-accuracy flags, or disagreement adjudication.
  - Remove the arbitrary 35-word floor completely; replace it with a simple prompt asking for one concise sentence citing the specific tax error, omission, or tie-breaker (use non-empty trimmed validation when required). Reserve universal rationales strictly for small calibration pilots, not full production shifts.
  - Label the field clearly so reviewers know the rule at a glance (e.g., *"Optional for clear wins; required for Tie, Both weak, Cannot judge, or accuracy fails"*).

---

### 6. Policy examples buried in an external Notion wiki linked only in the footer *(Medium-High — consistency drift & context switching)*
- **Why it harms the dataset and throughput:** Leaving the screen to hunt through a footer-linked Notion page breaks visual comparison with the prompt and responses. Under shift load, reviewers guess from memory instead of checking boundary rules, driving disagreement on tax edge cases (e.g., outdated tax-year thresholds, hedged vs. fabricated advice, missing disclaimers).
- **Concrete fixes:**
  - Embed concise, searchable policy rules and worked boundary examples (*"Fail this / Do not fail this"*) inside a **collapsible inline drawer or narrow side panel**, reachable by both mouse and keyboard — never solely via an external link or vanishing hover tooltip.
  - Put a short decision checklist at the top of the drawer, followed by common tax-assist confusions and a **visible policy version stamp** so reviewers know when rules change.
  - Keep the Notion wiki link as secondary deep-reference reading rather than the only mid-shift lookup, and log `guideline_version` on every saved record so rubric edits can be tracked in analysis.

---

### 7. No count progress indicator or break reminder on 220-record shifts *(Medium — late-shift fatigue & drift)*
- **Why it harms the dataset and throughput:** Without concrete queue counts, reviewers cannot pace a 220-record shift, raising late-shift fatigue, rushing, and inconsistent standards between early and late records (worsening slip risk under defects #2 and #4).
- **Concrete fixes:**
  - Show an explicit **count progress indicator** (e.g., `64 / 220`) alongside an optional subtle progress bar — never a bare percentage alone.
  - Trigger calm, non-blocking **break reminders** at natural block intervals (e.g., every 50–75 records as a starting point, adjusted to your team's shift format) without nagging modal traps.
  - Do **not** add countdown timers, clicks-per-minute badges, or speed-linked streak counters that incentivize careless guessing on complex tax questions.

---

### Recommended rollout checks (not covered in the current spec)
- **Audit fields in export:** Include `presented_left_model`, `presented_right_model`, `verdict_status` (separating escape hatches from winners), `guideline_version`, and whether `Undo` / post-save edit was used.
- **Re-baseline skewed data:** Treat preference records gathered under the current fixed-side, asymmetric, unguarded UI as contaminated for model-ranking decisions until re-collected with blinded, randomized panes.
- **Check QA & independence:** If multiple reviewers label the same record, hide peer labels and identities until both submit independently; keep any calibration/QA check items visually indistinguishable from ordinary records (no canary badges).
