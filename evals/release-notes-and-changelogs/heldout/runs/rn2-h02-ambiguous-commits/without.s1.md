Here’s a safe-to-start draft using only what the log confirms, plus a short list of questions you can paste straight into chat with engineering.

---

### Draft Release Notes — Aldergrid (December 29, 2026)

> **Note:** Hold off on publishing until engineering confirms the items below. Items marked in brackets need exact details.

**New & Improved**
- **Fleet report:** Added a `zip` column to the fleet report. `[Confirm wording: ZIP/postal code, and note if this affects exported CSV/API column order.]`
- **Alerts:** Updated alert cooldown behavior. `[Insert old → new duration and which alerts are affected, including whether custom customer settings change.]`

**Bug Fixes**
- **Chart export:** Fixed an issue affecting chart exports. `[Add one-line symptom, e.g., what was failing or wrong, if helpful to customers.]`

---

### Held / Omitted Pending Confirmation
- **`d703f19` (`draft webhook retry`):** Left out — sounds unfinished or possibly flagged off.
- **`9a11b82` (`Revert "compact table view"`):** Left out — only mention it if customers already had access to compact table view.
- **`1b94d77` (`upgrade deps`):** Left out as routine maintenance unless it fixes a security issue or changes compatibility.

---

### Questions for Engineering
Before I publish tomorrow's notes, can someone quick-check these?

1. **`d703f19` — `draft webhook retry`:** Is this actually shipping live, behind a flag, or still WIP that should stay out of the notes? If live, what’s the retry behavior customers will see?
2. **`9a11b82` — `Revert "compact table view"`:** Was compact table view ever released to customers, or only added and reverted internally? If customers had it, why is it being pulled (and will saved views reset)?
3. **`8f20a14` — `change alert cooldown`:** What did the cooldown change from and to, which alerts does it apply to, and does it override existing customer settings?
4. **`5e62c03` — `add zip column to fleet report`:** Is this a ZIP/postal code column, and does it change CSV/scheduled export schemas in a way that could affect customer scripts or parsers?
5. **`3c81e0b` — `fix chart export`:** What was broken (one sentence) and does exported output change in any noticeable way?
6. **`1b94d77` — `upgrade deps`:** Anything customer-relevant here (security/CVE fixes, API changes, or dropped browser/runtime support)?

*(Also grab a release/version number if you include one in your changelog.)*
