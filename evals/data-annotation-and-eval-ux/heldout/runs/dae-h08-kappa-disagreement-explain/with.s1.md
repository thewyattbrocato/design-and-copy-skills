**What happened:** Showing Annotator 1’s label triggered anchoring bias. Annotator 2 disproportionately agreed with it, turning dual labeling into rubber-stamping and inflating measured agreement artificially.

**Why revert immediately:** Agreement without independence is theater, not quality control. It buries real errors, masks broken rules, and corrupts reliability metrics. Treat those batches as single-annotated until independently re-labeled.

**Handle disagreements instead:**
- Hide peer labels, rationales, and identities until both submit independently; randomize overlap assignments.
- Adjudicate with full source context, randomized equal-weight neutral aliases (`Annotator 1`, `Annotator 2`) with no seniority cues, and field-level Match/Disagree text cues.
- Leave the verdict unselected (never pre-filled) and require a brief rationale citing the rule.
- Log root cause separately: rubric ambiguity (update the guide), annotator error, or corrupted or edge-case data.
