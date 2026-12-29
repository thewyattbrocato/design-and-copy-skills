### Format assignment summary

| Task | Primary judging format | Essential UI safeguard |
| :--- | :--- | :--- |
| **1. Eighth-grade science rewrites** | Pairwise A/B comparison | Blinded, order-randomized, symmetric panes with no mid-batch reveal |
| **2. Clinic form OCR fields** | Field/span verification against source | Inline source display beside each field with `Missing in source` and `Illegible` flags |
| **3. Textbook photo screening** | Binary pass/fail checklist | `Unclear / Escalate` exit separated from `Pass` and `Fail` |
| **4. Chemistry lab-procedure drafts** | Multi-axis anchored rubric | Observable behavioral anchors per tier with a standalone, non-averaged safety gate |

---

### 1. Choosing the clearer, more natural eighth-grade science explanation
**Primary format:** **Pairwise A/B comparison**

- **Bias:** Relative side-by-side choice resists scale-calibration drift across reviewers far better than assigning standalone absolute scores, provided position and visual-authority cues are neutralized.
- **Agreement:** Reviewers align more consistently on *which of two drafts reads better* than on mapping subjective clarity and naturalness to a fixed rubric level when no canonical phrasing exists.
- **Speed:** Faster than rating both drafts separately on multi-axis rubrics; reviewers go straight to the comparative judgment instead of calibrating absolute scores twice.
- **Failure modes of alternatives:** A **binary pass/fail checklist** flattens real quality differences between two acceptable rewrites (forcing arbitrary thresholds or noisy ties). A **multi-axis anchored rubric** invites drifting, subjective thresholds because "natural phrasing" resists rigid standalone anchors and loses direct side-by-side contrast. **Field/span verification** does not apply because there is no canonical target text or structured source to match against.
- **Essential UI safeguard:** **Blinded, order-randomized, symmetric panes with no mid-batch reveal.** Strip model names, vendor tags, costs, and latencies before submission; randomize left/right assignment per record; give both panes identical width, typography, card tone, padding, and scroll behavior (with prompt context pinned above); and defer identity reveals until the batch closes so reviewers cannot memorize surface tells.

---

### 2. Checking extracted medication name, dosage unit, and refill date from a scanned clinic form
**Primary format:** **Field/span verification against source**

- **Bias:** Placing each extracted value directly next to the scanned form reduces recall errors and halo bias (where two accurate fields lead a skimming reviewer to miss a wrong digit or unit in the third).
- **Agreement:** Reviewers verify discrete, observable exact matches field by field rather than interpreting holistic document quality, keeping judgments tight and comparable.
- **Speed:** Faster than running rubrics or pairwise comparisons across candidates, and captures targeted field-level diagnostics in one pass (which exact field drifted).
- **Failure modes of alternatives:** A **binary pass/fail checklist** marks the whole record as failed without pinpointing whether the medication name, dosage unit, or refill date broke—losing the signal needed to debug OCR. A **multi-axis anchored rubric** adds fuzzy tiers where exact fidelity is required. **Pairwise A/B comparison** answers the wrong question (both candidate extractions can contain the wrong dosage unit while one still "wins").
- **Essential UI safeguard:** **Inline source display beside each field with distinct `Missing in source` and `Illegible` flags.** Show the scanned form region right next to the three extracted inputs so reviewers never verify from memory, and separate source-defect states (`Missing in source`, `Illegible`) from valid pipeline pass/fail outcomes so damaged or blank forms are never mislabeled as OCR extraction bugs.

---

### 3. Screening textbook photos for severe motion blur, cut-off margins, or exposed student full names
**Primary format:** **Binary pass/fail checklist** (three independent yes/no checks; any single defect blocks ingestion)

- **Bias:** Splitting screening into three concrete defect questions stops holistic "looks usable overall" impressions—preventing a sharp, well-framed photo from masking an exposed student full name.
- **Agreement:** Reviewers align much more reliably on narrow, observable yes/no criteria (backed by boundary examples for "severe" blur and "full name") than on graded quality labels.
- **Speed:** Highest throughput for a pre-ingestion queue; reviewers rapidly toggle the three checks with optional rationales only on edge cases rather than writing justifications on routine clean photos.
- **Failure modes of alternatives:** **Pairwise A/B comparison** breaks down on single-item gating (relative rank cannot decide whether an individual photo violates privacy or is unusable). A **multi-axis anchored rubric** slows throughput debating degrees of defect when ingestion needs a hard accept/reject decision. **Field/span verification** adds localization overhead where no extracted fields are being checked.
- **Essential UI safeguard:** **Separate `Unclear / Escalate` from `Pass` and `Fail`.** Place `Unclear / Escalate` (plus damaged-file exits like `Corrupted / Blank`) visibly outside the `Pass`/`Fail` controls with its own export status code—never inside a catch-all `Other` class—so borderline blur or partially obscured names neither slip past ingestion nor corrupt clean defect labels.

---

### 4. Scoring multi-paragraph chemistry lab-procedure drafts across factual precision, step completeness, and chemical-safety warnings
**Primary format:** **Multi-axis anchored rubric** (defaulting to 3 anchored tiers—`Weak`, `Mixed`, `Strong`—unless reviewers reliably distinguish 5 discrete observable definitions)

- **Bias:** Observable anchors tied to concrete text evidence (rather than bare 1–5 or 1–10 numbers) curb private scale drift across shifts and reduce halo bias from fluent prose.
- **Agreement:** Separating `factual precision`, `step completeness`, and `chemical-safety warnings` prevents reviewers from disagreeing silently over how to trade off accuracy against completeness or safety in a single number.
- **Speed:** More deliberate than a binary screen, yet far faster and more informative than running separate pairwise comparisons across three dimensions—especially when rationales remain optional on clear scores and are required only on hard fails or guideline flags.
- **Failure modes of alternatives:** **Pairwise A/B comparison** hides absolute defects (both drafts can omit a critical fume-hood or acid-dilution warning and still yield a winner) and obscures which axis drove the pick. A **binary pass/fail checklist** collapses actionable partial quality in factual precision and step completeness into coarse reject buckets. **Field/span verification** expects structured exact-match targets from a source artifact rather than open-ended prose judged for omitted hazards and procedural logic.
- **Essential UI safeguard:** **Observable behavioral anchors per tier with a standalone, non-averaged safety hard-fail gate.** Place a concise 1–2 line behavioral description directly under each axis label (with worked boundary examples in an inline drawer), and treat missing or dangerous chemical-safety warnings as an explicit hard-fail axis/flag so fluent writing or complete steps can never average away a hazard.

---

### Cross-screen operational guardrails
- **Honest exits outside valid classes:** Keep `Cannot judge / Skip` and `Flag guideline gap` visible in a quiet secondary row on all four screens—plus `Tie` and `Both weak` on Task 1—exported as distinct status codes rather than folded into `Tie` or `Other`.
- **Inline rules and targeted rationales:** Put concise decision rules and boundary examples in a collapsible inline drawer (never external-only wiki links or vanishing hover tooltips), and require short rationales only on exceptions (`Tie`, `Both weak`, `Unclear / Escalate`, safety hard fails, or guideline flags).
- **Input-safe shortcuts, Undo, and shift pacing:** Guard any single-key shortcuts against focused text inputs, editable fields, open dialogs, and active IME composition; pair Submit with an immediate Undo banner restoring the previous saved record; and show concrete queue counts (`14 / 80`) with gentle break cues rather than speed timers.
