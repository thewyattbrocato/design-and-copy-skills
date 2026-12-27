## Aldergrid Release Notes — December 27, 2026 ([version])

### New
- **Fleet report:** Added a ZIP column to the fleet report [specify if included in exports, sortable/filterable, or populated for historical records].

### Changed
- **Alert cooldown:** Updated alert cooldown behavior [old value → new value, affected alert types, and whether existing rules change].

### Fixed
- **Chart export:** Fixed an issue affecting chart exports [describe what broke and which chart types or export formats were affected].

### Held back — do not publish until confirmed
- **Compact table view (`9a11b82`):** Include a rollback note under **Changed** only if customers previously had access ([reason pulled, whether saved preferences reset, and whether it will return]).
- **Webhook retry (`d703f19`):** Omitted pending confirmation; `draft` reads as unfinished or behind a flag.
- **Dependency upgrades (`1b94d77`):** Omitted by default; assumed internal with no customer-facing change.

---

## Questions to ask engineering before publishing

1. **Alert cooldown (`8f20a14`)** — What changed (old → new value, or default/range), which alerts does it affect, and does it apply to existing alert rules? *(Default: hold until confirmed — customers will notice if alert frequency shifts.)*
2. **Webhook retry (`d703f19`)** — Is this actually live tomorrow or disabled/behind a flag? If it's live, what are the retry schedule, max attempts, and duplicate-delivery expectations? *(Default: omit.)*
3. **Compact table view revert (`9a11b82`)** — Did customers ever see this view, or was it only merged since the last release? If it was live, why was it reverted, do saved view preferences fall back cleanly, and is it coming back? *(Default: omit if unreleased; otherwise add a rollback note.)*
4. **Fleet report ZIP column (`5e62c03`)** — Does it show up in exports/APIs too (and could column changes break saved reports or scripts), is it US ZIP or international postal code, and what appears for older records? *(Default: describe as an on-screen column only, without claiming export or filter support.)*
5. **Chart export fix (`3c81e0b`)** — What symptom were customers hitting (failed download, blank output, truncated labels, etc.), and which chart types, formats, or browsers were affected? *(Default: keep the generic fix line only if you confirm the scope.)*
6. **Dependency upgrades (`1b94d77`)** — Any security fixes (CVEs/advisories to disclose), performance/behavior changes, or dropped browser/API/integration versions? *(Default: omit.)*
7. **Release completeness** — Is this the full set of changes shipping tomorrow (no missing commits, feature-flag flips, migrations, or expected downtime), and what version/tag should go on the notes?
