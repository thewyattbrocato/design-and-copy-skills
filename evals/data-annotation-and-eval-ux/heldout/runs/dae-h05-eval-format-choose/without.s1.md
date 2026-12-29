Here is the 1-to-1 assignment of judging formats to tasks:

| Task | Primary format | Core reason |
| :--- | :--- | :--- |
| 1. Customer-apology email tone | **Pairwise A/B comparison** | Subjective style preference with no single right answer |
| 2. Invoice extraction vs. PDF scan | **Field/span verification highlight** | Deterministic exact-match audit tied to source coordinates |
| 3. Receipt photo intake screening | **Binary pass/fail checklist** | Fast, non-negotiable pre-processing gatekeeping |
| 4. Multi-step IT troubleshooting guides | **Multi-axis anchored rubric** | Long, partially correct artifacts across distinct risk axes |

---

### 1. Customer-apology email tone → **Pairwise A/B comparison**
- **Bias:** Cuts central-tendency bias and scale drift across raters (no debating whether "pretty warm" is a 3 or 4).
- **Agreement / consistency:** Relative judgments ("which sounds warmer and more natural?") achieve far higher inter-annotator agreement than absolute numeric scores when there is no ground truth.
- **Speed:** Fast—one comparative read replaces pausing over adjacent scale points.
- **Failure modes vs. alternatives:**
  - *Binary pass/fail checklist* produces uninformative double-pass ties when both drafts are polite enough to pass.
  - *Multi-axis anchored rubric* splinters a holistic feel into noisy, drifting sub-scores for "warmth."
  - *Field/span verification highlight* does not fit pragmatic, whole-document tone.
  - *Residual risk to watch:* Forced choice hides cases where **both** drafts are stiff or violate policy.
- **Key UI safeguard:** **Blind, randomized left/right slot order** with neutral labels (`Draft A` / `Draft B`) and zero model/prompt provenance, neutralizing position and source bias.

---

### 2. Invoice extraction vs. PDF scan → **Field/span verification highlight**
- **Bias:** Anchoring each check to exact PDF pixels curbs confirmation bias—raters cannot wave through a plausible-looking JSON value without locating it on the scan.
- **Agreement / consistency:** Highest precision and auditability. Tying vendor name, tax amount, and due date to source spans separates error types cleanly (OCR typo vs. wrong line item vs. date-format normalization vs. missed field).
- **Speed:** Slightly slower per field than eyeballing clean scans, but faster end-to-end because verification and ground-truth labeling happen in one pass instead of requiring a second debugging queue.
- **Failure modes vs. alternatives:**
  - *Binary pass/fail checklist* reveals *that* an extraction failed but not *why* or what the true value was, and invites rubber-stamping on dense scans (e.g., mistaking subtotal for tax).
  - *Pairwise A/B comparison* is the wrong frame when checking one extraction against a single ground-truth document.
  - *Multi-axis anchored rubric* adds subjective grading overhead to deterministic exact-match facts.
  - *Residual risk to watch:* Omitted fields can go unnoticed if there is no predicted box to draw the eye.
- **Key UI safeguard:** **Bidirectional PDF-to-field span linking with zoomed preview and no pre-checked defaults**—selecting a field jumps to its highlighted box on the scan, and any wrong or unmapped field requires either drawing the true span or explicitly marking `Not found in document`.

---

### 3. Receipt photo intake screening → **Binary pass/fail checklist**
- **Bias:** Independent defect gates curb halo and leniency bias—crisp lighting on the merchant line cannot mask a cropped total or an exposed card number.
- **Agreement / consistency:** Concrete, observable triggers per criterion (`Unreadable glare?`, `Total cropped?`, `Full card number exposed?`) yield high agreement and clean per-defect telemetry.
- **Speed:** Fastest format for high-volume triage (seconds per photo) where most uploads pass.
- **Failure modes vs. alternatives:**
  - *Multi-axis anchored rubric* implies unacceptable partial credit on hard gates (there is no "3/5" on PCI exposure).
  - *Pairwise A/B comparison* cannot make a standalone accept/reject decision on a single upload.
  - *Field/span verification highlight* wastes reviewer time boxing glare or missing totals that have no span to highlight (reserve span boxing as a *downstream* redaction step only after a PAN flag fires).
  - *Residual risk to watch:* High-volume pass reflex can let rare, high-severity failures slip through.
- **Key UI safeguard:** **Zero pre-selected "Pass" defaults—require an explicit Yes/No per item, with an instant hard-fail quarantine override on `Exposed full card number`** so fatigue cannot auto-approve a receipt and critical PCI items exit the queue immediately.

---

### 4. Multi-step IT troubleshooting guides → **Multi-axis anchored rubric**
- **Bias:** Concrete, behavioral level anchors shrink leniency/severity drift, while separate axes blunt halo effects so well-formatted, thorough steps cannot cover up a hallucinated command or missing warning.
- **Agreement / consistency:** Long, partially correct docs rarely split cleanly into pass/fail. Anchored levels (e.g., 1–4 with exemplar definitions per axis) stabilize rater judgments and retain diagnostic signal across accuracy, completeness, and safety.
- **Speed:** Slower per doc than binary or pairwise—appropriate for high-stakes long text—while avoiding the prohibitive cost of span-annotating every clause across a 20-step guide.
- **Failure modes vs. alternatives:**
  - *Binary pass/fail checklist* lumps a minor omitted flag and a dangerous command into the same "Fail," blinding iteration when most long guides have at least one small gap.
  - *Pairwise A/B comparison* overloads working memory on two long docs, amplifies length/formatting bias, and hides *shared* omissions (e.g., neither guide warns before wiping a disk).
  - *Field/span verification highlight* breaks down without a single source scan and struggles with **absent** content (missing steps and missing warnings have no span to highlight).
  - *Residual risk to watch:* Averaging axis scores hides catastrophic defects.
- **Key UI safeguard:** **Separate per-axis scores with no composite average—plus a non-compensatory hard-fail gate on `Safety warnings`** so strong factual accuracy and completeness cannot mathematically mask or pass a missing destructive-action warning.
