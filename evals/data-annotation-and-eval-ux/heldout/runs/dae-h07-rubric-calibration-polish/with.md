What Northwind Support already has right stays untouched: pre-submit blinding, randomized A/B side assignment on every load, equal pane width/typography, and 1-click Undo for the last saved verdict.

*Assumption:* `Skip` means deferring an item back to the queue without recording a verdict, whereas `Cannot judge` records an input defect and removes the item from `Tie` analytics.

---

### 1. Anchor `Tone & empathy` (keep the existing 5-point structure)

**UI changes**
- Replace the bare `1` `2` `3` `4` `5` radio strip with **always-visible stacked or segmented radio options**, keeping the axis in its current location (whether scored per response or once per item). Each option shows its number, short tier label, and a 1-line observable description directly inline—never hidden in hover tooltips or an external wiki link:
  - **`1` — Dismissive or blameful:** Blames the customer, refuses without explanation, or uses terse/sarcastic phrasing.
  - **`2` — Flat or robotic:** States facts or policy neutrally without acknowledging the customer's situation or inconvenience.
  - **`3` — Polite, templated:** Uses a generic courtesy opener/closer (e.g., *"Sorry for the inconvenience"*) not tied to the customer's specific issue.
  - **`4` — Attentive and specific:** Acknowledges the concrete issue and urgency in plain language without over-apologizing, and gives clear next steps.
  - **`5` — Calm, owning, reassuring:** Directly validates the specific impact without sounding scripted, takes clear ownership of next steps, and keeps a steady register throughout.
- Add a quiet, keyboard-reachable collapsible **`Examples`** toggle right on the `Tone & empathy` axis header containing 2–3 short worked boundary pairs (e.g., `2 vs 3`, `3 vs 4`) inline—no separate tab or modal required.
- *(If calibration shows reviewers cannot reliably tell adjacent levels apart, collapse to 3 anchored tiers — `Weak` / `Mixed` / `Strong` — under a new `rubric_version` rather than keeping noisy middle points.)*

**State changes**
- Store `tone_empathy: { score: 1 | 2 | 3 | 4 | 5 | null, rubric_version: "tone-empathy-v2" }` so newly anchored scores are never silently pooled with legacy unanchored `1–5` ratings.
- Validate `tone_empathy.score !== null` **only** when `outcome_type === "judgment"`. Never initialize it to a default like `3` or `0`.

---

### 2. Promote `Skip` out of the `...` overflow menu

**UI changes**
- Remove the `...` overflow trigger if `Skip` was its only action (keep it only if unrelated utility actions already live there).
- Place **`Skip for now`** in a visible, calm secondary action row alongside the exit controls and visually quieter than the primary `Submit` button (neutral outlined/ghost style, separated by spacing from `A is better`, `B is better`, `Tie`, and primary `Submit`).
- Add brief inline helper text or `aria-describedby` copy: `Return to queue`.
- Keep keyboard focus order predictable (`Tab` reaches verdict picks → exit/skip controls → `Submit`), and do not allow pressing `Enter` in a rationale field to trigger `Skip for now`.

**State changes**
- Clicking `Skip for now` immediately dispatches a deferral event (`outcome_type: "deferred"`, `verdict: null`, `exit_reason: null`, `tone_empathy.score: null`) with **no rubric or rationale requirement**.
- It returns the item to the queue pool (re-eligible for later review/another analyst) without recording a judgment or operational exit.
- Wire it into the existing 1-click **`Undo`** action so Undo restores the deferred item to the active view with its in-progress draft intact.

---

### 3. Remove the instant post-submit model reveal

**UI changes**
- Replace `Saved! A was Mistral-7B, B was Custom-v3` with a strictly blind toast carrying the existing 1-click **`Undo`** button:
  - Winner / `Tie`: **`Verdict saved`** `[Undo]`
  - `Cannot judge`: **`Recorded as cannot judge`** `[Undo]`
  - `Skip for now`: **`Skipped for now`** `[Undo]`
- Strip model names, version strings, vendor tags, and `A -> model` / `B -> model` text from the toast, ARIA live announcements, and any inline error states.

