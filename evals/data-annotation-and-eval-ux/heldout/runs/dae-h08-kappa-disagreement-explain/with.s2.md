**What happened:** Showing Annotator 1’s label triggered **anchoring bias**. Annotator 2 disproportionately agrees with the first pick instead of judging independently, turning review into rubber-stamping.

**Why revert immediately:** Agreement without independence is theater, not quality control. It artificially inflates the metric while hiding real errors and unclear guidelines, pays twice for correlated mistakes, and invalidates QA. Restore dual-blind labeling: hide peer labels, rationales, and identities until both submit, with randomized overlaps.

**How to handle disagreements:** Use neutral adjudication showing the full source, both rationales, Match/Disagree cues (not color alone), and randomized neutral aliases (`Annotator 1`, `Annotator 2`) with no seniority badges. Leave the verdict unselected, never pre-filled. Require a short rationale citing the rule, and tag root cause separately: rubric ambiguity (update guide), annotator error, or corrupted data.
