Meadowlark Legal Ops already handles the core blinding and recovery foundations well: pre-judgment model-name stripping, per-record randomized A/B side placement, locked equal pane width/typography, and an explicit Undo button for the last submitted verdict. Leave those and the rest of the workspace layout untouched, and apply only these four targeted changes.

*(Assumption: keeping `Citation fidelity` attached wherever it currently lives — if it is scored per pane, apply item 1 identically to both panes to preserve symmetry.)*

---

### 1. Anchor the `Citation fidelity` axis

**Why:** Bare digits (`1`–`5`) leave each reviewer inventing private thresholds that drift across a batch.

#### UI changes
- Replace the bare `1 2 3 4 5` radio row with a `<fieldset>` + `<legend>Citation fidelity</legend>` and a one-line inline instruction right beneath the legend: *"Rate whether cited authorities exist, match pinpoint references, and support the stated legal claims."*
- **Recommended default — 3 anchored tiers** (more consistent and faster to scan than 5 points unless reviewers reliably separate all 5):
  - **`Weak`** — Fabricates or cites a non-existent authority, inverts a holding, or attributes a material claim to an authority that does not support it.
  - **`Mixed`** — Core authorities exist and support the main point, but at least one pinpoint page/section is wrong, a citation format is incomplete, or quoted/paraphrased text drifts without reversing the holding.
  - **`Strong`** — Every cited authority exists, pinpoint/section and quoted text match the source, and each citation accurately supports the stated claim.
- **If downstream analytics strictly requires `1`–`5` integers:** keep the 5-option radio group, but render an explicit observable anchor beneath **every** option (never endpoints only, no bare adjectives like *Bad/Okay/Great*):
  - `1` — Non-existent/fabricated authority, inverted holding, or citation contradicts the claim.
  - `2` — Real authority cited, but fails to support a material claim or omits citations for core assertions.
  - `3` — Authorities support the main point, with multiple pinpoint, formatting, or paraphrase-precision errors.
  - `4` — Accurate authorities and holdings throughout, with one minor non-material pinpoint or formatting slip.
  - `5` — Every authority exists, pinpoint/section and quote match, and each claim is fully supported.
- Keep all anchor text **visible inline** next to/below each radio option (never hidden behind hover tooltips or an external wiki link). Place 2–3 fuller boundary examples (e.g., pinpoint slip vs. inverted holding vs. fabricated reporter) inside a single collapsed `<details>` toggle (`Citation examples`) inside this fieldset, reachable by mouse and keyboard.
- Do not pre-select any tier on record load. If legal ops must prevent polished prose from masking a fabricated citation, treat `Weak` (or `1`) as a separately flagged hard-fail rather than averaging it into a combined score.

#### State & schema changes
```ts
type CitationRubricVersion = "citation-v2-3pt" | "citation-v1-5pt";

interface DraftCitationState {
  rubric_version: "citation-v2-3pt"; // use "citation-v2-5pt-anchored" if keeping 1-5
  citation_fidelity: "weak" | "mixed" | "strong" | null;
  // Optional separate hard-fail flag if fabrication must not be averaged:
  citation_hard_fail: boolean; // set true only when fabrication/inverted holding is chosen
}
```
- **Initial state:** `citation_fidelity: null`, `citation_hard_fail: false`.
- **Versioning:** Keep historical bare-digit submissions tagged `citation-v1-5pt` so unanchored ratings are never silently pooled with anchored ratings.
- **On `Cannot judge`:** Clear `citation_fidelity` to `null` (and `citation_hard_fail: false`) on submit so unjudgeable items never record a fake `1` or middle score.
- **If per-pane:** Mirror the same fields as `citation_fidelity_a` and `citation_fidelity_b` with identical UI copy and radio geometry.

---

### 2. Promote `Cannot judge` out of the top-right gear menu

**Why:** Operational exits tucked inside an overflow menu are skipped under time pressure, driving broken items into valid verdict buttons like `Tie`.

#### UI changes
- Remove **`Cannot judge`** from the top-right gear overflow menu (leave unrelated gear items alone).
- Place **`Cannot judge`** in a visible, quiet **secondary exit row** directly below or beside the main verdict controls (`A is better`, `B is better`, `Tie`) — styled as a neutral outline/ghost button, visually quieter than the primary `Submit` action, with full text label **`Cannot judge`** (no icon-only button, no label like `Other`).
- Keep **`Cannot judge`** always enabled and clickable regardless of whether `A`/`B`/`Tie` or `Citation fidelity` is filled in.

#### State & Undo changes
- Represent `Cannot judge` as a first-class top-level verdict value (`verdict: "cannot_judge"`, `outcome_type: "operational_exit"`), not a menu event or an `Other` bucket.
- Selecting it deselects any winner/`Tie` pick and clears validation errors on `Citation fidelity`.
- Keep the existing **Undo** button wired to restore the full prior submission snapshot — including `verdict: "cannot_judge"`, `exit_reason`, and `rationale` — when undoing an operational exit.

---

### 3. Remove the post-submit model-identity reveal

**Why:** Flashing `Left was Model-X, Right was Model-Y` after every save teaches reviewers surface tells (formatting habits, citation style, phrasing quirks) and breaks blinding for every remaining record in the batch.

