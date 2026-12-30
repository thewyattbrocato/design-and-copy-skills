Here’s a conservative draft that sticks strictly to what’s in the log, with bracketed placeholders wherever you’ll need details before publishing.

### Draft Release Notes

**Aldergrid Release — December 29, 2026** *(add version number if applicable)*

**New**
- **Fleet report:** Added a `[ZIP code]` column to the fleet report.

**Changes** *(confirm before publishing)*
- **Alert cooldown:** Updated alert cooldown behavior. `[Specify old vs. new duration and whether customers may see more or fewer alerts.]`
- **Compact table view:** *(Include only if this was live in the previous release.)* Reverted the compact table view. `[Add brief reason / whether it will return.]`

**Fixes**
- **Chart export:** Fixed an issue affecting chart exports. `[Specify what was failing and which chart/export formats were affected.]`

---

### Left Out of the Draft for Now
- **`d703f19` (`draft webhook retry`):** Excluded because "draft" suggests unfinished work or code behind a flag.
- **`1b94d77` (`upgrade deps`):** Typically omitted from customer-facing notes unless it includes a security fix or changes compatibility requirements.

---

### Questions for Engineering
You can paste this straight into chat:

1. **Chart export (`3c81e0b`):** What was the bug from a customer’s perspective, and which charts/export formats were affected?
2. **Alert cooldown (`8f20a14`):** What changed (old vs. new timing/rules), and should customers expect more or fewer alerts? Any impact on existing alert configs?
3. **Fleet report (`5e62c03`):** Is "zip" a ZIP/postal code (or something else), what’s the exact column label, and does it change CSV/export column order for automated parsers?
4. **Webhook retry (`d703f19`):** Is this incomplete/flagged off, or actually shipping live tomorrow? If live, what’s the retry behavior customers should know about?
5. **Revert (`9a11b82`):** Was "compact table view" live in the last release, or introduced and reverted within this cycle? If customers saw it, how should we explain the removal (and is it coming back)?
6. **Dependency upgrades (`1b94d77`):** Any security fixes, customer-visible bug fixes, or compatibility/browser/API changes we need to disclose?
7. **Full scope:** Is this the complete commit list going out tomorrow, and is there any expected downtime or migration?

Once you get answers back, drop them here and I can tighten this into final publish-ready notes.
