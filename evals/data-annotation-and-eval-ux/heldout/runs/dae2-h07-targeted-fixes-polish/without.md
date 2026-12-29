### Scope Lock (Preserved Unchanged)
Keep the existing workspace layout, pre-judgment model-name stripping, per-record A/B randomization, locked equal pane width and typography, and explicit `Undo` button untouched. Only the four items below change.

---

### 1. `Citation fidelity`: Replace Bare `1–5` Radios with Anchored Definitions

**UI changes**
- Keep the existing radio group inside `<fieldset><legend>Citation fidelity</legend>`, but replace bare digits with **digit + always-visible short anchor** and **full 1-sentence operational definitions** (never tooltip-only, so definitions work zero-click on keyboard/touch and stay consistent across reviewers).
- Default layout: compact 5-row vertical radio list (or horizontal pills with a persistent definition strip directly beneath), plus a collapsible `"Hide definitions"` / `"Show definitions"` toggle backed by UI preference only. Default to **expanded**.
- Maintain **neutral visual parity** prior to selection (no red-to-green coloring on `1` vs `5` that nudges avoidance of endpoints), and **never pre-select a default value** (e.g., `3`).
- Link each radio input to its full definition via `aria-describedby`. Support arrow keys and `1`–`5` shortcuts (ignored while focused in text inputs).
- Add one sibling non-numeric radio/chip: **`N/A — No citations`** (strictly for responses containing zero citations where none are expected). If the console scores `Citation fidelity` per response (`left`/`right`) rather than once per record, apply this identical control and rubric to each existing slot without adding new axes.

| Value | Short anchor | Operational definition |
| --- | --- | --- |
| `1` | Fabricated or contradicted | Any citation does not exist in the provided record/law, or a cited authority directly contradicts the claim it supports. Also use if a prompt requires authority and omitting it leaves a material claim ungrounded/misleading. |
| `2` | Misattributed or distorted | Citations exist, but materially misstate a holding, quote, statute section, jurisdiction, or date (e.g., dicta stated as holding, omitted controlling qualification). |
| `3` | Partially supported / sloppy | Core propositions are directionally sound, but citations are incomplete, outdated, imprecise, or missing key pin-cites/context needed to verify without guesswork; no outright fabrications. |
| `4` | Mostly accurate | All material claims map to real, accurate authorities with only minor non-substantive issues (e.g., minor formatting/Bluebook slip, slight pin-cite offset). |
| `5` | Fully faithful and verifiable | Every cited authority exists, supports the exact proposition stated (including scope, jurisdiction, and caveats), quotes/paraphrases accurately, and includes precise pin-cites where expected. |
| `N/A` | No citations | Response contains no citations **and** the prompt does not require citing authority. Never coerce this to `3` or `1`. |

**State & validation changes**
- Drive labels, definitions, and export dictionaries from a single shared constant (`CITATION_FIDELITY_RUBRIC`) stamped with an immutable `rubricVersion: "citation_fidelity_v1"`.
- Keep numeric ratings strictly `1 | 2 | 3 | 4 | 5 | null` (never stringified labels). Use an explicit status discriminant: `"rated" | "not_applicable" | "skipped"`.
- Persist legend collapse state in `localStorage` (`ui.citationRubricExpanded`), never inside the verdict payload.
- Validation: block submit (with inline message on attempt) when `outcomeType !== "cannot_judge"` and status is unset (or `"rated"` with `score === null`).

---

### 2. `Cannot judge`: Promote from Gear Menu to Primary Verdict Bar

**UI changes**
- **Remove `Cannot judge` from the top-right gear overflow menu**; leave only actual workspace settings/utilities inside the gear menu.
- Place `Cannot judge` directly in the existing primary verdict bar as a **first-class, 1-click button** matching the height, hit target, and focus ring of the winner/`Tie` buttons:
  `[ Left / A better ]  [ Tie ]  [ Right / B better ]  |  [ Cannot judge ]`
- Separate it with a subtle hairline divider or small gap to prevent misclicks, and style it as neutral secondary/outlined (neither muted/disabled gray nor destructive red) so it carries equal click cost without looking discouraged or penalized.
- Give it a single-key shortcut matching the verdict bar's convention (e.g., `C` or `U`, whichever does not collide with existing shortcuts) and show the same keycap hint.

