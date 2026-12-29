Keeping pre-judgment model stripping, per-load A/B randomization, locked equal panes, and the 1-click `Undo` intact, here are the exact UI and state-level changes for only those four issues.

---

### 1. Define the `Tone & empathy` 1–5 scale

**UI change**
- Wrap the radios in a `<fieldset>`/`<legend>` (or `role="radiogroup"` labeled by `Tone & empathy`) with **no option pre-selected** on load.
- Replace bare `1 2 3 4 5` labels with **always-visible short anchors** directly on each option plus a compact 1-line definition beneath the active axis (not hover-only tooltips, so analysts can scan all five levels at once and keyboard users see them).
- Anchor **every** point (`1`–`5`), not just the endpoints, using observable Northwind Support behaviors. Use whichever matches your current control placement:

  *If `Tone & empathy` is one absolute rubric scored per response:*
  | Value | Anchor | Definition (shown inline / in persistent mini-legend) |
  |---|---|---|
  | `1` | Hostile / dismissive | Blames the customer, sounds curt or condescending, ignores stated frustration or urgency. |
  | `2` | Cold / robotic | Polite on paper, but stiff or templated; misses emotional cues, leans on canned apologies, or drops jargon without acknowledgment. |
  | `3` | Neutral / courteous | Clear and respectful for a routine request, but lacks warmth or tailored acknowledgment when frustration or impact is present. |
  | `4` | Warm / attentive | Naturally acknowledges the customer's specific situation or inconvenience; calm, respectful, minimal filler. |
  | `5` | Empathetic / reassuring | Matches urgency without over-apologizing, validates impact in plain language, and owns next steps warmly and concisely. |

  *If `Tone & empathy` is a single relative A-vs-B row for the pair:*
  | Value | Anchor | Definition |
  |---|---|---|
  | `1` | A much better | A clearly fits the customer's situation; B feels off-tone, robotic, or dismissive. |
  | `2` | A slightly better | Minor edge for A (e.g., warmer phrasing, less canned apology, better urgency match). |
  | `3` | About equal | Comparable tone and empathy in both replies (both solid or similarly flawed). |
  | `4` | B slightly better | Minor edge for B (e.g., warmer phrasing, less canned apology, better urgency match). |
  | `5` | B much better | B clearly fits the customer's situation; A feels off-tone, robotic, or dismissive. |

**State-level change**
- Initialize `tone_empathy_score` to `null` (never default to `3`, which invites neutral-coasting bias).
- Store explicit metadata with every saved row so post-definition scores aren't silently pooled with undefined pre-fix scores:
  - `tone_empathy_score`: `1 | 2 | 3 | 4 | 5 | null` (or `{ a, b }` if scored per pane)
  - `tone_empathy_scale_type`: `"absolute_1_5" | "relative_a_vs_b_1_5"`
  - `tone_empathy_rubric_version`: `"tone_empathy_v1"` (bump whenever anchor text changes)
- If relative (`1`–`5`), resolve `1`/`2` and `4`/`5` to the actual `model_id` **server-side** via the load-time `blind_assignment_id`, never by assuming left/right order.
- Exempt `tone_empathy_score` from required validation when `disposition` is `"skipped"` or `"invalid_prompt"` (store `null`, never a forced `3`).

---

### 2. Promote `Skip` out of the `...` overflow menu

**UI change**
- Move `Skip` out of the `...` menu into the primary action row beside `Submit` as a **visible, lower-emphasis secondary/ghost button** labeled **`Skip`** (neutral styling so it is easy to discover without competing visually with `Submit`).
- Remove `Skip` from the `...` menu. If `Skip` was the only item inside `...`, remove the empty `...` trigger completely; otherwise keep `...` only for rare utility actions (e.g., copy item ID, report UI glitch).
- Keep `Skip` **1-click immediate** (no blocking modal, and never blocked by an incomplete `Tone & empathy` score). If you want optional context without adding friction, reveal a non-blocking, dismissible inline tag option (`Undo` · `Add reason`) in the post-skip toast rather than gating the button click.
- Disable `Skip`, `Submit`, and `Invalid prompt` while any action request is in flight (`is_committing: true`) to prevent double submissions.

