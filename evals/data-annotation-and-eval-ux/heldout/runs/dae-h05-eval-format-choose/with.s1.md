| Task | Primary format | Core reason |
| --- | --- | --- |
| 1. Customer-apology emails (warmth, naturalness) | **Pairwise A/B comparison** | Captures subjective relative preference when there is no single right answer |
| 2. PDF invoice extraction (vendor, tax, due date) | **Field/span verification highlight** | Ties each exact-match field directly to its source region on the scan |
| 3. Receipt photo screening (glare, crop, full card #) | **Binary pass/fail checklist** | Enforces fast, crisp yes/no intake gates on objective defects |
| 4. Multi-step IT guides (accuracy, completeness, safety) | **Multi-axis anchored rubric** | Separates independent quality dimensions so polish cannot mask safety failures |

---

### 1. Customer-apology emails — **Pairwise A/B comparison**
* **Why it beats the alternatives:**
  * **Bias:** Side-by-side relative judgment resists cross-reviewer leniency and scale drift better than absolute ratings, and removes any anchor toward a "reference" wording.
  * **Agreement / consistency:** Reviewers align more reliably on *which draft reads warmer* than on absolute 1–5 warmth scores, where each reviewer invents a private threshold.
  * **Speed:** One comparative decision per pair is faster and less fatiguing than scoring both drafts separately across multiple rubric dimensions.
  * **Failure modes:** A binary checklist has no objective pass bar for tone; field/span verification does not apply without a source artifact; a multi-axis rubric invites central-tendency clustering and false precision on subjective prose. (Pairwise alone cannot tell you when *both* drafts sound robotic, so non-winner exits are essential.)
* **Key UI safeguard:** **Blind, order-randomized, visually symmetric panes with `Tie`, `Both weak`, and `Cannot judge` exits** — neutral `Response A` / `Response B` labels, identical width/typography/padding/scroll behavior, no model/cost/latency metadata, and no item-by-item identity reveal mid-batch (so reviewers do not learn surface tells). Keep the original prompt context pinned above and require a short rationale only on `Tie`, `Both weak`, `Cannot judge`, or `Flag guideline gap`.

---

### 2. Invoice-extraction pipeline — **Field/span verification highlight**
* **Why it beats the alternatives:**
  * **Bias:** Grounding each extracted value against its exact region on the PDF scan counters automation bias (accepting plausible-looking text without checking) and prevents halo effects where a correct vendor name masks a wrong tax amount.
  * **Agreement / consistency:** Per-field exact matching (`vendor name`, `tax amount`, `due date`) produces localized, unambiguous verdicts instead of coarse document-level impressions.
  * **Speed:** Linked highlights let reviewers verify all three fields in a single visual pass rather than hunting through the scan for each value or reviewing a duplicate candidate pipeline.
  * **Failure modes:** A document-level binary checklist hides *which* field failed and *why* (OCR digit error vs. wrong line item vs. blank scan); pairwise A/B cannot confirm either candidate matches the PDF; a multi-axis rubric adds unnecessary gray-area shading to facts that are either right or wrong.
* **Key UI safeguard:** **Inline source PDF linked directly to each extracted field, with explicit `Missing in source` and `Illegible` flags separated from `Match` / `Mismatch`** — so unreadable or incomplete scans are routed separately instead of logged as extraction errors. If highlights overlap or sit tightly together on dense invoices, use non-color cues (numbered badges, text labels, or offset rails) rather than blended semi-transparent fills.

---

### 3. Receipt photo screening — **Binary pass/fail checklist**
* **Why it beats the alternatives:**
  * **Bias:** Discrete yes/no questions prevent trade-off bias — crisp lighting cannot "make up for" a cropped total or an exposed full card number.
  * **Agreement / consistency:** Naming each objective defect as its own yes/no check eliminates subjective middle-tier debates over how severe a glare or crop feels.
  * **Speed:** Built for high-volume pre-processing triage; reviewers clear obvious items in seconds without reading multi-tier rubric prose or drawing bounding boxes before extraction even runs.
  * **Failure modes:** Pairwise A/B lacks a comparison pair and cannot decide whether a single receipt is safe to ingest; a multi-axis rubric invents misleading partial scores (there is no useful "mixed" grade on an exposed full card number); field/span verification adds unnecessary annotation overhead at a gate meant only to accept, reject, or route uploads.
* **Key UI safeguard:** **Separate `Unclear / Escalate` (and `Corrupted / Blank` / `Skip`) from `Pass` and `Fail` on each individual defect check** — keep each defect as its own line item rather than one rolled-up pass/fail, so borderline glare or partially masked card numbers escalate cleanly instead of being forced into `Pass` or dumped into `Other`.

---

### 4. Multi-step IT troubleshooting guides — **Multi-axis anchored rubric**
* **Why it beats the alternatives:**
  * **Bias:** Observable criteria cut leniency and fluency bias, preventing clean formatting or confident wording from obscuring a factual mistake or missing safety warning.
  * **Agreement / consistency:** Evaluating `factual accuracy`, `completeness of steps`, and `safety warnings` independently stops reviewers from silently weighting those dimensions differently from one guide to the next.
  * **Speed:** Slower than a single pairwise click or receipt check, which fits long-form high-stakes review; keeping 3 concise, observable tiers (`Weak`, `Mixed`, `Strong`) directly under each axis keeps scanning manageable without forcing boilerplate rationales on clear passes.
  * **Failure modes:** Pairwise A/B gives no absolute ship/no-ship bar and can crown the "less bad" guide even when both omit critical warnings; a binary checklist either flattens partial step omissions into total fails or sprawls into brittle micro-checks; field/span verification breaks down when guides synthesize knowledge without one fixed source document.
* **Key UI safeguard:** **Observable behavioral anchors at every level (no bare numeric scales), with `Safety warnings` surfaced as a standalone hard-fail gate** — never averaged into a single composite score with accuracy or completeness. Put worked boundary examples in a collapsible inline drawer (not an external wiki link), and require a brief rationale on hard fails and `Flag guideline gap`.

---

**Shared queue hygiene across all four screens:** keep concise rules in a collapsible inline drawer, separate operational exits (`Skip`, `Cannot judge`, `Corrupted / Blank`, `Flag guideline gap`) from real labels/classes in exports, and guard single-key shortcuts so they pause inside text inputs, dialogs, and IME composition — paired with an immediate Undo affordance on the previously saved item.
