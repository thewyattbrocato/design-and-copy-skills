| Task | Primary format |
| --- | --- |
| 1. Customer-apology emails (warmth & naturalness) | **Pairwise A/B comparison** |
| 2. Invoice extraction (vendor, tax, due date vs. PDF) | **Field/span verification highlight** |
| 3. Receipt photo pre-screen (glare, crop, card numbers) | **Binary pass/fail checklist** |
| 4. IT troubleshooting guides (accuracy, completeness, safety) | **Multi-axis anchored rubric** |

---

### 1. Customer-apology emails → **Pairwise A/B comparison**

* **Why it beats the alternatives**
  * **Bias:** Comparing two rewrites side by side controls for scenario difficulty and resists the leniency and scale-drift bias that creep into standalone ratings.
  * **Agreement/consistency:** Reviewers align more consistently on relative preference (*which sounds warmer and more natural?*) than on absolute warmth scores, where each person invents a private cutoff.
  * **Speed:** One comparative judgment per pair is faster than rating both emails across separate rubric dimensions or walking a checklist that cannot capture tonal nuance.
  * **Failure modes:** A **binary checklist** flattens subjective voice into brittle yes/no rules; a **multi-axis rubric** pushes reviewers toward middle scores and masks subtle polish differences; **field/span verification** has no source truth to verify against. *Watch-out:* forced binary picks on equivalent or terrible pairs manufacture noisy wins—include explicit `Tie`, `Both weak`, and `Cannot judge` / `Skip` exits, and require a short rationale only on non-winner exits (not on clear wins).
* **Key UI safeguard:** **Blind, order-randomized, visually symmetric panes** — strip model names, version tags, cost, and latency; randomize left/right assignment per record; match pane width, typography, tint, and scroll behavior exactly; and hold back item-level identity reveals until the blind batch closes so reviewers do not learn surface tells.

---

### 2. Invoice-extraction pipeline → **Field/span verification highlight**

* **Why it beats the alternatives**
  * **Bias:** Linking each extracted value directly to its PDF span keeps judgment anchored in the scan instead of relying on overall document legibility or confirmation bias from switching tabs.
  * **Agreement/consistency:** Checking exact strings against highlighted source regions turns review into factual lookup, removing partial-credit disputes across reviewers.
  * **Speed:** Reviewers jump straight to vendor name, tax amount, and due date rather than re-reading or scoring the whole invoice.
  * **Failure modes:** A **binary pass/fail checklist** collapses *which* field failed and blurs OCR misreads with missing data; a **multi-axis rubric** over-abstracts exact values into fuzzy tiers; **pairwise A/B** is the wrong shape when there is one source document rather than two candidate styles. *Watch-out:* overlapping or faint highlights on dense scans become unreadable if semi-transparent fills blend together—pair color with numbered tags or offset rails.
* **Key UI safeguard:** **Inline source-linked highlights with explicit `Missing in source` and `Illegible` field flags** — render the PDF scan right beside the three target fields (keeping operational scan failures separate from extraction errors in exported statuses) and mark overlapping spans structurally with non-color cues.

---

### 3. Receipt photo pre-screen → **Binary pass/fail checklist**

* **Why it beats the alternatives**
  * **Bias:** Three narrow, observable defect checks (unreadable glare, cropped total, exposed full card number) stop a sharp-looking photo from masking a compliance violation via halo effect.
  * **Agreement/consistency:** Concrete yes/no compliance rules give reviewers the tightest boundary, keeping screening decisions tighter than graded judgments.
  * **Speed:** Fast triage before extraction runs—scan the photo, toggle three binary checks, and move on without prose or tie-breaking.
  * **Failure modes:** A **multi-axis rubric** invites dangerous borderline passes (*"mostly unreadable glare"* or *"almost hidden card digits"*) on a hard pre-processing/PCI gate; **pairwise A/B** ranks photos instead of screening each one against policy; **field/span verification** adds unnecessary extraction-matching overhead before processing even begins. *Watch-out:* dumping ambiguous or corrupted images into `Pass`, `Fail`, or a catch-all `Other` label corrupts downstream metrics.
* **Key UI safeguard:** **Explicit `Unclear / Escalate` and corrupted-file `Cannot judge` exits separated from `Pass` and `Fail`** — pair them with short inline boundary rules right beside each check (e.g., full card number vs. last four digits) so reviewers never have to leave the queue or guess on borderline photos.

---

### 4. Multi-step IT troubleshooting guides → **Multi-axis anchored rubric**

* **Why it beats the alternatives**
  * **Bias:** Observable behavioral anchors replace bare 1–5 numbers (which invite reviewers to drift toward personal standards) and prevent fluent phrasing from disguising wrong commands or missing warnings.
  * **Agreement/consistency:** Distinct anchored tiers—default to **3 observable levels (`Weak`, `Mixed`, `Strong`)** unless reviewers can reliably tell 5 concrete behaviors apart—keep scoring aligned across long guides with differing complexity.
  * **Speed:** One structured pass lets reviewers evaluate all three axes cleanly without reading two long guides head-to-head; keeping rationales optional on clear passes and required only on hard fails or ambiguity avoids burnout.
  * **Failure modes:** **Pairwise A/B** can pick a clearer-sounding guide that still gives an unsafe or inaccurate step; a **binary checklist** flattens useful differences between a minor omitted sub-step and a broken procedure; **field/span verification** does not fit open-ended prose with no single fixed source table. *Watch-out:* averaging axis scores into one total silently hides dangerous guides—never let strong formatting or completeness offset a factual error or missing safety warning.
* **Key UI safeguard:** **Separate, un-averaged axes with observable behavioral anchors — surfacing safety warnings as an explicit hard-fail gate/axis** — place the short anchor right under each axis label and keep worked boundary examples in a collapsible inline guideline drawer.

---

*Note: If a single task ever blends two distinct jobs—for example, screening apology emails for banned promises before judging warmth—layer a lightweight binary gate ahead of the primary format rather than overloading one screen.*
