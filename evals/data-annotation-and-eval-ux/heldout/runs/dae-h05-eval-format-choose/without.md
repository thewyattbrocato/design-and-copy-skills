| Task | Primary Format | Core Job | Key UI Safeguard |
| :--- | :--- | :--- | :--- |
| 1. Customer-apology emails (warmth/naturalness) | **Pairwise A/B comparison** | Rank relative quality with no single right answer | Blind, randomized left/right slot assignment |
| 2. Invoice PDF extraction (vendor, tax, due date) | **Field/span verification highlight** | Verify exact values against source locations | Full-page PDF context linked to raw verbatim values |
| 3. Receipt photo pre-screen (glare, crop, card #) | **Binary pass/fail checklist** | Gate hard, independent defects before processing | No pre-selected defaults with explicit click per item |
| 4. Long IT troubleshooting guides (3 dimensions) | **Multi-axis anchored rubric** | Diagnose independent quality axes on complex artifacts | Sticky, inline behavioral anchors requiring step citations on low scores |

---

### 1. Customer-apology emails — **Pairwise A/B comparison**
* **Bias:** Avoids the leniency, anchoring, and scale-drift biases of standalone scoring. It introduces position bias (favoring A/left) and length bias (equating longer apologies with warmer ones), both of which are easier to control structurally than absolute taste.
* **Agreement / consistency:** Highest of the four options for subjective prose. Raters don't have to invent what "4/5 warm" means globally; they only decide which draft feels warmer and more natural relative to the other.
* **Speed:** Very fast—one holistic read and a single choice on short text.
* **Failure modes (vs. alternatives):** A rubric forces fake precision and pulls raters toward the middle score. A binary checklist can't separate two "acceptable" drafts when you need a preference signal. Span highlights fragment holistic tone into noisy, hard-to-aggregate markups. *(Pairwise's own blind spot: it forces a "winner" even when both drafts are unacceptable, so ops typically tracks a tie/"neither" rate separately.)*
* **Key UI safeguard:** **Blind, randomized left/right slot assignment**—shuffle which variant sits on the left vs. right on every judgment, strip source/model labels, and render both drafts in identical chrome.

### 2. Invoice-extraction pipeline — **Field/span verification highlight**
* **Bias:** Directly counters confirmation bias (rubber-stamping a plausible-looking string without checking the PDF) and halo bias (missing a bad tax decimal because vendor name looked right).
* **Agreement / consistency:** Near-deterministic because every verdict is anchored to exact characters and coordinates on the source scan. Disagreements surface immediately as OCR vs. wrong-field vs. formatting discrepancies.
* **Speed:** Faster than hunting through a dense PDF manually to answer a checklist or fill a rubric. Highlighted candidates pull the eye straight to the claim and capture corrected ground truth in the same pass.
* **Failure modes (vs. alternatives):** A binary checklist tells you *that* the invoice failed, not *which* field broke or why. A rubric wastes effort putting ordinal scores on an exact-match problem. Pairwise A/B only compares two extractors against each other rather than verifying fidelity against the PDF. *(Span verification's own blind spot: tunnel vision—missing the real value elsewhere when the model highlights the wrong box or omits a field.)*
* **Key UI safeguard:** **Full-page zoomable PDF context linked to the raw extracted string**—never show only a cropped snippet around the model's predicted box, or raters won't catch a subtotal mistaken for tax, a PO date mistaken for a due date, or a missed field.

### 3. Receipt photo pre-screening — **Binary pass/fail checklist**
* **Bias:** Eliminates halo/averaging bias and central-tendency drift. A crystal-clear photo showing an exposed full card number cannot soften into a "3/5" or "mostly fine."
* **Agreement / consistency:** Strong inter-rater reliability because each item maps to a crisp, independent, observable threshold (glare, crop, full card number) and yields auditable reason codes.
* **Speed:** Fastest format for high-volume intake triage—three yes/no decisions with zero free-text notes or bounding-box drawing.
* **Failure modes (vs. alternatives):** A rubric dilutes hard compliance/PII blockers into graded scores and burns time debating "how much glare is a 2 vs. a 3?" Pairwise A/B doesn't apply to single-item admission screening. Span highlighting slows throughput for pre-OCR checks—and can't highlight a cropped-off total. *(Checklist's own blind spot: speed-induced rubber-stamping and fuzzy edge cases like masked vs. unmasked card digits.)*
* **Key UI safeguard:** **No pre-selected defaults (forcing an explicit click on all three checks before submit)**—prevents raters from blindly advancing past an exposed card number or unreadable receipt under queue pressure. (On the backend, wire any single fail to hard-block processing.)

### 4. Long IT troubleshooting guides — **Multi-axis anchored rubric**
* **Bias:** Counters halo/horns bias (a polished structure inflating factual accuracy, or one missing detail sinking every score) and severity drift by tying each score level to concrete, observable criteria.
* **Agreement / consistency:** Calibrates subject-matter experts across non-substitutable dimensions—accuracy, step completeness, and safety warnings can move independently, and behavioral anchors tell raters what separates a 1, 3, and 5.
* **Speed:** Intentionally slowest per item, which fits because long technical reviews are reading-bound anyway. Still faster and more structured than open-ended comments or manually span-verifying every claim in a long guide.
* **Failure modes (vs. alternatives):** A binary checklist collapses distinct root causes (hallucinated command vs. skipped step vs. dangerous omission) into one unhelpful "fail." Pairwise A/B overloads working memory across two long guides and hides shared defects—Guide A can beat Guide B even if both omit a critical safety warning. Span highlighting works only for isolated factual bugs and can't judge overall completeness or step sequence. *(Rubric's own blind spot: straight-lining scores and letting high accuracy/completeness mask a failing safety warning in a blended average.)*
* **Key UI safeguard:** **Sticky, always-visible behavioral anchors beside the scrolling guide with a required step citation for any non-passing factual accuracy or safety score**—keeps raters calibrated deep into long docs, breaks straight-lining, and forces evidence where misses are costliest (never display a blended composite average).

---

**Ops note on keeping these clean:** Keep each screen anchored to its single primary format so queue metrics stay interpretable. If you later need extra diagnostic signal, add lightweight secondary mechanics offline rather than overloading the primary screen (for example, reporting Task 4's safety axis as a standalone floor alongside the rubric, or allowing a "neither draft is shippable" escape hatch in Task 1).
