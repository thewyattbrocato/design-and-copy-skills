The brief is **85% ready to send**—the visual guardrails (object-led, no people/text, flat orthographic, max 2 objects) and illustrator-friendly rights are unusually clear.

There are **two real technical bugs** that will cause rework if you send as-is, plus **two quick one-line clarifications**:

### Must-fix before sending

1. **Forest green on dark slate (`#1E2421`) won’t read—and riso overprint breaks on transparent dark backgrounds.**
   - A dark forest green ink with transparent edges will disappear against `#1E2421`. On top of that, risograph’s tactile look relies on semi-transparent inks multiplying over light paper; a single transparent PNG won't look right on both `#FAF7F2` and `#1E2421`.
   - **Fix:** Either commission **two colorways per spot** (e.g., forest green + ochre for cream; sage/cream + ochre for dark slate—note this adds 6 exports and color-testing time) or keep the spots on cream only / inside a consistent cream badge. Give exact hex values for both inks.

2. **"300 DPI" and "2px ink outline" have no shared scale.**
   - 300 DPI without physical or pixel dimensions doesn't tell the illustrator what canvas size to draw on (especially since you’re licensing for print).
   - Worse, "2px outline" is ambiguous: 2px on a 1200px print canvas will vanish when scaled down to 96×96px.
   - **Fix:** Specify the master canvas size for print (e.g., `1200×1200px` / `4"×4"` at 300 DPI) and anchor the stroke to display size (e.g., *"reads as ~2px at 96×96px display"*).

### Quick one-line additions (worth including)

- **Name the 6 habits:** If the full 1-pager doesn't already list the 6 specific trail-etiquette topics, include them—otherwise the illustrator is committing to an unknown conceptual difficulty.
- **3-year print license edge case:** Add one clause clarifying that the 3-year term covers web display and *new* printings, not pulping/recalling guides already printed in year 3.
- **Timeline + payment buffer:** 4 sequential approval gates in 3 weeks (15 business days) is tight. Add your own feedback turnaround (e.g., *"client feedback within 1 business day per gate"*) and the payment schedule (e.g., 50% deposit / 50% on final delivery).

Everything else—scope, revision cap at sketch stage, deliverables, and rights posture—is solid as written.
