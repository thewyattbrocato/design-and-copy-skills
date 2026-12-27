## Aldergrid — December 27, 2026

- Added a zip column to the fleet report.
- For [affected alerts], changed the alert cooldown from [previous duration] to [new duration]. [Note whether existing alert rules keep their current setting or update automatically.]
- When exporting [affected chart type or format], fixed an issue where [observed symptom].

---

### Questions for engineering before publishing

- **`change alert cooldown`:** What are the previous and new cooldown durations, which alerts are affected, and do existing alert rules keep their current setting or update automatically? (If this overrides customer settings or suppresses expected alerts, move it to the top as a notice.)
- **`fix chart export`:** What failed during export, which chart types or export formats were affected, and do customers need to re-export previous files?
- **`add zip column to fleet report`:** What is the exact UI column label and format, is it enabled for all accounts, and does it change CSV/API export column order?
- **`upgrade deps`:** Does this include any security fix, compatibility requirement, or user-visible behavior change that should be disclosed?
- **`draft webhook retry`:** Is this behind a disabled flag or not shipping tomorrow? If it is going live, what is the retry behavior and could webhook endpoints receive duplicate deliveries?
- **`Revert "compact table view"`:** Was compact table view ever released to customers in a previous build, or was it added and reverted before shipping? (If customers already have it, reverting it needs a removal note.)
