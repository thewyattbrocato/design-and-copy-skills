**What actually happened:** You broke independence. Showing Annotator 1's label triggers anchoring and confirmation bias, turning dual annotation into rubber-stamping. The jump measures deference, not reliability.

**Why revert immediately:** Your agreement metric is invalid. Inflated scores hide ambiguous items and weak guidelines, copy Annotator 1's systematic errors into the dataset, and create false confidence in model quality. You pay for a second pass without independent error detection.

**How to handle disagreements instead:**
1. Keep labeling blind and independent.
2. Compute agreement (Cohen's kappa, Krippendorff's alpha) on unanchored labels only.
3. Route disagreements to separate adjudication (senior reviewer or consensus), preserving raw labels.
4. Mine disagreement patterns to tighten guidelines and recalibrate annotators.
5. To save time, dual-label a representative audit sample instead of leaking labels.