#### UI changes
- Replace the confirmation bar text with neutral, non-identifying copy:
  - **`Recorded — verdict saved`** (or **`Recorded (#<record_id>) — verdict saved`**)
  - Retain the existing **`Undo`** button directly inside that bar.
- Remove model names, vendor names, side-to-model mappings (`Left was …`, `Right was …`), cost, and latency from:
  - the confirmation bar / toast,
  - any `role="status"` / `aria-live` announcement text,
  - expandable confirmation details and browser console logs during live batches.
- Keep the neutral confirmation bar visible until the next submission or manual dismissal (do not auto-flash it away before Undo is reachable).

#### State & API boundary changes
- **Server/API boundary:** Strip `left_model`, `right_model`, `side_assignment`, and candidate IDs/names from both the queue-fetch payload and the live `POST` submit response while `batch.status !== "closed"`. Store the randomized `{ record_id, side_a_candidate_id, side_b_candidate_id, seed }` mapping server-side only.
- **Client confirmation state (only allowed fields):**
  ```ts
  interface SubmissionConfirmation {
    last_saved_record_id: string;
    saved_verdict_label: "A is better" | "B is better" | "Tie" | "Cannot judge";
    saved_outcome_type: "judgment" | "operational_exit";
    saved_at: string; // ISO timestamp
    undo_available: boolean;
  }
  ```
- **Deferred reveal:** Expose side-to-model mapping exclusively through a separate post-batch export/analytics endpoint or isolated calibration view gated by `batch.status === "closed"` (or `session.mode === "calibration"`) after all blind labels are locked.

---

### 4. Separate `Tie` from truncated/incoherent source questions

**Why:** Conflating genuinely equal answers with broken prompts silently corrupts pairwise tie rates and hides bad source records.

#### UI changes
- Add short, persistent inline helper text beneath both controls (visible at rest, not hover-only):
  - **`Tie`** — *"Valid question; both answers are equally strong."*
  - **`Cannot judge`** — *"Truncated, incoherent, corrupted, or missing-context question."*
- Keep the rationale field **optional** when `A is better` or `B is better` is selected (no boilerplate filler, no multi-sentence word-count minimums).
- **When `Tie` is selected**, expand a compact inline required input:
  - Prompt: *"Why are both answers equally strong on this valid question? (1 sentence)"*
  - One-line guard right above it: *"Question cut off or incoherent? Choose Cannot judge instead."* paired with a subtle button **`Switch to Cannot judge`**.
- **When `Cannot judge` is selected**, expand a compact inline exit block (replacing `Citation fidelity` requirement):
  - Required reason selector (radio group or compact select):
    - `Truncated question` (`truncated_prompt`)
    - `Incoherent / garbled question` (`incoherent_question`)
    - `Missing source context` (`missing_context`)
    - `Corrupted / blank output` (`corrupted_output`)
    - `Unsupported language` (`unsupported_language`)
  - Required 1-sentence note explaining what is broken.

#### State, transitions & validation

```ts
type CannotJudgeReason =
  | "truncated_prompt"
  | "incoherent_question"
  | "missing_context"
  | "corrupted_output"
  | "unsupported_language";

type SubmittedVerdict =
  | {
      outcome_type: "judgment";
      verdict: "a_better" | "b_better";
      exit_reason: null;
      citation_fidelity: "weak" | "mixed" | "strong";
      rationale: string | null; // optional
      included_in_preference_metrics: true;
    }
  | {
      outcome_type: "judgment";
      verdict: "tie";
      exit_reason: null;
      citation_fidelity: "weak" | "mixed" | "strong";
      rationale: string; // required, trimmed non-empty
      included_in_preference_metrics: true;
    }
  | {
      outcome_type: "operational_exit";
      verdict: "cannot_judge";
      exit_reason: CannotJudgeReason; // required
      citation_fidelity: null; // never populated or required
      rationale: string; // required, trimmed non-empty
      included_in_preference_metrics: false;
    };
```

- **Draft preservation when switching:**
  - `Tie` → `Cannot judge` (via `Switch to Cannot judge` or the secondary button): keep `draft.rationale`, set `outcome_type: "operational_exit"`, clear `citation_fidelity` to `null`, focus the `exit_reason` selector.
  - `Cannot judge` → `Tie`: keep `draft.rationale`, set `outcome_type: "judgment"`, clear `exit_reason` to `null`, re-require `citation_fidelity` before `Submit` unlocks.
- **`Submit` button gating:**

| Selected `verdict` | `citation_fidelity` | `exit_reason` | `rationale` (`.trim()`) | `Submit` enabled when |
| --- | --- | --- | --- | --- |
| `null` | — | — | — | Never |
| `a_better` / `b_better` | Required | Must be `null` | Optional | `citation_fidelity !== null` |
| `tie` | Required | Must be `null` | Required (non-empty) | `citation_fidelity !== null && rationale.trim().length > 0` |
| `cannot_judge` | Must be `null` | Required | Required (non-empty) | `exit_reason !== null && rationale.trim().length > 0` |

- **Export & analytics rule:** Compute pairwise win/loss/tie rates strictly over `outcome_type === "judgment"` (`included_in_preference_metrics === true`). Route `operational_exit` rows to a separate data-quality count broken down by `exit_reason` — never fold them into `tie` or `other`.
