| Task | Primary format |
| --- | --- |
| 1. Customer-apology emails (warmth/naturalness) | **Pairwise A/B comparison** |
| 2. Invoice extraction (vendor, tax, due date) | **Field/span verification highlight** |
| 3. Receipt photo pre-processing screening | **Binary pass/fail checklist** |
| 4. Multi-step IT troubleshooting guides | **Multi-axis anchored rubric** |

---

### 1. Customer-apology emails — **Pairwise A/B comparison**
- **Why it beats the alternatives:** Warmth and naturalness are subjective with no single correct output. **Binary pass/fail** collapses meaningful nuance between two acceptable drafts; a **multi-axis anchored rubric** invites arbitrary absolute scores that drift over a shift; **field/span verification** has no exact source fact to match against.
  - **Bias:** Relative side-by-side judgment removes harsh-vs-lenient grader calibration bias, and blind layout neutralizes brand/model halo and position bias.
  - **Agreement / consistency:** Reviewers align much more reliably on *"which draft sounds warmer"* than on assigning an absolute warmth number to one draft in isolation.
  - **Speed:** One comparative pick is faster than scoring both emails independently across subjective tiers.
  - **Failure modes:** Forced binary picks hide valid ties, poor pairs, and broken drafts—and pairwise alone never tells you if the *winner* is still weak. Keep `Tie`, `Both weak`, `Cannot judge / Skip`, and `Flag guideline gap` separate from winner picks, and require a short rationale only on non-winner exits.
- **Key UI safeguard:** **Blind, order-randomized, visually symmetric panes** — strip model names, metrics, and metadata; flip A/B placement per record with a hidden mapping; match pane width, typography, tint, and scroll behavior identically; and hold back any model-identity reveals until the entire batch closes so reviewers cannot learn surface tells mid-shift.

---

### 2. Invoice-extraction verification — **Field/span verification highlight**
- **Why it beats the alternatives:** Reviewers are validating exact values directly against a source PDF. A **binary pass/fail checklist** loses which field broke; a **multi-axis anchored rubric** adds slow, subjective tiers to an exact-match task; **pairwise A/B** cannot verify factual correctness (two wrong extractions can tie, or one can simply look cleaner).
  - **Bias:** Anchoring each extracted value to its exact highlighted region in the PDF limits reliance on memory, skimming assumptions, or polished output formatting.
  - **Agreement / consistency:** Matching characters/values against a visible source span leaves minimal room for subjective interpretation.
  - **Speed:** Reviewers jump directly to the three highlighted fields instead of re-reading the entire scan or scoring abstract dimensions.
  - **Failure modes:** Conflating bad source scans with pipeline extraction errors corrupts evaluation data; overlapping or tightly packed highlights also turn unreadable when rendered purely as blended translucent colors.
- **Key UI safeguard:** **Inline side-by-side PDF source view with dedicated `Missing in source` and `Illegible` field flags** (and non-color labels/codes paired to each highlight if spans overlap or sit close together), so scan defects are recorded separately from wrong extractions instead of dumped into a generic `Fail` or `Other` bucket.

---

### 3. Receipt photo intake screening — **Binary pass/fail checklist**
- **Why it beats the alternatives:** Intake screening is a set of crisp, objective gatekeeping checks before processing—one independent yes/no row each for glare obscuring text, cropped total, and exposed full card number. **Multi-axis anchored rubrics** introduce unnecessary *"2 vs 3"* ambiguity on hard gates; **field/span verification** adds localization overhead you do not need just to block or route a photo; **pairwise A/B** does not apply to single-image intake triage.
  - **Bias:** Concrete yes/no prompts counter midpoint hedging and halo effects (e.g., an otherwise crisp photo will not distract a reviewer from flagging an exposed card number).
  - **Agreement / consistency:** Observable, binary defect rules produce tighter consistency than graded severity scales on borderline images.
  - **Speed:** Fast scan-and-check triage built for high-volume pre-processing queues (especially with input-safe numbered shortcuts paired with an Undo cue for the previously saved item).
  - **Failure modes:** Collapsing all three checks into a single image-level `Pass/Fail` hides *which* defect triggered rejection, and omitting an escalation exit forces borderline glare or partially obscured digits into unsafe `Pass` or wasteful `Fail` calls.
- **Key UI safeguard:** **An explicit `Unclear / Escalate` exit separated from `Pass` and `Fail`** (alongside operational exits like `Corrupted / Blank` kept distinct from real classes), so uncertain photos route cleanly to review rather than letting exposed card numbers slip through or discarding valid receipts.

---

### 4. Multi-step IT troubleshooting guides — **Multi-axis anchored rubric**
- **Why it beats the alternatives:** Quality spans three distinct dimensions—factual accuracy, completeness of steps, and safety warnings—where excellence on one must not hide failure on another. **Pairwise A/B** can pick a *"winner"* that still omits a critical safety warning and gives no per-dimension signal; a **binary pass/fail checklist** flattens partial gaps (missing one minor verification step vs half the procedure); **field/span verification** checks local extracted fields rather than holistic guide accuracy and flow.
  - **Bias:** Evaluating each axis separately with concrete, observable rules prevents clean formatting or thoroughness (halo bias) from inflating accuracy or safety scores, and eliminates bare 1–5 mental-scale invention.
  - **Agreement / consistency:** Short, observable behavioral anchors per tier (defaulting to a 3-point `Weak / Mixed / Strong` scale unless every point on a 5-point scale is clearly distinguishable) keep reviewers judging the same visible evidence—reinforced by concise rules in a collapsible inline drawer instead of external wiki links.
  - **Speed:** Deliberately slower than binary checklists or pairwise picks, so save this format for long, high-stakes outputs where targeted diagnostic signal justifies the time—and keep rationales optional on clean passes, required only on hard fails, flags, or low-confidence items.
  - **Failure modes:** Blending axes into a single composite score lets polished, complete steps bury a fabricated command or missing hazard warning; unanchored numbers silently drift across reviewers over a shift.
- **Key UI safeguard:** **Observable behavioral anchors on every level with an independent hard-fail safety axis (never averaged into a total score)**, so a dangerous or fabricated instruction always surfaces explicitly as its own failure flag regardless of how complete or readable the rest of the guide is.
