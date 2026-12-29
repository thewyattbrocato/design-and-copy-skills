| Task | Committed Primary Format |
| --- | --- |
| 1. Eighth-grade science explanation clarity | Pairwise A/B comparison |
| 2. Clinic-form OCR extraction check | Field/span verification against source |
| 3. Textbook-photo pre-ingestion screening | Binary pass/fail checklist |
| 4. Chemistry lab-procedure draft scoring | Multi-axis anchored rubric |

---

### 1. Eighth-grade science explanations — **Pairwise A/B comparison**
- **Bias:** Relative side-by-side judgment removes the need to grade prose against an imagined "ideal" rewrite, resisting the anchor and scale drift that creep into absolute ratings when wording is subjective.
- **Agreement:** Reviewers agree more reliably on which of two concrete explanations reads more clearly and naturally than on assigning standalone numeric scores to style and readability.
- **Speed:** One head-to-head pick is faster than scoring both rewrites separately across multiple rubric dimensions.
- **Failure modes:** A **binary pass/fail checklist** cannot rank two acceptable rewrites; a **multi-axis anchored rubric** adds scoring overhead and invites disagreement over subjective thresholds; **field/span verification** does not apply because there is no canonical phrasing or source span to match. Pairwise's own failure mode is forced-choice noise when outputs are equivalent or broken, so the verdict row also needs distinct `Tie`, `Both weak`, and `Cannot judge` / `Skip` exits (with short rationales required only on non-winner picks).
- **Essential UI safeguard:** **Blind, order-randomized, visually symmetric panes with no mid-batch reveals** — strip system/model IDs, latency, and cost metadata; randomize left/right assignment per item with the mapping hidden until the batch closes; and keep width, font, tint, padding, and scroll behavior identical so layout cues cannot steer preference.

### 2. Scanned clinic-form OCR — **Field/span verification against source**
- **Bias:** Placing each extracted value beside the scanned region grounds judgment in the source image and reduces automation bias from fluent-looking OCR guesses.
- **Agreement:** Checking discrete, observable targets (medication name, dosage unit, refill date) produces crisp exact-match decisions rather than subjective holistic impressions.
- **Speed:** Reviewers jump straight to the three target fields and record pass/mismatch diagnostics in one pass without writing prose or re-scoring the rest of the form.
- **Failure modes:** **Pairwise A/B comparison** compares two extractions without confirming either matches the scan; a **binary pass/fail checklist** at the document level collapses which field failed and hides error distribution across medication name vs. dosage unit vs. refill date; a **multi-axis anchored rubric** introduces fuzzy partial-credit tiers where exactness is required and risks letting two correct fields mask a wrong dosage unit.
- **Essential UI safeguard:** **Inline source-span juxtaposition paired with explicit `Missing in source` and `Illegible` exits** — show each extracted field directly beside its scan region and keep unreadable or absent source values out of OCR `Pass`/`Fail` counts via separate export status codes so damaged forms are not mislogged as pipeline errors.

### 3. Uploaded textbook-photo screening — **Binary pass/fail checklist**
- **Bias:** Three concrete defect toggles (severe motion blur, cut-off margins, exposed student full names) remove scalar middle-ground bias and keep reviewers focused on observable ingestion gates.
- **Agreement:** Answering independent yes/no defect questions keeps judgments consistent across shifts, especially when paired with concise inline boundary rules (e.g., what qualifies as *severe* blur or a *cut-off* margin) rather than vague severity levels.
- **Speed:** For high-volume pre-ingestion triage, independent binary checks clear clean uploads far faster than anchored rubrics, span linking, or comparative layouts (especially with Undo recovery for mis-clicks).
- **Failure modes:** **Pairwise A/B comparison** ranks photos against each other instead of enforcing an ingestion threshold; **field/span verification** adds unnecessary transcription/linking overhead for blur and margin checks; a **multi-axis anchored rubric** slows triage and risks blurring hard privacy or legibility defects into a composite score.
- **Essential UI safeguard:** **Dedicated `Unclear / Escalate` (and `Corrupted / Blank`) exit separate from `Pass` and `Fail`** — record ambiguous blur, partially hidden text, or broken files under their own operational export codes so reviewers are never forced to guess `Pass` (risking leaked student names or unusable pages) or inflate defect metrics.

### 4. Chemistry lab-procedure drafts — **Multi-axis anchored rubric**
- **Bias:** Concrete, observable tier descriptions replace bare 1–5 numbers, preventing reviewers from inventing private definitions that drift mid-shift or letting fluent prose create a halo effect across accuracy and safety.
- **Agreement:** Splitting factual precision, step completeness, and chemical-safety warnings onto separate axes with shared criteria keeps reviewers evaluating the same observable behaviors instead of blending disparate dimensions into one impression. (A 3-tier `Weak` / `Mixed` / `Strong` anchor structure works well unless reviewers can reliably distinguish five discrete behaviors.)
- **Speed:** One structured pass captures all three dimensions cleanly — slower per draft than a single pairwise click, but much faster and cleaner than running separate review queues or reconciling holistic disagreements (keep rationales optional on clean passes and required only on weak/safety-fail or guideline-gap marks).
- **Failure modes:** **Pairwise A/B comparison** shows only which draft is relatively better, not whether the winner is accurate or safe (both drafts can omit a critical warning); a **binary pass/fail checklist** loses diagnostic signal on partially complete multi-paragraph drafts; **field/span verification** breaks down on open-ended generated procedures without a single ground-truth document to match verbatim.
- **Essential UI safeguard:** **Observable behavioral anchors on every tier with an unmasked, non-averaged hard-fail flag for chemical-safety warnings** — never hide safety inside a blended composite score, so a missing or unsafe warning fails the draft outright regardless of strong precision or completeness ratings.
