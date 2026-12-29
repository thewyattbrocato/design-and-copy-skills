Here is the recommended one-to-one format assignment for the four review screens, followed by the trade-offs against the other formats and one essential UI safeguard per screen.

| Task | Primary Judging Format |
| --- | --- |
| 1. Eighth-grade science explanation rewrites | **Pairwise A/B comparison** |
| 2. Clinic form OCR extraction | **Field/span verification against source** |
| 3. Textbook photo pre-ingestion screening | **Binary pass/fail checklist** |
| 4. Chemistry lab-procedure drafts | **Multi-axis anchored rubric** |

---

### 1. Rewritten Eighth-Grade Science Explanations
**Primary format:** **Pairwise A/B comparison**

* **Bias:** Side-by-side ranking eliminates cross-rater scale-calibration drift (leniency/severity and central-tendency bias) that hits absolute rubrics when there is no canonical phrasing. Position bias and surface-polish/verbosity bias remain risks, whereas a binary checklist forces an arbitrary readability cutoff and field verification assumes an extractive reference that does not exist.
* **Agreement:** Raters agree far more reliably on relative judgments (*“which reads more clearly?”*) than on independent numeric scores, turning subjective phrasing preferences into directional signal instead of scale-offset noise. It also avoids the threshold disagreements of a binary pass/fail gate on borderline prose.
* **Speed:** One comparative read and click is substantially faster than evaluating multiple rubric axes or auditing word-level spans, keeping throughput high for iterative prompt/model tuning.
* **Failure modes:** The main risks are **missing an absolute quality floor** (preferring the clearer of two confusing or inaccurate rewrites) and **verbosity masking dropped concepts**. Allowing a tie or “both unacceptable” option curbs forced-choice noise, though you should pair periodic audits or upstream accuracy checks if absolute publishability matters.
* **Essential UI safeguard:** **Per-item blinded, randomized A/B placement** with neutral labels (e.g., *Draft 1 / Draft 2*) so variant identity and slot position cannot systematically bias preference.

---

### 2. Clinic Form OCR Extraction
**Primary format:** **Field/span verification against source**

* **Bias:** Forcing verification against the exact image span counters automation and plausibility bias (mentally auto-correcting `mcg` to `mg` or `0` to `O`). Pairwise comparison can reward a neater-looking hallucination, and a multi-axis rubric softens exact-string errors into subjective impression scores.
* **Agreement:** Highest inter-annotator agreement of the four formats for structured fields—every rater checks the same discrete targets (`medication_name`, `dosage_unit`, `refill_date`) character by character. It beats document-level binary pass/fail, which loses which field failed and conflates missing, illegible, and misread values.
* **Speed:** Jumping straight to three targeted source regions is faster and less error-prone than scoring a full form under a rubric, and records exact error types and corrections in a single pass instead of triggering separate adjudication.
* **Failure modes:** Primary risks are **rubber-stamping crisp-looking OCR output** (missing subtle clinical differences like `mg`/`mcg` or swapped `MM/DD` vs. `DD/MM` dates) and **normalization drift** (inconsistent rules on casing, punctuation, or whitespace). Pairwise also fails when *both* pipelines misread the same field.
* **Essential UI safeguard:** **Linked source-span highlighting with a zoomed image crop pinned directly beside each raw extracted string** (no auto-formatting), forcing direct glyph-to-glyph comparison rather than whole-page scanning or memory.

---

### 3. Textbook Photo Pre-Ingestion Screening
**Primary format:** **Binary pass/fail checklist**

* **Bias:** Independent yes/no gates isolate each ingestion defect—severe motion blur, cut-off margins, and exposed student full names—preventing halo effects (passing a crisp, well-framed page that still contains a handwritten student name in the corner) and cutting leniency drift.
* **Agreement:** Explicit pass/fail criteria produce higher agreement than a multi-axis numeric rubric (where raters debate minor vs. moderate blur). Pairwise does not fit because there is no comparison photo, and field/span verification is the wrong tool because blur and framing are image-level defects and you should avoid having reviewers transcribe student PII.
* **Speed:** This is the fastest triage format—seconds per upload via hotkeyed toggles prior to ingestion—avoiding rubric overhead and span annotation where the downstream action is strictly *ingest* or *reject*.
* **Failure modes:** Biggest risks are **speed-induced misses on rare, high-severity PII** (small student names in headers/margins overshadowed by checking for obvious blur) and **threshold drift** on what counts as “severe” blur or “cut-off” margin. A multi-axis rubric wastes effort on gradations irrelevant to a hard gate; pairwise gives no go/no-go decision.
* **Essential UI safeguard:** **Un-defaulted, fail-closed checklist submission** where the *Pass / Ingest* button stays disabled until every item (blur, margins, exposed names) is explicitly cleared, and flagging any single defect automatically routes the photo to reject.

---

### 4. Chemistry Lab-Procedure Drafts
**Primary format:** **Multi-axis anchored rubric**

* **Bias:** Separate, behaviorally anchored dimensions (*factual precision*, *step completeness*, *chemical-safety warnings*) counter halo bias and stop fluent, well-organized prose from masking hazardous omissions. Concrete level anchors curb severity and central-tendency drift better than unanchored scales, while absolute scoring avoids pairwise’s trap of picking the “less dangerous” of two unsafe drafts.
* **Agreement:** Shared behavioral anchors align raters on what distinguishes a minor wording omission from a missing procedural step or absent PPE/ventilation warning. Binary checklists flatten severity unless split into brittle micro-items, and field/span verification breaks down because multi-paragraph generated procedures have no single canonical source string to match verbatim.
* **Speed:** Deliberately slower per draft than pairwise or a checklist, because technical safety review warrants deeper reading—but faster operationally than unstructured free-text grading or re-review cycles, since reviewers capture actionable, per-axis failure data in one pass.
* **Failure modes:** Key risks are **cross-axis score correlation** (letting precision pull up safety), **rubric fatigue / anchor drift** on long drafts, and **compensatory averaging** (high precision and completeness hiding an unacceptable safety score).
* **Essential UI safeguard:** **Always-visible inline behavioral anchors rendered beside each independent axis selector, with no composite/averaged score displayed**—keeping raters anchored without extra clicks and preventing strong precision or completeness scores from masking safety-warning failures.