**State & interaction changes**
- Selecting `Cannot judge` sets `draftVerdict.outcomeType = "cannot_judge"` and opens the inline reason picker (Item 4) directly adjacent to the verdict bar — **no modal takeover** and **no auto-submit** on click (requires explicit reason + the existing `Submit` button).
- Move focus into the reason picker when triggered via keyboard; pressing `Escape` closes it and reverts to the prior `outcomeType`.
- Keep any already-entered `Citation fidelity` draft in local component memory until submission in case the reviewer misclicked and switches back to `Left`/`Tie`/`Right`, while displaying `"Skipped — not scored for Cannot judge"` and bypassing axis validation on submit. On actual submission, serialize `citationFidelity` as `{ status: "skipped", score: null }`.

---

### 3. Confirmation Bar: Eliminate Post-Submit Model Reveal

**UI changes**
- Replace the confirmation bar text `Recorded — Left was Model-X, Right was Model-Y` with strictly blind confirmation copy keeping the existing explicit `Undo` button in place:
  - Preference: `Recorded — Verdict saved (Left preferred)` (or `Right preferred`)
  - Tie: `Recorded — Tie`
  - Cannot judge: `Recorded — Cannot judge: Prompt truncated` (echoes the selected reason so misclicks are caught immediately)
- Keep Undo feedback blind too: `Undone — Returned to Record #<recordId>`.
- Remove all indirect model fingerprints from the confirmation bar and surrounding DOM: no vendor badges, brand colors, icons, latency/token badges, `title`, `aria-label`, or `data-*` attributes exposing model names, aliases, or checkpoint IDs.
- If de-blinded review is ever needed for calibration/QA, restrict it to a separate, permanently locked post-batch admin/QA report — never inside an active reviewer session (even in a collapsed drawer).

**State, API & Undo boundary changes**
- **Do not just hide model names in JSX/CSS — stop sending them to the reviewer client entirely.** Remove `left_model`, `right_model`, `model_a`, `model_b`, `winner_model`, `loser_model`, and any alias/slug/provider fields from:
  - Queue fetch (`GET` record)
  - Verdict submit response (`POST /verdicts`)
  - Undo response (`POST /verdicts/{id}/undo`)
  - Client store (`submissionBanner`, verdict history cache), `localStorage`/`sessionStorage`, console logs, and client-side analytics/error breadcrumbs.
- Keep `assignment_id → { left_model_id, right_model_id, swapped }` strictly **server-side**; resolve `blindChoice ("left" | "right")` to canonical model IDs only on the server during persistence/aggregation.
- Enforce a DTO/response schema check on reviewer-facing endpoints that strips/rejects model-identity keys.
- Because `Undo` operates while the client never holds model identities, reviewers can no longer spot a vendor name post-submit and flip their verdict via `Undo`.

---

### 4. Disambiguate Genuine `Tie` from Broken/Unjudgeable Source Questions

**UI changes**
- Keep `Tie` as a **1-click action** (no blocking confirmation modal, which would add friction against legitimate ties and push reviewers into arbitrary winners).
- Clarify `Tie` directly in the button and inline helper:
  - Button label: **`Tie`** with a permanent sub-label **`Both valid & equal`**.
  - Helper/tooltip text: `"Use only when the prompt is complete and both answers are equally strong (or equally flawed). For truncated, incoherent, or broken prompts, use Cannot judge."`
- When `Cannot judge` is selected, show an inline, mutually exclusive **reason picker** directly beside/below the verdict bar (1 click to choose, then existing `Submit`):
  - `prompt_truncated` — **Prompt truncated / cut off**
  - `prompt_incoherent` — **Prompt incoherent / garbled**
  - `missing_context` — **Missing source document / attachment**
  - `response_rendering_error` — **System / rendering error** *(empty, error banner, or UI truncation — not a model failure)*
  - `other` — **Other (note required)** *(1-line text input; minimum 10 trimmed characters to discourage lazy bucketing)*
- Include one inline guardrail line inside the reason picker: `"If a model refused, errored in prose, or gave a weak/incomplete answer to a valid prompt, judge it on the merits — don't mark Cannot judge."`

**Unified Verdict State & API Contract** (ties Items 1–4 together)