**State & API changes**
- **Server-side gate:** Omit candidate/model identity mappings (`model_a`, `model_b`, `candidate_id`, `assignment_map`) from **both** item-load (`GET`) and submission (`POST`) responses while `batch.status !== "closed"`. Persist the hidden `A/B -> candidate` mapping strictly server-side using the stored randomization seed.
- **Client store cleanup:** Remove reveal fields (e.g., `lastReveal`, `revealedModelA`, `revealedModelB`) from client state. `lastSavedAction` stores only opaque recovery metadata (`submission_id`, `item_id`, `previous_draft`, `undo_token`) needed for 1-click Undo.
- **Reveal timing:** Surface per-model identities, win rates, and example reveals only in a post-batch view after the blind batch is locked/closed, or in a separate calibration session.

---

### 4. Split `Tie` from `Cannot judge` (malformed / missing context)

**UI changes**
- Keep valid judgments visually grouped together: **`A is better`**, **`B is better`**, and **`Tie`**. Add a concise inline sublabel directly on `Tie`: `Equal quality (valid prompt)`.
- Add **`Cannot judge`** in the calm secondary exit row next to `Skip for now` (separated from winner picks by space or a subtle divider) with inline sublabel: `Malformed or missing context`.
- Selecting **`Cannot judge`** expands a compact inline panel (no modal) containing:
  - Single-select reason chips: **`Malformed prompt`**, **`Missing context`**, **`Other input defect`** *(e.g., truncated, blank, unsupported language)*.
  - One required single-line rationale input: `"Briefly describe what is broken or missing"` (no arbitrary word-count minimum).
- Selecting **`Tie`** shows a required single-line rationale input: `"Briefly note why both responses are equal"` (no arbitrary word-count minimum). **`A is better`** and **`B is better`** keep rationale optional.
- When **`Cannot judge`** is selected, visually dim/disable `Tone & empathy` and the winner/`Tie` rationale input without clearing their ephemeral values—if the analyst switches back before clicking `Submit`, their draft restores. When they submit **`Cannot judge`**, label the primary button **`Record exit`** (or keep `Submit` disabled until both a reason chip and 1-line note are filled).

**State & schema changes**
- Partition outcomes cleanly so operational defects never enter `Tie` analytics or real model classes:

| Action | `outcome_type` | `verdict` | `exit_reason` | `tone_empathy.score` | Rationale | Included in win/tie rate? | Undo restores |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `A is better` / `B is better` | `"judgment"` | `"a_wins"` / `"b_wins"` | `null` | Required (`1–5`) | Optional | Yes | Active item + draft |
| `Tie` | `"judgment"` | `"tie"` | `null` | Required (`1–5`) | Required (1 line) | Yes | Active item + draft |
| `Cannot judge` | `"operational_exit"` | `null` | Required enum | Disabled (`null` on save) | Required (1 line) | No (defect bucket) | Active item + draft |
| `Skip for now` | `"deferred"` | `null` | `null` | Bypassed (`null`) | None | No (stays in queue) | Active item + draft |

- Stamp saved rows with `schema_version: "eval-v2"`. Do **not** retroactively reclassify legacy `eval-v1` `Tie` rows into `Cannot judge`; report pre-fix and post-fix `Tie` rates separately so contaminated historical ties do not skew trends.

---

### Target submission payload & client state shape

```ts
type OutcomeRecord =
  | {
      schema_version: "eval-v2";
      item_id: string;
      outcome_type: "judgment";
      verdict: "a_wins" | "b_wins" | "tie";
      exit_reason: null;
      tone_empathy: {
        score: 1 | 2 | 3 | 4 | 5; // store per side if already scored for A and B separately
        rubric_version: "tone-empathy-v2";
      };
      rationale: string | null; // required non-empty when verdict === "tie"
    }
  | {
      schema_version: "eval-v2";
      item_id: string;
      outcome_type: "operational_exit";
      verdict: null;
      exit_reason: "malformed_prompt" | "missing_context" | "other_input_defect";
      tone_empathy: { score: null; rubric_version: "tone-empathy-v2" };
      rationale: string; // required non-empty
    }
  | {
      schema_version: "eval-v2";
      item_id: string;
      outcome_type: "deferred";
      verdict: null;
      exit_reason: null;
      tone_empathy: { score: null; rubric_version: "tone-empathy-v2" };
      rationale: null;
    };

// API response while batch.status !== "closed" — no model/side mapping returned
interface SubmitResponse {
  submission_id: string;
  item_id: string;
  outcome_type: OutcomeRecord["outcome_type"];
  undo_token: string;
  // deliberately omitted: model_a, model_b, candidate_id, assignment_map
}
```

*Client toast state:* `{ visible: boolean; message: "Verdict saved" | "Recorded as cannot judge" | "Skipped for now"; undo_token: string }`. No reveal state exists on the client during an active blind batch.
