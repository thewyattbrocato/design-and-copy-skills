### What’s worth keeping

Pairwise side-by-side comparison (for relative clarity and tone), having a justification box (for edge cases), and offering keyboard shortcuts (for throughput) are all sound instincts once fixed.

> *Scope assumption:* Because Redwood Tax Assist answers tax questions, factual/regulatory accuracy and required caveats matter alongside tone, and the current `Vendor-Alpha` vs. `InHouse-Beta` dataset should be treated as confounded—side, brand label, width, tint, and font size all favor `Vendor-Alpha` at once and cannot be cleanly separated after collection.

---

### Findings, ranked worst-first

#### 1. Unblinded, fixed-side, visually asymmetric comparison panes
**Severity:** Critical · **Primary harm:** Dataset validity

- **Why it breaks the data:** Exposing `Vendor-Alpha` vs. `InHouse-Beta` before submission introduces brand/confirmation bias. Never swapping sides locks position bias directly onto model identity. Worse, giving `Vendor-Alpha` a 60%-wide bright white card in 16px text while squeezing `InHouse-Beta` into a 40%-wide tinted card in 13px text creates a strong readability and authority imbalance—especially punitive for dense tax rules, numbers, citations, and phase-out tables.
- **Concrete fixes:**
  - Strip all vendor names, model versions, logos, latencies, token counts, and costs before submission; label panes neutrally as `Response A` and `Response B`.
  - Randomize left/right assignment **per record on the server** using a stored seed, and keep the `A/B → candidate` mapping hidden from the client UI during labeling.
  - Hold back model-identity reveals until the **entire batch closes** (never item-by-item right after Save, or reviewers learn phrasing/formatting tells mid-batch).
  - Match pane geometry identically: `grid-template-columns: 1fr 1fr` (stacking cleanly on narrow viewports), identical background tint, border, padding, font family, font size (e.g., 15–16px for both), line height, line measure (`60–75ch` starting point), header weight, and scroll styling.
  - Pin or keep the user prompt (and any tax-year/jurisdiction metadata) clearly visible above both panes so reviewers check constraints rather than fluency alone.
  - Isolate existing records collected under this layout so they do not contaminate newly blinded preference runs.

---

#### 2. Unguarded global single-key shortcuts (`a`, `b`, `n`)
**Severity:** Critical · **Primary harm:** Dataset validity & throughput

- **Why it breaks the data:** Attaching bare `a`, `b`, and `n` listeners globally to `document` without checking focus or IME state collides directly with the mandatory 35-word justification textarea. Nearly every English sentence explaining a tax answer contains `a`, `b`, and `n`, so typing a rationale silently flips winner selections, fires whatever action `n` maps to mid-sentence, breaks IME composition, and stalls reviewers—compounded further by having no Undo.
- **Concrete fixes:**
  - Guard every global shortcut listener before handling bare keys:
    ```js
    function shouldIgnoreShortcut(event) {
      if (event.defaultPrevented) return true;
      if (event.isComposing || event.keyCode === 229) return true; // active IME
      if (event.ctrlKey || event.metaKey || event.altKey) return true; // OS/browser shortcuts
      const target = event.target instanceof Element ? event.target : document.activeElement;
      if (!target) return false;
      return Boolean(
        target.closest('input, textarea, select, [contenteditable="true"], [contenteditable=""], [role="dialog"], dialog')
      );
    }
    ```
  - Suppress `event.repeat` on submit/advance/undo actions so a held key cannot blow through multiple records.
  - Show compact keycaps directly on the primary buttons (matching the updated neutral labels, not vendor letters), add a short inline cue (*“Shortcuts pause while typing”*), and include a toggle to turn bare single-key shortcuts off.

---

#### 3. Bare 1-to-7 radio scale with no behavioral anchors, tie, both-unacceptable, or bad-input exit
**Severity:** High · **Primary harm:** Dataset validity

- **Why it breaks the data:** A bare 1–7 row forces reviewers to invent private definitions that drift across a shift (e.g., what distinguishes `2` from `3`, or what `4` means). Without `Tie`, equivalent pairs turn into fake preference noise. Without `Both unacceptable`, prompts where both responses give wrong or unsafe tax advice force a bad answer to be recorded as a “winner.” Without an operational exit, garbled prompts and truncated inputs get dumped into real preference data.
- **Concrete fixes:**
  - Replace the bare 1–7 row with **two visually distinct control groups**, neither pre-selected:
    1. **Primary judgment (anchored):** Start with a **3-way preference** (`A is better`, `Tie`, `B is better`) when batches are large and speed matters—or a **5-point anchored scale** (`A clearly better`, `A slightly better`, `Tie`, `B slightly better`, `B clearly better`) only if every point has a distinct, observable rule reviewers apply consistently. Because Redwood Tax Assist carries factual/compliance stakes, pair stylistic preference with either a **binary pass/fail hard-fail gate** or a **multi-axis anchored rubric** (*Tax Accuracy & Citation Fidelity*, *Completeness & Caveats*, *Tone & Clarity*) using 3 observable tiers (`Weak` / `Mixed` / `Strong`) so fluent writing never averages away a wrong tax rule.
       - *Illustrative accuracy anchor template (for tax policy owners to finalize):* **Weak** — states an incorrect rule/limit, fabricates a form line or citation, or omits a required eligibility condition; **Mixed** — core conclusion is right, with a minor omission or imprecise wording that does not change the outcome; **Strong** — accurate rule, exact conditions/exceptions, clear tax-year/jurisdiction framing, and zero invented details.
    2. **Secondary exit row** (quieter than Save, always visible beside the controls rather than tucked into an overflow menu):
       - `Both unacceptable` — valid prompt, both responses fail the minimum bar (never collapse into `Tie`, which mixes strong ties with double failures).
       - `Cannot judge / Skip` — garbled prompt, truncated response, missing jurisdiction/tax-year context, or unsupported language.
       - `Flag guideline gap` — valid prompt where policy does not resolve an edge case, routed to rubric owners.
  - Export each outcome with its **own status code** (e.g., `pref_a`, `pref_b`, `tie`, `both_unacceptable`, `skip_invalid_input`, `flag_guideline_gap`) so downstream training pipelines exclude damaged prompts and keep `both_unacceptable` separate from `tie`.