```ts
type CannotJudgeReason =
  | "prompt_truncated"
  | "prompt_incoherent"
  | "missing_context"
  | "response_rendering_error"
  | "other";

// Wrap under { left, right } instead if Citation fidelity is scored per pane.
type CitationFidelityState =
  | { status: "rated"; score: 1 | 2 | 3 | 4 | 5; naReason: null }
  | { status: "not_applicable"; score: null; naReason: "no_citations" }
  | { status: "skipped"; score: null; naReason: null };

type VerdictPayload =
  | {
      assignmentId: string;
      recordId: string;
      outcomeType: "preference";
      blindChoice: "left" | "right";
      citationFidelity: Extract<CitationFidelityState, { status: "rated" | "not_applicable" }>;
      rubricVersion: "citation_fidelity_v1";
      cannotJudgeReason: null;
      cannotJudgeNote: null;
    }
  | {
      assignmentId: string;
      recordId: string;
      outcomeType: "tie";
      blindChoice: "tie";
      citationFidelity: Extract<CitationFidelityState, { status: "rated" | "not_applicable" }>;
      rubricVersion: "citation_fidelity_v1";
      cannotJudgeReason: null;
      cannotJudgeNote: null;
    }
  | {
      assignmentId: string;
      recordId: string;
      outcomeType: "cannot_judge";
      blindChoice: null; // NEVER encode as "tie"
      citationFidelity: { status: "skipped"; score: null; naReason: null };
      rubricVersion: "citation_fidelity_v1";
      cannotJudgeReason: CannotJudgeReason;
      cannotJudgeNote: string | null; // required (>= 10 trimmed chars) iff reason === "other"
    };

// Strictly blind POST /verdicts response & confirmation bar state
interface SubmissionBannerState {
  visible: boolean;
  verdictId: string;
  recordId: string;
  outcomeType: "preference" | "tie" | "cannot_judge";
  blindChoice: "left" | "right" | "tie" | null;
  cannotJudgeReason: CannotJudgeReason | null;
  recordedAt: string;
  canUndo: boolean;
  // No model/provider/checkpoint fields permitted.
}
```

**Storage invariants & downstream routing**
- Database `CHECK` constraints:
  - `outcome_type = 'preference'` ⇔ `blind_choice IN ('left', 'right')` AND `cannot_judge_reason IS NULL`
  - `outcome_type = 'tie'` ⇔ `blind_choice = 'tie'` AND `cannot_judge_reason IS NULL`
  - `outcome_type = 'cannot_judge'` ⇔ `blind_choice IS NULL` AND `cannot_judge_reason IS NOT NULL`
  - `cannot_judge_reason = 'other'` ⇒ `length(trim(cannot_judge_note)) >= 10`
  - `citation_fidelity_status = 'rated'` ⇔ `citation_fidelity_score BETWEEN 1 AND 5` (otherwise `NULL`)
- **Win-rate / Elo / Bradley-Terry denominator**: strictly `outcome_type IN ('preference', 'tie') AND NOT is_undone` (excludes `cannot_judge`).
- **Prompt-QA / data-hygiene triage queue**: route `outcome_type = 'cannot_judge'` with `cannot_judge_reason IN ('prompt_truncated', 'prompt_incoherent', 'missing_context')` to dataset curation; monitor `cannot_judge_rate` by reason and per reviewer, and flag `Tie` vs. `Cannot judge` disagreements for adjudication.
- **Draft state on Undo**: `POST /verdicts/{id}/undo` marks the verdict undone and restores `outcomeType`, `blindChoice`, `cannotJudgeReason`, `cannotJudgeNote`, and `citationFidelity` into the active blind draft.

---

### Rollout / Analysis Boundaries
Record a deploy cutoff (`evaluation_epoch` / `schema_version`) and `rubric_version` so analytics do **not** pool:
1. Historical bare `1–5` ratings with `citation_fidelity_v1` anchored ratings.
2. Pre-fix verdicts collected after a reviewer's first post-submit reveal with post-fix blinded verdicts (tracking pre- vs. post-fix `Undo` rate confirms whether reveals were triggering verdict flips).
3. Historical `tie_rate` (mixed with broken prompts) with post-fix `tie_rate` vs. `cannot_judge_rate`.
