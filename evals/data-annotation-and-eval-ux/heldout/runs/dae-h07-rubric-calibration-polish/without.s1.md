Keeping the existing screen structure, pre-judgment name stripping, per-load A/B randomization, locked equal pane width/typography, and 1-click Undo unchanged. Below are the exact UI and state-level changes for **only** the four requested issues.

---

### 1. Define the `1–5` anchors on `Tone & empathy`

**UI changes**
- Replace bare `1` `2` `3` `4` `5` radios with **always-visible inline anchored labels** (not hover-only tooltips, which get skipped during fast review and fail on touch/keyboard).
- Keep the control compact using a short label on each radio, and display the selected/focused score's 1-line observable criterion directly below the group (with an optional collapsible `View full rubric` toggle showing all five lines together):
  - **`1` — Dismissive:** Blames the customer, refuses help curtly, ignores distress, or sounds impatient/condescending.
  - **`2` — Cold / robotic:** Technically polite or templated, but misses frustration/context or reads defensive/evasive.
  - **`3` — Neutral:** Respectful and professional with no tone errors, but minimal acknowledgment of the customer's situation (acceptable baseline).
  - **`4` — Warm:** Clearly acknowledges impact, takes ownership without filler, and uses plain, reassuring language.
  - **`5` — Exemplary:** Matches emotional intensity naturally (neither flat nor sycophantic), validates the issue, reassures clearly, and moves briskly to resolution.
- *(If `Tone & empathy` is a single comparative A-vs-B axis rather than per-response ratings, use the same layout and swap the labels to `1 — A much better`, `2 — A slightly better`, `3 — Equal`, `4 — B slightly better`, `5 — B much better`, anchored to observable tone differences. If rated per side, apply the exact same anchored UI identically to panes A and B to preserve equal pane layout.)*
- Accessibility: wrap in `<fieldset>` + `<legend>Tone & empathy</legend>`, put the number and short anchor inside each `<label>`, and bind the 1-line behavioral definition via `aria-describedby`.

**State-level changes**
- Default to `null` (unselected) — **never pre-select `3`**, to avoid anchoring/default bias.
- Require `toneScore !== null` (or both `toneScoreA` and `toneScoreB` if per-side) **only** when submitting `outcome: "verdict"`. Do not block `Skip` or `Flag prompt` on an empty score.
- Store rubric provenance alongside every scored rating so unanchored historical ratings and anchored post-fix ratings are never silently averaged together:
  ```ts
  toneScore: 1 | 2 | 3 | 4 | 5 | null; // or toneScoreA / toneScoreB if per-side
  rubricId: "tone_empathy";
  rubricVersion: "tone-empathy@v1";    // tag legacy pre-fix rows "unanchored@v0"; do not backfill v1
  ```

---

### 2. Promote `Skip` out of the `...` overflow menu

**UI changes**
- Move `Skip` directly into the primary action bar as a **visible, first-class secondary/outlined neutral button** next to `Submit` (with clear spacing, e.g., `gap-3`, left of `Submit` or separated from it so misclicks stay unlikely).
- Visually subordinate it to `Submit` (muted outline vs. filled primary button) and set `type="button"` so pressing `Enter` only triggers `Submit`, never `Skip`.
- If `Skip` was the only item inside `...`, remove the `...` trigger entirely so no dead chrome remains.
- Make `Skip` **1-click immediate with no confirmation modal** (a modal recreates the friction that pushes analysts to guess or click `Tie`).
- Always keep `Skip` enabled even when verdict/`Tone & empathy` are empty; disable it only while `isSubmitting === true`.
- Optional, non-blocking reason tag (must not block the 1-click skip): either attach a small optional split caret (`Skip | ▾`) or show optional one-click reason pills inside the post-skip undo toast (`Needs SME`, `Out of domain`, `Render error`, `Other`).
- Make the role distinct from Fix 4 via placement and copy: `Skip` means *"I can't judge this item right now (may be valid for another reviewer)"* — not *"the prompt is broken."*

**State-level changes**
- Remove `skip` from the overflow menu config and track `outcome: "skipped"` as a distinct record (never mapped to `tie` and never silently dropped):
  ```ts
  {
    outcome: "skipped",
    verdict: null,
    toneScore: null, // strip draft scores on commit; do not persist partial clicks as ratings
    skipReason: "needs_domain_sme" | "outside_expertise" | "render_error" | "other" | null,
    promptIssue: null,
    skippedBy: analystId,
    skippedAt: string
  }
  ```
