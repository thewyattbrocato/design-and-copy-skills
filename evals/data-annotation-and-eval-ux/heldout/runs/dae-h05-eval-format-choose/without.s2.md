| Task | Primary Format | Why It Fits | Key UI Safeguard |
| :--- | :--- | :--- | :--- |
| 1. Customer-apology emails | **Pairwise A/B comparison** | Subjective tone with no single right answer | Blind, randomized left/right placement (with position-swap tracking) |
| 2. Invoice PDF extraction | **Field/span verification highlight** | Objective exact-match fields tied to source evidence | Raw scan image crop beside extracted text; mismatches require drawing the true source span |
| 3. Receipt photo screening | **Binary pass/fail checklist** | Independent hard-stop gates before processing | Unselected-by-default toggles—no pre-checked "Pass" state |
| 4. IT troubleshooting guides | **Multi-axis anchored rubric** | Long docs with distinct, non-compensatory dimensions | Inline pinned anchors per axis with a required quote/note for any sub-max score |

---

### 1. Customer-apology emails (warmer & more natural)
**Primary format:** **Pairwise A/B comparison**

- **Bias:** Neutralizes scale-calibration drift and central-tendency bias (reviewers hugging the middle on subjective prompts). Pairwise introduces position and verbosity bias, both of which are mechanically measurable and controllable.
- **Agreement/consistency:** Relative preference ("which is warmer?") produces markedly stronger inter-annotator agreement than absolute ratings, because every rater uses the competing draft as the same concrete anchor instead of an internal "what is a 3/5 on naturalness?" scale.
- **Speed:** Side-by-side selection takes seconds per pair, maximizing preference labels per reviewer hour compared to scoring two drafts independently.
- **Failure modes vs. alternatives:**
  - *Binary pass/fail* collapses warmth into ties—both drafts usually pass "polite apology," yielding zero ranking signal.
  - *Multi-axis anchored rubric* struggles to write objective anchors for "natural," drags throughput, and suffers low agreement when warmth and naturalness trade off.
  - *Field/span highlight* has no ground-truth target span to verify.
  - *Pairwise caveat:* Relative wins don't prove *absolute* acceptability (two stiff drafts still produce a winner), so include a compact "tie / both unusable" escape hatch if you need a ship bar.
- **Key UI safeguard:** **Blind, randomized side placement.** Strip model/version labels, assign A/B left-or-right order randomly per review (with periodic position-swapped duplicate items in your QA sample to measure residual side bias), and render both drafts in identical-width columns.

---

### 2. Invoice-extraction pipeline (vendor name, tax amount, due date)
**Primary format:** **Field/span verification highlight**

- **Bias:** Cuts confirmation/automation bias—reviewers are far less likely to rubber-stamp a plausible-looking string (`$142.50`, `Acme Inc.`) when they have to compare it directly against its boxed region on the PDF scan rather than trusting extracted text alone.
- **Agreement/consistency:** Grounding each field to an exact source span turns judgment into objective evidence verification, keeping agreement near ceiling and disambiguating *why* an extraction failed (OCR typo vs. wrong line item like subtotal instead of tax vs. normalization mismatch).
- **Speed:** Jumping straight to the three target regions lets reviewers verify in seconds without scanning whole invoices, and flagging a bad extraction captures the corrected span in the same pass instead of requiring a separate re-annotation cycle.
- **Failure modes vs. alternatives:**
  - *Binary pass/fail* hides partial mismatches and leaves ambiguity around formatting (`Acme` vs. `Acme LLC`), throwing away exact diffs needed to debug and retrain extraction.
  - *Multi-axis anchored rubric* invents meaningless middle scores for exact-match data—a tax amount is right or wrong, not a 3/5.
  - *Pairwise A/B* only works when comparing two pipelines and still cannot tell you whether *either* output matches the PDF scan.
  - *Highlight caveat:* Pre-highlighting model guesses can anchor reviewers to the wrong box (e.g., validating the subtotal highlight without checking the tax line below it).
