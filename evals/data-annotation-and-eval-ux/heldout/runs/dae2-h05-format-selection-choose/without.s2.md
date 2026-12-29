| Task | Primary Format | Essential UI Safeguard |
| :--- | :--- | :--- |
| **1. Rewritten 8th-grade science explanations** | **Pairwise A/B comparison** | Blind, randomized side-by-side placement with order logging |
| **2. Clinic-form OCR extraction** | **Field/span verification against source** | Per-field zoomed source-crop pairing with mandatory individual sign-off |
| **3. Pre-ingestion textbook photo screening** | **Binary pass/fail checklist** | Non-defaulted, independent pass/fail toggles with hard-fail routing |
| **4. Chemistry lab-procedure drafts** | **Multi-axis anchored rubric** | Inline behavioral anchors per axis with non-compensatory safety gating |

---

### 1. Rewritten 8th-grade science explanations → **Pairwise A/B comparison**
* **Bias:** Reduces cross-rater scale drift and central-tendency bias because reviewers make a direct relative judgment instead of mentally defining what "4/5 clarity" means.
* **Agreement:** On subjective prose with no canonical phrasing, humans agree far more reliably on *which reads better* than on absolute rubric points. Binary pass/fail drops ranking signal whenever both drafts are acceptable.
* **Speed:** Fastest way to extract high-signal preference data—one comparative read and click, without consulting multi-level anchors or verifying spans.
* **Failure modes:** Field/span verification does not apply without a ground-truth target. Multi-axis rubrics invite vague, low-agreement scoring; binary checks collapse quality differences into ties. Pairwise's own blind spot is that it only measures *relative* preference—both explanations could still be factually flawed or too advanced—so it should not be mistaken for a correctness gate.
* **Essential UI safeguard:** **Blind, randomized side-by-side A/B assignment** (with identical typography/styling, hidden source labels, and logged slot order) to prevent position bias and label anchoring while letting ops audit left/right selection skew.

---

### 2. Clinic-form OCR extraction → **Field/span verification against source**
* **Bias:** Ties every decision to the raw scanned characters, curbing automation/confirmation bias where a plausible-looking string ("looks like a real drug") gets rubber-stamped.
* **Agreement:** Comparing exact extracted tokens against visual source evidence yields near-deterministic agreement on discrete fields (medication name, dosage unit, refill date). Rubrics turn exact-match errors into fuzzy disagreements.
* **Speed:** Slower per record than a single holistic pass/fail click, but dramatically faster at finding and localizing errors than full-form manual re-reading—and it captures structured error data in the same pass.
* **Failure modes:** Binary pass/fail hides *which* field failed and loses the corrected ground truth needed to measure/fix OCR errors; it also lets reviewers skim past subtle swaps (`mg` vs. `mcg`, `0` vs. `O`, transposed date digits). Pairwise A/B has no role with a single extraction against a factual source. Multi-axis rubrics risk dangerously rewarding "partially right" dosage units or dates.
* **Essential UI safeguard:** **Per-field zoomed source-crop pairing with required field-level sign-off** (`Exact match`, `Mismatch` + literal correction entry, or `Illegible/Absent`) before submission—forcing direct visual inspection of each target region without letting reviewers bulk-pass the whole form or guess on smudged text.

---

### 3. Pre-ingestion textbook photo screening → **Binary pass/fail checklist**
* **Bias:** Concrete, discrete checks minimize the halo effect (e.g., excusing an exposed student full name because the page scan is crisp) and eliminate subjective severity-anchoring debates.
* **Agreement:** Well-scoped yes/no thresholds for severe motion blur, cut-off margins, and exposed full names produce high, auditable agreement across reviewers and shifts.
* **Speed:** Fastest triage format for high-volume ingestion queues—reviewers scan once and clear discrete gates without writing justifications, transcribing spans, or calibrating multi-point scores.
* **Failure modes:** Multi-axis rubrics blur pass/reject boundaries and allow compensating trade-offs (unacceptable for student PII). Pairwise A/B answers "which photo is better" when both—or neither—may be ingestible. Field/span verification adds unnecessary annotation overhead when ingestion only needs an accept/quarantine decision. The checklist's main failure mode is **fatigue-driven rubber-stamping** that misses rare, small defects like a handwritten name in a corner.
* **Essential UI safeguard:** **Non-defaulted, independent pass/fail toggles for every criterion (no pre-checked "Pass" and no single-click "Approve All") with hard-fail routing**—so reviewers must actively clear each defect, and failing any single item (especially exposed student names) immediately quarantines the upload.

---

### 4. Chemistry lab-procedure drafts → **Multi-axis anchored rubric**
* **Bias:** Explicit anchors per score level reduce leniency/severity drift and counter the halo effect—preventing fluent, well-structured drafts from pulling up scores on missing PPE or neutralization warnings.
* **Agreement:** Anchored descriptors (defining concrete differences between score levels on factual precision, step completeness, and chemical-safety warnings) stabilize inter-rater reliability on long, multi-paragraph prose where unanchored ratings diverge badly.
* **Speed:** Slower per draft than pairwise or binary formats, which is the right trade-off: reviewers evaluate all three risk dimensions in a single structured pass rather than running repeated pairwise tournaments per axis or doing exhaustive span annotation without a fixed-schema source.
* **Failure modes:** Pairwise A/B collapses orthogonal risks into one winner and can crown a draft that is still unsafe (e.g., both drafts omit fume-hood instructions). Binary pass/fail cannot distinguish minor omissions from critical gaps needed to guide prompt/model iteration. Field/span verification breaks down without a canonical source form to diff against.
* **Essential UI safeguard:** **Always-visible, inline behavioral anchors beside each axis with non-compensatory safety gating** (hiding any blended composite score during review and auto-flagging/failing drafts below the minimum chemical-safety anchor) so strong writing or completeness can never mask an unsafe procedure.