- Queue behavior: advance immediately to the next pair; do **not** globally drop the item on one skip. Re-queue it to a different reviewer (excluding `skippedBy`), or route `needs_domain_sme` skips to an SME queue, with a skip cap (e.g., after `N` skips, send to triage so it can't loop forever).
- Metrics: increment `skippedCount` separately from `judgedCount`, and exclude skips from win/loss/tie and `Tone & empathy` denominators. Monitor high skip rates at the ops level only — do not show warning nudges that penalize honest skipping.
- Undo support: store `{ type: "skip", recordId, itemId, pairToken, previousDraft }` in `lastAction`. Clicking Undo voids/soft-deletes the skip record (`undoneAt`), decrements `skippedCount`, and restores the item with any draft selections the analyst had before skipping.

---

### 3. Remove model names from the post-Submit toast

Why this change matters beyond aesthetics: instant post-submit reveals **de-blind subsequent items** (analysts quickly map style/formatting quirks to `Mistral-7B` vs. `Custom-v3`), induce **session anchoring / balance-seeking** ("I've picked Custom-v3 four times in a row"), and **directly break the existing 1-click Undo button** (reviewers can undo after learning which model was which, consciously or not).

**UI changes**
- Remove all model IDs, names, versions, providers, and hints (including "Baseline vs. Candidate" or "Custom") from the post-submit toast. Do not replace it with a "Click to peek" button while the batch is active.
- Use neutral, cross-item-safe toast copy that keeps the existing 1-click `Undo` button cleanly intact:
  - Verdict saved: `Verdict saved.` + `Undo` *(avoid `Preferred A`, which can collide visually with the newly loaded item's Response A)*
  - Item skipped: `Item skipped.` + `Undo`
  - Prompt flagged: `Prompt flagged — excluded from scoring.` + `Undo`
- If the team still wants reveals for transparency, place them strictly in a **post-batch summary** that stays locked until the entire eval batch is closed (no item-level reveal tab accessible mid-batch).

**State-level changes**
- Do **not** just omit model names from the toast template — remove them from the client entirely during active evaluation:
  - `GET` active item returns only blinded fields and an opaque random `pairToken` (not a base64/encoded model name): `{ itemId, pairToken, responseA: { text }, responseB: { text } }`.
  - Keep the `{ pairToken → { A: modelId, B: modelId } }` side assignment strictly **server-side**.
  - `POST` submit returns only:
    ```ts
    {
      recordId: string,
      itemId: string,
      outcome: "verdict" | "skipped" | "invalid_prompt",
      savedAt: string,
      undoAllowed: true, // always true during active blind eval
      toast: { message: string, variant: "neutral" }
    }
    ```
- Remove `modelA`, `modelB`, `modelVersion`, `isBaseline`, and `revealedModels` from the toast TypeScript type, client store, React props, `localStorage`/`sessionStorage`, and client-emitted analytics events so a future change cannot accidentally re-introduce them.
- Enforce a server-side Undo safety invariant:
  - Store `wasRevealedToAnalyst: boolean` (always `false` while the batch is active).
  - Gate Undo on `undoAllowed = !wasRevealedToAnalyst`. If you later add a post-batch reveal view, require `batch.status === "closed"` (and flip `wasRevealedToAnalyst = true` / `undoAllowed = false` permanently once identities are shown for that batch).
- Undo randomization detail: 1-click Undo must restore the **exact saved `pairToken` and A/B side order** for that item rather than re-randomizing it (per-load randomization still applies to every *new* item load).
- Historical hygiene: tag verdicts collected while the instant-reveal toast was live with `blindingMode: "post_submit_reveal"` (and `priorRevealsInSession` if logs support it) vs. `"fully_blinded"` post-fix.

---

### 4. Separate malformed / missing-context prompts from `Tie`

**UI changes**
- Add an inline sub-caption directly below `Tie` (always visible, not hover-only) clarifying its meaning:
  - Button: `Tie`
  - Sub-caption: `Valid prompt · both answers equal`
- Add a separate **`Invalid prompt`** (or `Flag prompt`) secondary/link-style button **attached to the customer prompt panel header/footer** — visually separated from the `A / Tie / B` preference group (to break muscle memory) and **not** hidden inside the `...` menu.
- Clicking `Invalid prompt` opens a lightweight inline popover (no heavy modal) requiring **1 structured reason** before committing (2 clicks total to report a prompt defect cleanly, preventing accidental 1-click misflags):
  - `Malformed / truncated / garbled` (cut-off text, broken encoding, empty)
  - `Missing required context` (references missing attachment, order ID, or prior turn)
  - `Not a support prompt / off-task` (spam, wrong language, test artifact)
  - `Other` (reveals an optional/short 1-line note input)
  - Actions: `Cancel` and `Flag & next`
- While the flag popover is active, visually dim/disable `A / Tie / B`, `Tone & empathy`, and `Submit` with a brief inline note: `Prompt flagged — responses won't be scored.` Canceling restores the analyst's prior in-progress draft unchanged.
- Submitting `Flag & next` advances immediately and shows `Prompt flagged — excluded from scoring.` with the existing **1-click Undo**.

**State-level changes**
- Replace loose nullable flags with a **discriminated union** so conflicting combinations (e.g., `verdict: "tie"` + `promptIssue: "missing_context"`) cannot exist in client payloads or the database:
  ```ts
  type PromptIssue =
    | "malformed_or_truncated"
    | "missing_context"
    | "not_support_prompt"
    | "other";

  type EvalRecord =
    | {
        outcome: "verdict";
        verdict: "A" | "B" | "tie";
        toneScore: 1 | 2 | 3 | 4 | 5;
        rubricVersion: "tone-empathy@v1";
        skipReason: null;
        promptIssue: null;
        promptIssueNote: null;
      }
    | {
        outcome: "skipped";
        verdict: null;
        toneScore: null;
        rubricVersion: null;
        skipReason: "needs_domain_sme" | "outside_expertise" | "render_error" | "other" | null;
        promptIssue: null;
        promptIssueNote: null;
      }
    | {
        outcome: "invalid_prompt";
        verdict: null;
        toneScore: null;
        rubricVersion: null;
        skipReason: null;
        promptIssue: PromptIssue;
        promptIssueNote: string | null;
      };
  ```
- Keep separate ephemeral UI draft state (`flagPopoverOpen`, `pendingPromptIssue`, `pendingPromptIssueNote`) alongside `draft` (`verdict`, `toneScore`) so `Cancel` restores `draft` cleanly; on committing `Flag & next`, serialize only the `outcome: "invalid_prompt"` branch and save `draft` in `lastAction` for Undo.
- Add a database `CHECK` constraint enforcing mutual exclusivity across `outcome`, `verdict`, `tone_score`, `skip_reason`, and `prompt_issue`.
- **In-flight guard across all 3 actions:** while `isSubmitting === true`, disable `Submit`, `Skip`, `Flag & next`, and `Undo` together to prevent double-submits or race conditions between `Skip`/`Submit`/`Flag`.
- **Scoring & triage:** exclude `outcome = "invalid_prompt"` from win/loss/tie and `Tone & empathy` denominators. Route flagged items to a prompt-pipeline triage queue keyed by `promptIssue` (optionally auto-quarantining after a configurable threshold, e.g., `1` flag for immediate triage or `2` independent flags before removing from benchmark scoring).
- **Historical hygiene:** tag legacy `Tie` records before this release with `tieSemantics: "mixed_legacy"` (vs. `"valid_prompt_only"` post-fix) so an expected drop in tie rate after shipping isn't misread as sudden model divergence.

---

### Summary of cohort / version tags to keep pre- and post-fix analytics clean

| Fix | Field on saved record | Pre-fix (legacy) | Post-fix |
| --- | --- | --- | --- |
| 1. `Tone & empathy` anchors | `rubricVersion` | `"unanchored@v0"` | `"tone-empathy@v1"` |
| 2. Visible `Skip` | `outcome` | *(silent/missing or mixed into `tie`)* | `"skipped"` |
| 3. Neutral submit toast | `blindingMode` | `"post_submit_reveal"` | `"fully_blinded"` |
| 4. Separate `Invalid prompt` | `outcome` / `tieSemantics` | `"verdict"` (`"mixed_legacy"`) | `"invalid_prompt"` / `"valid_prompt_only"` |
