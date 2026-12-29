**What happened:** Showing Annotator 1’s label triggered anchoring bias. Annotator 2 echoes the first pick, creating agreement theater instead of quality control.

**Why revert immediately:** Inflated agreement hides real errors, buries unclear guidelines, and wastes the second pass. Dual labeling works only when judgments stay independent, so treat non-blind batches as unvalidated.

**How to handle disagreements instead:**
- **Restore dual-blind labeling:** Hide peer labels, rationales, and identities until both submit independently; randomize duplicate assignments.
- **Adjudicate neutrally:** Show the source item, randomized equal-weight aliases (`Annotator 1`, `Annotator 2`) without seniority badges, `Match` or `Disagree` text/icon cues (not color alone), and both rationales.
- **Start blank:** Leave the verdict unselected and require a brief rule-citing rationale.
- **Separate root causes:** Tag `Rubric ambiguity / Update guide`, `Annotator error`, or `Corrupted / Edge-case data`.
