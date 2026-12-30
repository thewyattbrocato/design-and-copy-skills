## Aldergrid Release Notes — December 29, 2026

- Added a zip column to the fleet report.
- Changed the alert cooldown from [previous value] to [new value] for [affected alerts].
- Fixed an issue where exporting charts [broken symptom and condition].

---

## Questions for engineering before publishing

1. **`8f20a14` `change alert cooldown`:** What are the old and new values (or behavior), which alerts or plans are affected, and does this override existing customer settings or only apply to new ones? If it materially reduces or delays notifications, we should flag it at the top as a breaking change or action-required update.
2. **`1b94d77` `upgrade deps`:** Does any upgraded dependency patch a security vulnerability or cause a user-visible change? If it's a security fix, share the affected scope, whether customers must act, and CVE status (if any); otherwise we'll leave it out.
3. **`9a11b82` `Revert "compact table view"`:** Was compact table view added earlier in this same release (so customers never saw it and we keep it out), or was it already live in a prior release (so this removes an existing feature and needs to be announced at the top)?
4. **`d703f19` `draft webhook retry`:** Is this behind a disabled feature flag, intentionally deferred, or merged into tomorrow's push by mistake? It's held out of the draft—if it is shipping, share the retry behavior and limits.
5. **`3c81e0b` `fix chart export`:** What broke (e.g., failure, missing data, formatting error), and which export formats, chart types, or browsers were affected?
6. **`5e62c03` `add zip column to fleet report`:** What is the exact UI column label (and confirm "zip" means ZIP/postal code), is it also added to exported files (which could affect column-order imports), and is it available on all plans?
