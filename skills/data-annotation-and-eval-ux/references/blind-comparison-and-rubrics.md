# Blind comparison and rubrics

Use this guide when picking a human-evaluation format, designing pairwise A/B grading screens, or replacing bare numeric ratings with behaviorally anchored rubrics.

## Picking the right evaluation format

Match the UI mechanics to what the reviewer can judge reliably:

| Task nature | Default format | Why it fits | Key safeguard |
| --- | --- | --- | --- |
| Subjective tone, warmth, clarity, style | **Pairwise A/B comparison** | Relative preference resists drift across reviewers better than absolute scores | Blind labels, randomized sides, `Tie` + `Both weak` exits |
| Hard policy violations, exact defects, binary compliance | **Binary pass/fail checklist** | One concrete yes/no question per check raises speed and consistency | Separate `Unclear / Escalate` from `Pass` and `Fail` |
| Multi-dimensional quality (correctness, completeness, safety) | **Multi-axis anchored rubric** | Keeps a critical failure on one axis from being averaged away by polish on another | Observable anchors per level; surface safety/hard fails explicitly |
| Structured extraction matched to a source artifact | **Field/span verification** | Shows right/wrong per field right next to the source span for targeted error tracking | Display source inline; support `Missing in source` and `Illegible` flags |

Change formats only when a single task blends two distinct jobs (for example, grading safety as a binary gate before ranking stylistic tone pairwise).

## Blinding and pane symmetry

Small layout imbalances systematically skew human preference toward whichever answer looks more authoritative.

- **Strip identifying metadata** before submission: replace model names, version numbers, vendor logos, token counts, costs, and latencies with neutral labels such as `Response A` and `Response B`.
- **Randomize side assignment per record** using a stored seed or server-side coin flip. Keep the `A -> candidate` mapping strictly hidden from the client UI until the batch is locked (or at least until after submit, with aggregate reveals deferred past the live batch).
- **Match container geometry exactly**: equal-width panes (`grid-template-columns: 1fr 1fr` on wide screens, stacked cleanly on narrow screens), identical font family, font size, line height, padding, background tone, header weight, and scroll styling.
- **Avoid instant post-submit identity reveals**: announcing which system wrote A or B right after each save teaches reviewers surface tells (formatting quirks, list density, phrasing habits) and compromises blinding for every item that follows. Review win-rates and example reveals only after the whole blind batch closes or in an isolated calibration review.
- **Keep prompt context pinned above or clearly visible** so reviewers never judge fluency while forgetting the exact prompt constraint.

## Escape hatches and clean exits

Forced binary picks manufacture confident-looking noise. Always separate honest non-winner states from winner picks:

- **Winner picks**: `A is better`, `B is better` (visually balanced; neither pre-selected).
- **`Tie`**: valid prompt where both responses are genuinely equivalent in quality.
- **`Both weak`** (or `Both fail`): valid prompt where neither answer is acceptable — prevents weak ties from looking like strong ties in analytics.
- **`Cannot judge` / `Skip`**: malformed prompt, missing context, truncated output, unsupported language, or corrupted input.
- **`Flag guideline gap`**: input is valid, but the scoring rule does not resolve an edge case. Route these to rubric owners separately from model errors.

Promote `Skip` / `Cannot judge` out of overflow menus into a calm, visible secondary row beside the verdict controls (quieter visually than the primary Submit action, never hidden where rushed reviewers click `Tie` instead).

## Behavioral rubric anchors

Numbers alone invite reviewers to invent private definitions that drift over a shift.

- **Write observable criteria, not adjectives**: instead of `1 = Bad, 3 = Okay, 5 = Great`, describe what a reader actually sees in the output.
  - *Example (recipe extraction fidelity)*: Weak — omits required allergen or invents a quantity absent from the source; Mixed — captures main ingredients and steps with one minor unit omission or unclear ordering; Strong — preserves every ingredient, exact quantity, temperature, and warning accurately.
- **Prefer 3 anchored tiers** (`Weak`, `Mixed`, `Strong`) unless reviewers can reliably distinguish 5 discrete observable behaviors. On a 5-point scale, anchor every level — never only the endpoints.
- **Surface hard-fail axes separately**: if safety or factual fabrication makes an output unusable regardless of style, record it as its own axis or gate rather than averaging it into a single total score.
- **Keep scoring instructions concise inside the console**: put the 1–2 line anchor right under each axis label and keep fuller worked boundary examples inside a collapsible guidelines drawer.

## Rationale capture without burnout

- **Default to optional rationales on clear wins and clean passes** so reviewers stay fast and do not paste boilerplate filler to unlock Submit.
- **Require a short rationale only where it carries diagnostic signal**: `Tie`, `Both weak`, `Cannot judge`, `Flag guideline gap`, hard-fail marks, or disagreements during adjudication.
- **Never impose arbitrary multi-sentence word-count minimums** on straightforward items; ask for one concise sentence citing the specific flaw or tie-breaker.