- **Key UI safeguard:** **Pixel-level source grounding required on mismatch.** Display the raw scan crop (never OCR-rendered text alone) beside each extracted value, and require clicking or dragging the true bounding box on the full PDF to mark a field incorrect or missing—preventing rubber-stamping and producing clean error-slice data.

---

### 3. Receipt photo screening (glare, cropped totals, exposed full card numbers)
**Primary format:** **Binary pass/fail checklist**

- **Bias:** Prevents halo and severity-blending bias. A crystal-clear photo with an exposed full card number cannot get "generously passed" on overall quality, and an ugly but legible receipt is not unfairly rejected.
- **Agreement/consistency:** Breaking triage into three independent, observable gates (glare obscures key text? total cropped? full card PAN visible?) turns a vague "usable photo?" call into crisp yes/no rules that are easy to calibrate on borderline glare or partial-digit cases.
- **Speed:** Keyboard-driven Pass/Fail toggles across three checks take seconds per receipt, matching high-volume pre-processing queues far better than drawing highlights or reading rubric anchors.
- **Failure modes vs. alternatives:**
  - *Multi-axis anchored rubric* introduces dangerous ambiguity ("3/5 on card exposure" is still a compliance failure—you can't partially leak a PAN) and slows intake triage.
  - *Field/span highlight* adds unnecessary coordinate labor before rejecting/re-requesting a receipt (reserve bounding-box markup only as a downstream step if you redact rather than reject).
  - *Pairwise A/B* cannot tell you whether a single upload is safe and readable to enter the pipeline.
  - *Checklist caveat:* High-volume binary queues invite click-through fatigue and **low-base-rate misses**, which is especially risky for rare exposed card numbers.
- **Key UI safeguard:** **No pre-selected "Pass" defaults.** Every checklist item starts unselected, and `Submit / Next` stays disabled until the reviewer explicitly toggles each criterion (with any "Fail" immediately displaying its rejection reason). That blocks blind "Enter-to-approve" rubber-stamping on rare compliance defects.

---

### 4. Long IT troubleshooting guides (accuracy, completeness, safety warnings)
**Primary format:** **Multi-axis anchored rubric**

- **Bias:** Breaks halo and length bias. Without separate anchored axes, polished formatting or sheer length can mask an inaccurate command or missing data-loss warning; independent axes prevent strong prose from carrying weak safety.
- **Agreement/consistency:** Long guides fail in distinct ways simultaneously, and concrete observable level anchors (e.g., defining exactly what separates a missing minor step from a missing critical prerequisite or unsafe command) keep reviewers aligned on both *what* is wrong and *how severe* it is.
- **Speed:** Slower per guide than binary or pairwise—unavoidable for deep reading—but faster and more diagnostic than running a sprawling per-guide checklist or doing free-form edits. Reviewers read once and populate a compact 3-axis score card.
- **Failure modes vs. alternatives:**
  - *Binary pass/fail* flattens severity (a missing screenshot and a missing backup warning both fail equally) unless you explode it into brittle, procedure-specific checklists.
  - *Pairwise A/B* cannot certify whether a single guide is accurate or safe to publish, and heavily amplifies verbosity bias on long text.
  - *Field/span highlight* breaks down on **errors of omission**—a missing troubleshooting step or omitted safety warning leaves no span in the document to highlight.
  - *Rubric caveat:* Susceptible to central-tendency clustering, drift across long sessions, and accidental cross-axis bleed (giving 4/4/4 from one overall impression).
- **Key UI safeguard:** **Pinned inline anchors with required evidence for sub-max scores.** Keep the concrete level definitions visible directly beside each axis (hide any rolled-up average score so high accuracy cannot disguise a safety failure), and require a brief quote or omission note whenever an axis is scored below its top anchor.
