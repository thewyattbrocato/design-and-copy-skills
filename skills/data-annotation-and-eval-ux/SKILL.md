---
name: data-annotation-and-eval-ux
description: >-
  Use when designing, building, reviewing or fixing human data-labeling tools, text-span annotation canvases, blind pairwise A/B preference graders, rubric-scoring consoles, or multi-annotator disagreement-adjudication screens, in any words - "RLHF grader", "compare two model outputs", "NER tagging UI", "labeling queue", "annotator disagreement", "anchored eval rubric", "blind A/B evaluation", "skip and tie buttons". Covers bias-resistant blind layout, evaluation-format selection, behavioral rubric anchors, escape hatches, overlapping-span clarity, inline guidelines, input-safe hotkeys with undo, dual-blind independence, and neutral adjudication. Not for consumer-facing AI chat or copilot screens (ai-interaction-design), user-research surveys or interviews (user-research-basics), learner quizzes and training feedback (practice-and-assessment), general checkout or settings forms (form-design), or standalone button wording (ux-microcopy).
---

# Data annotation and eval UX

Good annotation and human-evaluation screens protect dataset validity while keeping repetitive labeling fast and calm. They hide cues that steer judgment, give reviewers honest exits when inputs are broken or ambiguous, show concise rules right beside the item, and keep accidental keypresses from corrupting hours of work. The default draft ruins the data quietly: it exposes model names on fixed left/right panes, forces choices with bare 1–10 sliders and no tie or skip exit, blends overlapping text spans into unreadable tints, buries instructions in another tab, drops undo after submit, and lets single-key shortcuts fire inside note boxes.

## Do not produce

- Model names, vendor logos, cost/latency figures, or fixed left/right ordering on blind pairwise comparisons before submission, or instant post-submit reveals that teach surface tells during a live batch.
- Asymmetric comparison panes (unequal width, font size, card tint, or scroll behavior) that visually favor one side over another.
- Bare numeric scales (1–5 or 1–10 with no observable definitions) or evaluation screens missing escape hatches (`Tie`, `Both weak`, `Skip`, `Cannot judge`, or `Flag guideline gap`).
- Operational exits (corrupted, blank, unsupported language, broken prompt) dumped into a real dataset class like `Other` or lumped into `Tie`.
- Single-key shortcuts that fire while typing in text inputs, textareas, search boxes, `contenteditable` fields, open dialogs, or mid-IME composition — or immediate auto-advance with no Undo option.
- Overlapping span highlights painted with semi-transparent additive fills that mix into muddy colors with no non-color label, rail, or icon cue.
- Instructions pushed exclusively into an external wiki link or vanishing hover tooltips, or flat alphabetical lists of dozens of ungrouped labels.
- Adjudication screens that expose seniority badges, highlight one annotator visually, or pre-fill one reviewer's answer as the default final verdict.
- Visible benchmark, canary, or honeypot badges on QA control items during live labeling, or forced multi-sentence rationales on every straightforward item.
- Labeling-tool chrome (A/B blinding, hotkey legends, queue counters, ETA/break bars, rubric flags, adjudication panels) bolted onto simple consumer feedback bars or end-user surveys.
- Invented agreement scores, accuracy rates, kappa targets, or speed claims nobody supplied.

## When to use

- Designing, building, critiquing or fixing blind pairwise A/B evaluation screens, RLHF preference consoles, or multi-axis rubric-scoring tools.
- Designing text-span / entity tagging interfaces, document or image classification queues, large-taxonomy selectors, or QA benchmark handling.
- Picking the right human-evaluation format (pairwise vs binary checklist vs anchored rubric vs field/span verification).
- Designing dual-blind labeling workflows, disagreement-adjudication views, guideline drawers, hotkey ergonomics, and Undo recovery.

## When not to use

