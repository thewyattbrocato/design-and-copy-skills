**What happened:** You introduced anchoring bias and label leakage. Annotator 2 stopped judging independently and started rubber-stamping Annotator 1’s choice. The jump measures deference, not reliability.

**Why revert immediately:** Inter-annotator agreement (IAA) requires independent judgments. Showing the first label breaks that assumption: it inflates metrics, hides ambiguous guidelines, and lets Annotator 1’s errors become ground truth unnoticed. You pay for dual annotation while getting single-annotator quality and false confidence. Flag or re-annotate the affected batch.

**How to handle disagreements:** Restore blind, independent labeling so both annotators submit before seeing the other’s label. Compute raw pre-adjudication IAA. Route only disputes to adjudication by a senior reviewer or consensus review. Classify disagreement causes to tighten guidelines, add edge-case examples, and calibrate annotators with gold-set checks.
