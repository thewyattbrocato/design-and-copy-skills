| Task | Primary Judging Format | Essential UI Safeguard |
| :--- | :--- | :--- |
| **1. Eighth-grade science rewrites** | Pairwise A/B comparison | Blinded, side-randomized, visually symmetric panes with no mid-batch reveals |
| **2. Clinic-form OCR extraction** | Field/span verification against source | Inline source scan beside each field with distinct `Missing in source` and `Illegible` states |
| **3. Textbook-photo pre-ingestion screen** | Binary pass/fail checklist | Separate `Unclear / Escalate` exit distinct from `Pass` and `Fail` |
| **4. Chemistry lab-procedure drafts** | Multi-axis anchored rubric | Observable behavioral anchors per tier with `Chemical-safety warnings` as a non-averaged hard-fail axis |

---

### 1. Eighth-grade science rewrites — **Pairwise A/B comparison**
* **Why it beats the alternatives:**
  * **Bias:** Relative side-by-side judgment resists personal harshness/leniency and scale drift better than absolute scoring in a multi-axis rubric.
  * **Agreement:** Reviewers agree more consistently on which of two concrete explanations reads more naturally than on what an abstract clarity score means.
  * **Speed:** One head-to-head read and single choice is quicker than scoring two drafts separately on a rubric or annotating spans.
  * **Failure modes:** Field/span verification assumes a single canonical wording that does not exist here, and a binary pass/fail checklist collapses nuanced readability differences whenever both drafts are acceptable, discarding ranking signal. Pair the winner buttons (`A is better`, `B is better`) with distinct non-forced exits (`Tie`, `Both weak`, `Cannot judge / Skip`, `Flag guideline gap`) so weak pairs or broken prompts do not get disguised as wins or strong ties.
* **Essential UI safeguard:** **Blinded, side-randomized, visually symmetric panes (with no mid-batch reveals).** Strip model names, version tags, token counts, costs, and latencies; label panes neutrally (`Response A`, `Response B`); randomize left/right assignment per record with the mapping kept hidden server-side; and match width, font, padding, card tint, and scroll behavior identically. Withhold individual item-level identity reveals until the batch closes so reviewers do not memorize surface tells during live labeling.

### 2. Clinic-form OCR extraction — **Field/span verification against source**
* **Why it beats the alternatives:**
  * **Bias:** Anchoring each extracted string directly to the scanned pixels prevents plausibility bias (approving a realistic-sounding drug name or date without confirming what is actually printed or written).
  * **Agreement:** Restricting each check to one named field (`medication name`, `dosage unit`, `refill date`) eliminates ambiguity about what counts as a pass.
  * **Speed:** Reviewers jump straight to three targeted values rather than grading prose tiers on a rubric; pairwise A/B does not apply because there is only one extraction to verify against a ground-truth document.
  * **Failure modes:** A form-level binary pass/fail hides *which* field broke (e.g., dropped dosage unit vs. transposed refill date), blocking targeted pipeline fixes and error tracking. Field-level verification isolates each defect to its exact entity and error type.
* **Essential UI safeguard:** **Inline source display beside each field paired with explicit `Missing in source` and `Illegible` states.** Show the scanned clinic form right next to the extracted values (never hidden behind a separate tab or download), and separate `Missing in source` and `Illegible` from `Match` and `Mismatch` (using text labels alongside color) so blank fields or unreadable handwriting are never guessed into false passes or miscoded as OCR errors.

### 3. Textbook-photo pre-ingestion screen — **Binary pass/fail checklist**
* **Why it beats the alternatives:**
  * **Bias:** Discrete yes/no defect questions minimize halo and leniency bias (for example, letting a sharp photo distract a reviewer from an exposed student full name).
  * **Agreement:** Checking each concrete criterion separately (`Severe motion blur`, `Cut-off margins`, `Exposed student full name`) keeps reviewers on one objective rule at a time rather than combining unlike defects mentally.
  * **Speed:** Fast per-criterion yes/no triage suits high-volume pre-ingestion queues far better than scoring multi-axis prose tiers or tagging character/text spans when ingestion only needs a gate decision. Pairwise A/B does not fit single-item policy screening.
  * **Failure modes:** Unlike a single overall pass/fail button, a per-criterion checklist records the exact reason a photo was blocked (blur vs. crop vs. PII) for downstream remediation, and unlike a multi-axis average, it prevents a crisp image from offsetting a privacy failure.
* **Essential UI safeguard:** **A distinct `Unclear / Escalate` exit separated from `Pass` and `Fail`.** Place it visibly beside the checklist (along with an operational `Corrupted / Blank` exit stored under its own export code, never inside `Other` or `Fail`) so borderline blur, partial student names, or unreadable images are routed for escalation rather than guessed into `Pass` or polluting defect counts. Pair each check with brief inline boundary examples (accessible right in the console rather than an external wiki link).

### 4. Chemistry lab-procedure drafts — **Multi-axis anchored rubric**
* **Why it beats the alternatives:**
  * **Bias:** Explicit behavioral descriptions curb scale drift and reduce halo bias, preventing clean writing from pulling up factual precision or safety ratings.
  * **Agreement:** Observable tier criteria tie each score to concrete evidence present in the draft (missing hazard warning, incorrect quantity, skipped step) rather than subjective adjectives or bare numeric scales.
  * **Speed:** Focused 3-tier anchored scales (`Weak`, `Mixed`, `Strong`) keep multi-paragraph review manageable — faster than exhaustive token-by-token field verification across long free-form drafts, while producing richer diagnostics than pairwise comparisons that still cannot show whether *either* draft is safe to release.
  * **Failure modes:** Pairwise A/B and single composite scores silently trade off critical dimensions, letting a fluent draft mask an omitted safety warning or wrong reagent step. Binary pass/fail alone is too coarse to distinguish minor step-ordering omissions from fabricated procedures.
* **Essential UI safeguard:** **Observable behavioral anchors on every tier of each axis, with `Chemical-safety warnings` surfaced as a separate non-averaged hard-fail axis.** Never display bare numbers (such as unanchored 1–5 sliders); write 1–2 lines describing what reviewers visibly see at each level (e.g., for completeness: omitted procedural step vs. minor ordering gap vs. every required step and precondition stated). Gate release on `Chemical-safety warnings` independently so high factual or completeness scores can never average away a missing hazard warning, and require a brief rationale on hard-fail marks or `Flag guideline gap` exits rather than on every clean pass.

---

Across all four screens, keep operational exits (`Cannot judge`, `Corrupted`, `Flag guideline gap`) exported separately from real verdict classes, keep rules reachable in a collapsible inline drawer, and pair submission with a quick Undo control plus input-safe keyboard shortcuts (paused inside text fields and active IME composition).
