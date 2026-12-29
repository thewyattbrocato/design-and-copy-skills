| Task | Primary Format | Essential UI Safeguard |
| :--- | :--- | :--- |
| 1. Eighth-grade science rewrites (readability/naturalness) | **Pairwise A/B comparison** | Blind, randomized left/right slot assignment |
| 2. Clinic form OCR (medication, unit, refill date) | **Field/span verification against source** | Linked source-crop zoom + un-prefilled verdict controls |
| 3. Textbook photo screening (blur, margins, student names) | **Binary pass/fail checklist** | Un-checked per-criterion toggles with automatic hard-fail routing |
| 4. Chemistry lab-procedure drafts (precision, steps, safety) | **Multi-axis anchored rubric** | Separate per-axis inputs with inline anchors and no composite score |

---

### 1. Rewritten Eighth-Grade Science Explanations
**Primary format: Pairwise A/B comparison**

* **Why it beats the alternatives:**
  * **Bias:** Avoids the strict-vs.-lenient rater drift and central-tendency bias common in **multi-axis anchored rubrics** when there is no canonical phrasing. Position bias is introduced, but it is mechanically easier to neutralize than subjective scale interpretation.
  * **Agreement:** Relative judgments produce higher inter-rater reliability on subjective traits like clarity and naturalness than absolute Likert-style scoring, where reviewers disagree on what separates a "3" from a "4."
  * **Speed:** Reviewing both variants head-to-head and picking a winner is faster than filling out multiple anchored scales per rewrite.
  * **Failure modes:** A **binary pass/fail checklist** collapses meaningful readability differences into noisy ties, and **field/span verification** does not apply without ground-truth fields. Pairwise's main failure mode is having no absolute quality floor (selecting the better of two confusing explanations), which can be caught separately via a lightweight rejection flag or upstream quality filter.
* **Essential UI safeguard:** **Blind, randomized left/right presentation.** Randomly swap placement across reviewers (and hide model/author origin) with position logged in the output schema so position bias cancels out in aggregate and can be monitored in QA.

---

### 2. Clinic Form OCR Extraction
**Primary format: Field/span verification against source**

* **Why it beats the alternatives:**
  * **Bias:** Tying each verdict directly to a region on the scan reduces confirmation/plausibility bias (rubber-stamping "50 mg" or a valid-looking date without verifying the handwriting) compared to holistic review.
  * **Agreement:** Comparing extracted strings character-for-character against explicit source spans yields near-ceiling agreement, unlike **multi-axis rubrics** that introduce subjective partial-credit debates over clinical text.
  * **Speed:** Direct field-to-crop verification is faster and less fatiguing than hunting repeatedly across a dense scanned form for each item on a document-level **binary checklist**.
  * **Failure modes:** **Pairwise A/B** cannot validate correctness against the ground-truth scan (both candidates can be wrong). A document-level **binary checklist** hides *which* field failed, blocking targeted OCR diagnostics (e.g., `mg` vs. `mcg` confusions or transposed refill digits). A **rubric** masks safety-critical exact-match errors inside smoothed scores.
* **Essential UI safeguard:** **Synchronized side-by-side bounding-box linking with auto-zoom.** Selecting each extracted field jumps to and magnifies its corresponding source crop on the scan—with no "approve all" shortcut—forcing visual inspection of the underlying glyphs before a field can be marked verified.

---

### 3. Uploaded Textbook Photo Screening
**Primary format: Binary pass/fail checklist**

* **Why it beats the alternatives:**
  * **Bias:** Atomic, observable defect checks (severe blur, cut-off margins, exposed full name) curtail halo bias (letting a sharp photo pass despite a student's name in the corner) that degrades **rubric** ratings.
  * **Agreement:** Decomposing ingestion criteria into concrete yes/no gates yields far tighter agreement than holistic pass/fail judgments or bordered **multi-axis rubric** scales ("moderate blur = 2 or 3?").
  * **Speed:** Built for high-throughput triage—reviewers check only the three blocking defects without scoring irrelevant prose/quality dimensions or evaluating pairs.
  * **Failure modes:** **Multi-axis rubrics** risk compensatory scoring (high legibility offsetting an exposed student name—a privacy incident). **Pairwise A/B** fails as an ingestion gate because the better of two non-compliant photos still must be blocked. **Field/span verification** adds unnecessary bounding-box overhead when the pipeline only needs an ingest-vs.-block decision plus a rejection reason for user re-upload.
* **Essential UI safeguard:** **Independent, initially unset defect toggles with non-compensatory hard-fail routing.** Every criterion defaults to unselected (never pre-checked "Pass"), and checking any single defect—especially exposed student PII—automatically locks the overall outcome to Reject so no weighting or accidental click-through can ingest a failing image.

---

### 4. Chemistry Lab-Procedure Drafts
**Primary format: Multi-axis anchored rubric**

* **Why it beats the alternatives:**
  * **Bias:** Concrete behavioral anchors on each dimension curb halo and polish bias—preventing fluent writing or thorough step counts from inflating scores on factual precision or chemical safety.
  * **Agreement:** Scoring orthogonal axes separately against explicit anchor definitions (e.g., missing PPE/ventilation warnings vs. minor procedural omission) produces much stronger per-dimension agreement than unanchored scales or holistic preference.
  * **Speed:** Faster and far more tractable than **field/span verification** across multi-paragraph free-form text, and more efficient than repeated **pairwise** tournaments when you need absolute readiness scores for a single draft.
  * **Failure modes:** **Pairwise A/B** conflates all three risks into one preference, allowing a polished draft that omits a fume-hood warning to beat an awkward but safe draft. **Binary pass/fail checklists** either discard actionable severity nuance or explode into brittle, unmaintainable rule lists. **Field/span verification** breaks down because there is no single canonical source document for valid lab-procedure phrasing.
* **Essential UI safeguard:** **Separate per-axis inputs with inline behavioral anchors and no displayed composite score.** Keep anchor text visible right beside each rating option (not hidden behind a tooltip/modal) and withhold any rolled-up average on the review screen so reviewers evaluate safety warnings independently and critical hazards cannot be masked by strong precision or completeness scores.