- End-user AI copilots, chat answers, citations, or inline edit-review cards facing customers: `ai-interaction-design`, if installed.
- Customer interviews, post-cancellation surveys, Likert questionnaires, or qualitative synthesis: `user-research-basics`, if installed.
- Learner quizzes, onboarding drills, mastery checks, or wrong-answer training feedback: `practice-and-assessment`, if installed.
- General web forms, sign-up flows, checkout fields, or settings pages: `form-design`, if installed.
- Standard sortable record tables without labeling/adjudication workflows: `data-tables`, if installed. Short UI copy wording alone: `ux-microcopy`, if installed. Baseline Tab/focus fixes: `ui-polish-pass`, if installed. Broad app-wide command palettes unrelated to labeling queues: `keyboard-and-command-workflows`, if installed.
- User-facing abuse enforcement, appeals, and blurred-media safety moderation flows sit outside core evaluation UX; borrow only the neutral-review principles here when asked.
- Explicit user instructions or an existing evaluation protocol win over defaults. If an existing evaluation screen already blinds cleanly, anchors scores, separates exits, and supports Undo, affirm what works and fix only the specific remaining defects.

## When facts are missing

Infer the evaluation stakes, annotator familiarity, and batch length from the brief, and state key assumptions in one short line only when helpful. Never invent kappa figures, inter-annotator agreement percentages, sample sizes, latency numbers, or model benchmarks; use clearly realistic sample content in HTML mockups and leave unconfirmed operational thresholds as plain prose choices rather than fake stats.

## Decisions, in order

Start at the decision the request touches. Open a reference file only when the task enters that area — skip all three on a consumer-feedback guard, a survey-research question, or a narrow fix already covered here.

1. **Confirm this is an internal annotation or evaluation task.** Default: keep simple consumer feedback controls (like a lightweight thumbs-up/down or Yes/No rating with an optional note) calm and minimal, and keep customer research inside interview/survey methods. Stop here on those requests: do not load any reference file, and do not add blinding notices, hotkey legends, queue counters, break timers, rubric flags, or adjudication controls.
2. **Match the judging format to the task.** Default: use **pairwise A/B comparison** for subjective preferences with no single right answer; **binary pass/fail checklists** for crisp objective criteria or hard defects; **multi-axis anchored rubrics** when quality spans distinct dimensions where one scalar hides critical failures (especially safety vs accuracy); and **field/span verification** when reviewers check extracted values directly against a source document. See [blind comparison and rubrics](references/blind-comparison-and-rubrics.md).
3. **Blind and equalize every comparison.** Default: strip model names, vendor tags, costs, and latencies before submission; randomize left/right (A/B) order per record and store the hidden mapping only after submit; give both panes identical width, typography, card treatment, and scroll behavior. Hold back individual item reveals until the batch closes (or separate calibration sessions) so reviewers do not memorize surface tells. See [blind comparison and rubrics](references/blind-comparison-and-rubrics.md).
4. **Separate valid judgments from escape hatches and operational exits.** Default: pair every winner/class control with explicit non-forced exits — `Tie` (equal quality on a valid prompt), `Both weak` (both fail), `Cannot judge` / `Skip` (malformed, corrupted, unsupported language, or missing context), and `Flag guideline gap` (ambiguous rule). Keep operational exits out of real model classes such as `Other`, and record them distinctly in the exported schema.
5. **Anchor every rating scale and keep concise rules inline.** Default: replace bare 1–5 or 1–10 numbers with short, observable behavioral anchors describing low, middle, and high tiers (or one anchor per point). Place concise, searchable rules and boundary examples in a collapsible inline drawer or side strip reachable by mouse and keyboard — never exclusively in an external wiki link or vanishing hover tooltip. See [queues, spans and shortcuts](references/queues-spans-and-shortcuts.md).
6. **Design labeling canvases, taxonomies, and overlaps for rapid scanning.** Default: group large label sets (more than roughly 12 classes) into shallow named categories with type-ahead filtering and clear single-label vs multi-label rules. On text/span annotation, disambiguate overlapping spans with stacked underlines, offset rails, or paired chips plus text/number cues so color alone never carries meaning and fills never blend muddy. See [queues, spans and shortcuts](references/queues-spans-and-shortcuts.md).
7. **Protect throughput with guarded hotkeys, Undo, and paced queues.** Default: offer visible numbered single-key shortcuts only for frequent labeling actions, with listeners that ignore inputs, textareas, search fields, editable regions, open dialogs, and active IME composition (`isComposing` or legacy `keyCode === 229`). Pair Submit with an explicit Undo affordance for the previously saved item (and draft saving where work takes multiple steps). Gate mandatory written rationales on ties, low confidence, escalations, or ambiguity flags rather than every obvious pass. Show honest queue progress (`14 / 80`) and gentle break cues across long shifts. See [queues, spans and shortcuts](references/queues-spans-and-shortcuts.md).
8. **Preserve independence in dual labeling and fairness in adjudication.** Default: hide peer labels and identities until both annotators submit independently; keep benchmark/QA check items visually indistinguishable from ordinary records (use them for calm coaching and guideline checks, never punitive traps). In disagreement adjudication, show source context and field-level agree/disagree cues (not color alone) alongside neutral aliases (`Annotator 1`, `Annotator 2`) and each rationale, start the final decision form neutral (never pre-filled from seniority), and separate guideline-gap root causes from reviewer slips or damaged source records. See [agreement and adjudication](references/agreement-and-adjudication.md).