**State-level change**
- Persist `Skip` as its own disposition (`disposition: "skipped"`), **never** as `winner: "tie"` or a partial judgment.
- Add optional `skip_reason: "domain_unfamiliar" | "ambiguous_edge_case" | "ui_render_issue" | "other" | null`.
- Queue routing:
  - Leave `required_judgments_remaining` **unchanged** (skips do not count toward judgment quorum).
  - Record `analyst_id` in `skipped_by_analyst_ids` so reload doesn't immediately re-serve the same pair to the same analyst, and requeue the item for a different eligible analyst.
  - Increment `item.skip_count`; if `skip_count >= 3` across distinct analysts, set `queue_status = "needs_triage"` so impossible pairs don't loop indefinitely.
- Store `null` for `winner` and `tone_empathy_score` in the saved record, while stashing the analyst's in-progress `draft` inside the client `undo_snapshot` so 1-click `Undo` restores their work intact.
- Exclude `disposition === "skipped"` from win-rate, Elo, tie-rate, and tone averages; track `skip_rate` separately (per item for curation, per analyst as a workload/calibration signal).

---

### 3. Remove instant model reveals from the post-submit toast

**UI change**
- Change the post-submit toast copy:
  - **Before:** `Saved! A was Mistral-7B, B was Custom-v3`
  - **After:** `Verdict saved.` with the existing 1-click **`Undo`** button right beside it.
- Keep parallel neutral copy for the other two dispositions so nothing leaks or celebrates a model:
  - After Skip: `Skipped — moved to next pair.` + `Undo`
  - After Invalid prompt: `Flagged as invalid prompt.` + `Undo`
  - After Undo: `Last verdict undone.` (reopens the item still blinded as `Response A` / `Response B`)
- Do **not** add a "Reveal models" toggle or per-model running counter inside the active judging session—even without `Undo`, per-item reveals let analysts fingerprint formatting, tone, and verbosity cues across subsequent blind items (and combined with 1-click `Undo`, let analysts reverse verdicts right after seeing which model lost).
- Keep the team's transparency goal by exposing model names only in a **locked post-batch summary** after the evaluation run is closed and the undo window has expired.

**State-level change**
- **Strip model identities server-side from every active-session payload**, not just from the toast UI:
  - `GET` pair load (already stripped), `POST` verdict/skip/flag submit response, `POST` undo response, client store, and toast payloads must contain **no** `model_a`, `model_b`, `model_name`, `provider`, or checkpoint tag (return only opaque IDs such as `{ event_id, item_id, disposition, saved_at, undo_eligible, undo_expires_at, next_item }`).
  - Resolve `A`/`B` side → `model_id` strictly on the server via `blind_assignment_id`.
- Gate any summary/reveal endpoint (`GET /runs/:id/summary`) on `eval_run.status === "closed"` (no pending edits or open undo windows).
- Add two audit/migration fields:
  - `identity_reveal_mode`: tag pre-fix rows as `"instant_toast_legacy"` and all new rows as `"blind_locked"` so reporting can separate the unblinded historical window.
  - `identity_revealed_at: string | null`: enforce a server-side invariant rejecting `Undo`/edits whenever `identity_revealed_at !== null` (in case a legacy or post-batch item is ever viewed after reveal).

---

### 4. Split `Invalid prompt` out from `Tie`

**UI change**
- Keep `Tie` strictly for genuine parity and clarify its micro-label/subtext: **`Tie`** (`Equal quality on valid prompt`).
- Add a visually distinct control separated by a subtle vertical divider from `A better` / `Tie` / `B better` labeled **`Invalid prompt`** (helper text: `Malformed or missing context`). Keep the three meanings unmistakable:
  - **`Tie`**: valid prompt, both responses are equally good (scored outcome).
  - **`Invalid prompt`**: customer prompt itself is broken or ungradable (excluded from model scoring, routed to prompt triage).
  - **`Skip`**: prompt may be valid; *I* am deferring it to another analyst (requeued).
