**What happened:** You triggered **anchoring and confirmation bias**. Showing Annotator 1’s label breaks independence, turning double labeling into rubber-stamping under time pressure.

**Why revert immediately:** Inter-annotator agreement (IAA) only measures reliability when labels are independent. Leakage turns IAA into a vanity metric, hides Annotator 1’s errors and ambiguous items, and wastes double-labeling spend. Worse, correlated mistakes silently corrupt training sets and evals—so quarantine or relabel affected batches.

**Handle disagreements instead:**
1. **Label blind:** Hide prior labels until submission.
2. **Adjudicate after:** Route disagreements to a third annotator or SME, discussing tricky edge cases.
3. **Fix rubrics:** Inspect recurring disagreement clusters to tighten guidelines and run calibration checks.
4. **Seed gold items:** Embed blind known-answer examples to measure true accuracy, not mere agreement.