## Judgment calls

- **Pairwise vs multi-axis rubric.** Default: pairwise A/B when relative preference matters more than absolute score (tone, naturalness, creative polish). Change to a multi-axis anchored rubric when separate dimensions must not trade off silently (factual correctness, completeness, safety).
- **3-point vs 5-point anchored scale.** Default: 3 clearly anchored levels (weak / mixed / strong) when reviewers are new or batches are large and speed matters. Change to 5 points only when every single point has a distinct, observable definition reviewers consistently tell apart.
- **Optional vs required rationale.** Default: optional on straightforward wins and clear passes; required on `Tie`, `Both weak`, `Cannot judge`, `Flag guideline gap`, safety fails, or adjudication verdicts. Change to required on all items only during small calibration pilots.
- **Post-submit model reveal.** Default: never reveal model identity item-by-item during an active blind batch. Change to post-batch reveal or dedicated calibration review only after all blind labels are locked.
- **Partial existing polish.** Default: when a user asks to fix only named defects on an otherwise solid evaluation screen, acknowledge what already works and change only those items.

## Output

- Lead directly with what was asked: a single self-contained HTML file for a `build` (inline CSS/SVG, system fonts only, zero external requests, static-first semantic HTML so all sample states render visibly with JS disabled, light-default palette unless dark mode is requested, cleanly fitted inside 1280×800 with no clipping or horizontal overflow); harm-ranked findings with concrete fixes for a `critique` (opening with what works, if any); one committed choice per item for a `choose`; exact structure and states for a `layout` or `polish`; or a concise direct answer for an `explain`.
- Match depth to scope: on a narrow fix, word-capped explanation, or guard scenario, include only the rules that apply and avoid dumping untouched references or checklists.
- Honor every stated word cap strictly by counting words.
- Do not append generic boilerplate disclaimers, "not tested live" footers, or invented improvement percentages.

## Quick checks

- Are comparisons blinded, order-randomized, and visually symmetric before submit, with no item-level model reveals mid-batch?
- Are `Tie`, `Both weak`, `Cannot judge` / `Skip`, and `Flag guideline gap` visible and separated from real classes like `Other`?
- Do scales use observable behavioral anchors rather than bare numbers, and are concise guidelines reachable inline?
- Are overlapping spans readable without muddy color blending, using non-color cues alongside color?
- Are hotkeys clearly guarded against focused text inputs and IME composition, paired with Undo on the previous saved item?
- Are large label lists grouped and filterable, with benchmark QA items visually hidden and long shifts paced?
- Does adjudication keep neutral aliases, field-level agree/disagree cues beyond color, a neutral non-prefilled verdict form, and separate rubric-gap vs annotator-error tracking?
- On simple consumer feedback bars or customer surveys, was all internal annotation/eval chrome left out?

## References

Open only the file needed for the current request; skip all three on guard tasks or narrow single-point fixes.

- [blind-comparison-and-rubrics.md](references/blind-comparison-and-rubrics.md): load when choosing an evaluation format, building blind pairwise A/B screens, designing anchored rubric levels, or setting rationale and reveal rules.
- [queues-spans-and-shortcuts.md](references/queues-spans-and-shortcuts.md): load when building text-span or entity tagging interfaces, organizing large label taxonomies, writing inline guideline drawers, wiring guarded hotkeys and Undo, or pacing long labeling shifts.
- [agreement-and-adjudication.md](references/agreement-and-adjudication.md): load when designing dual-blind labeling, benchmark QA check hygiene, disagreement-adjudication consoles, neutral aliases, or export metadata separating rubric gaps from data errors.