---

#### 4. Instant auto-advance on Save with no Undo or grace window
**Severity:** High · **Primary harm:** Dataset validity & throughput

- **Why it breaks the data:** Any mis-click, hotkey misfire, or second-thought catch right after clicking Save becomes permanent noise. Knowing mistakes are irreversible slows cautious reviewers down while letting accidental errors from fast reviewers silently enter the dataset.
- **Concrete fixes:**
  - Keep instant transition calm, **paired with a non-blocking Undo affordance** naming the just-saved record (e.g., `Record #42 saved — Undo`) that stays visible long enough to catch slips, instead of adding a blocking confirmation modal to every item.
  - Clicking Undo (or triggering an Undo shortcut outside text fields) restores the exact prior record, its original randomized A/B side assignment, selected judgment/exits, and rationale text, and cleanly marks the prior save as revised/superseded in the backend log.
  - Save in-progress drafts automatically if you add multi-axis scoring so reviewers can inspect guidelines or pause mid-record without losing selections.

---

#### 5. Mandatory 35-word justification on every record
**Severity:** Medium–High · **Primary harm:** Throughput & indirect dataset validity

- **Why it breaks the data:** Requiring 35 words even on obvious winners slows every straightforward item, pushes reviewers to paste filler boilerplate to unlock Save, accelerates fatigue across a 220-record shift, and degrades attention on the actual rating decision (while triggering Finding #2 on every typed sentence).
- **Concrete fixes:**
  - Make rationale **optional** on clear wins and clean passes.
  - Require a **short rationale** (one concise sentence citing the concrete flaw, rule, or tie-breaker—no word-count minimum) only where it carries diagnostic value: `Tie`, `Both unacceptable`, `Cannot judge / Skip`, `Flag guideline gap`, and hard-fail accuracy/safety flags. Reserve mandatory all-item rationales strictly for small initial calibration pilots.
  - Add optional quick-reason tags (e.g., *Incorrect rule/limit*, *Wrong tax year*, *Missing caveat*, *Fabricated citation*, *Incomplete steps*) so reviewers log structured error signals faster than writing prose.

---

#### 6. Policy examples buried only in an external Notion wiki link
**Severity:** Medium · **Primary harm:** Dataset validity & throughput

- **Why it breaks the data:** Leaving the labeling screen to open a Notion wiki breaks flow and context. Under shift load, reviewers guess from memory instead of opening the footer link, causing silent drift on boundary cases (jurisdiction limits, outdated tax-year rules, when to mark `Both unacceptable` vs. `Tie`, and how to handle missing caveats).
- **Concrete fixes:**
  - Add a **collapsible inline guidelines drawer or side panel** reachable by click and keyboard toggle without navigating away from the active record.
  - Lead with a compact mid-shift decision checklist (e.g., check prompt validity → check factual/compliance hard fails → compare completeness and clarity), followed by short *“Prefer this / Do not prefer this”* boundary examples for frequent confusions.
  - Display a visible **guideline version stamp** inside the drawer so reviewers spot rule updates; keep Notion linked inside the drawer only as the long-form archive.

---

#### 7. 220-record shifts with no count progress indicator or break reminder
**Severity:** Medium · **Primary harm:** Throughput & late-shift validity

- **Why it breaks the data:** Long shifts with no visible finish line or pacing cue invite fatigue, uneven judgment quality between early and late records, and blind slogging.
- **Concrete fixes:**
  - Show a **concrete count progress indicator** (e.g., `64 / 220` plus an optional subtle progress bar), never just a bare percentage or blank header.
  - Insert **gentle, non-blocking break reminders** between blocks (for example, every 50–75 records as a starting point, or configurable per shift policy) with draft/queue state preserved—no nagging modal interruptions, streak badges, countdown timers, or clicks-per-minute targets that reward rushing.
  - Shuffle record order across shifts and split 220-record queues into smaller sub-batches so fatigue never clusters on one slice of the prompt distribution.

---

### Suggested rollout order

1. **Before collecting another batch (validity blockers):** Fix Findings #1 (blinding, per-record randomization, symmetric panes, pinned prompt, deferred reveals), #2 (guarded hotkeys + IME check), #3 (anchored rubric/preference + separated `Both unacceptable` / `Cannot judge` / `Flag guideline gap` exits & export codes), and #4 (non-blocking Undo).
2. **Same release or immediately after (throughput & consistency):** Fix Findings #5 (diagnostic-only concise rationales + quick-reason tags), #6 (inline guidelines drawer with version stamp), and #7 (`X / 220` counter + soft block break reminders).
3. **Run a small calibration check** with a blinded batch before reopening full 220-record shifts to verify reviewers consistently apply the new anchors and exit rules.