- When `Invalid prompt` is selected, show a single compact inline row of **required, single-select reason chips** (no modal):
  - `Malformed / garbled` (truncated, encoding artifacts, nonsense)
  - `Missing context` (references missing ticket, screenshot, order ID, or policy)
  - `Not a support request` (empty, spam, test ping, out-of-scope language)
  - `Other` (reveals an optional short text input)
- Enable `Submit` only once one reason chip is selected (keeps it 2 clicks total, uniform with `Submit` + `Undo`).
- While `Invalid prompt` is selected, **visually mute/disable** `Tone & empathy` with the inline note `Not required for invalid prompts` and skip its validation—but **keep any prior draft selection in memory** until submit, so switching back to `A`/`Tie`/`B` before submitting restores it.

**State-level change**
- Replace any overloaded `winner: "tie"` sentinel with a strict **discriminated union** (mirrored by a DB `CHECK` constraint so `invalid_prompt` can never silently fall back to `"tie"`):

```ts
type Disposition = "judged" | "invalid_prompt" | "skipped";
type PairWinner = "a" | "b" | "tie"; // mapped server-side to model_id | "tie"
type InvalidPromptReason =
  | "malformed_or_garbled"
  | "missing_context"
  | "not_support_request"
  | "other";
type SkipReason =
  | "domain_unfamiliar"
  | "ambiguous_edge_case"
  | "ui_render_issue"
  | "other";

type EvalEventPayload =
  | {
      disposition: "judged";
      blind_assignment_id: string;
      winner: PairWinner;
      tone_empathy_score: 1 | 2 | 3 | 4 | 5;
      tone_empathy_scale_type: "absolute_1_5" | "relative_a_vs_b_1_5";
      tone_empathy_rubric_version: "tone_empathy_v1";
      invalid_prompt_reason: null;
      skip_reason: null;
    }
  | {
      disposition: "invalid_prompt";
      blind_assignment_id: string;
      winner: null;
      tone_empathy_score: null;
      invalid_prompt_reason: InvalidPromptReason;
      invalid_prompt_note: string | null; // optional, trimmed
      skip_reason: null;
    }
  | {
      disposition: "skipped";
      blind_assignment_id: string;
      winner: null;
      tone_empathy_score: null;
      invalid_prompt_reason: null;
      skip_reason: SkipReason | null;
    };
```

- On commit of `invalid_prompt`:
  - Strip any pre-selected `tone_empathy_score` in the submitted payload (store `null`, never orphaned axis scores).
  - Exclude strictly from Elo, win-rate, tie-rate, and tone averages.
  - Increment `item.prompt_flags_count`; add `analyst_id` to `acted_by_analyst_ids`.
  - **Two-step quarantine guard**: on the 1st flag, set `prompt_status = "flagged_review"` (don't let one hasty click permanently drop a valid hard prompt). Move to `prompt_status = "quarantined"` and stop serving it once confirmed by a 2nd independent flag or curator review; if one analyst flags and another submits `"judged"`, surface the item in prompt triage.
- Tag schema version (`verdict_schema_version: "v2_split_invalid_prompt"` vs. `"v1_conflated_tie"`) so tie-rate charts mark the break cleanly instead of implying model behavior shifted overnight.

---

### Shared `Undo` snapshot invariant (covers all 4 fixes)

Store a single client-side `undo_snapshot` for the last committed action (regardless of whether it was `judged`, `invalid_prompt`, or `skipped`):
- `{ event_id, item_id, blind_assignment_id, side_assignment, prior_draft_state, disposition, undo_expires_at }`
- On `Undo`: call the retract endpoint (soft-retract with `retracted_at`, reverse the exact counter: `required_judgments_remaining` for `judged`, `prompt_flags_count` for `invalid_prompt`, `skip_count` for `skipped`), restore `prior_draft_state` (including `tone_empathy_score` and `invalid_prompt_reason`), and **preserve the same `side_assignment` on the reopened item** so A/B doesn't unexpectedly flip during an undo. Continue randomizing A/B sides on every fresh item load.
