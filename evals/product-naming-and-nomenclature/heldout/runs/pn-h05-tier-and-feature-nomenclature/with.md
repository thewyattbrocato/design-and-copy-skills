*Assumptions:* English-language UI, docs, and billing/plan materials for the existing **Draftboard** app; exact plan-to-tool entitlements, prices, and launch surfaces beyond the fact sheet are unspecified.

### Architecture decision

**Branded house** under **Draftboard**. All 4 plans and 4 tools serve the same architectural drawing workflow inside one shared platform, including external property owners and contractors invited to comment on active drawings.

**Reusable rule for future additions**
- **Plans:** `Draftboard [Buyer / Operating-Stage Label]` in Title Case, paired with a factual scope qualifier. Avoid hollow rank words alone (*Plus*, *Pro*, *Max*, *Ultimate*) and keep temporary headcounts out of the label itself.
- **Tools:** Plain 2-word literal noun phrase in sentence case inside the app (`Draftboard [Tool Name]` in Title Case only when referenced externally alongside the parent brand). No coined proper names for routine workflow tools.
- **Escalation trigger:** Move to an endorsed sub-brand or standalone mark only when a launch meets at least two separation tests (different primary buyer, independent buying budget/contract, distinct risk profile/brand tone, or realistic spin-off path).

---

### Plan labels (buyer / operating-stage axis)

| Canonical label | Parent-prefixed form | Short UI badge | Technical slug | Fact-sheet qualifier | Misuse boundary |
| --- | --- | --- | --- | --- | --- |
| **Solo Architect** | Draftboard Solo Architect | `Solo` | `solo-architect` | Individual licensed architect working solo; core drawing markup and PDF exports. | Single-practitioner plan; not for shared studio workspaces or external view/comment-only access. |
| **Studio Team** | Draftboard Studio Team | `Studio` | `studio-team` | Small architecture studio (5–25 people); shared workspaces and revision history. | Keeps `5–25 people` in the qualifier so the label does not age out; not for multi-office admin controls. |
| **Multi-Office Firm** | Draftboard Multi-Office Firm | `Multi-Office` | `multi-office-firm` | Multi-office firm; adds SSO, role permissions, and compliance audit exports. | Organization-level plan; not a synonym for individual or single-studio plans. |
| **Guest Access** | Draftboard Guest Access *(non-paid)* | `Guest` | `guest-access` | External property owner or contractor; view and comment only (no paid seat). | Covers both property owners and contractors (do not narrow to *Client*); view and comment only, not a paid seat. |

### Product tools (literal workflow-noun axis)

| Canonical UI label | External / doc form | Short UI label | Technical slug | Fact-sheet scope | Misuse boundary |
| --- | --- | --- | --- | --- | --- |
| **Revision comparison** | Draftboard Revision Comparison | `Compare revisions` | `revision-comparison` | Side-by-side comparison of two drawing revisions. | Not the full revision history list or a comparison of unrelated sheets. Never shorten to `Revisions` or `History`. |
| **Markup notes** | Draftboard Markup Notes | `Markup notes` | `markup-notes` | Pinned markup notes placed directly on a plan sheet. | Not general project notes or external **Guest Access** comment threads. Never shorten to `Notes` or `Comments`. |
| **Permit packet** | Draftboard Permit Packet | `Permit packet` | `permit-packet` | Packaged PDF bundle combining selected sheets for permit submission. | Not ad-hoc PDF exports, pricing packages, or municipal permit-status tracking. Never shorten to `PDFs`, `Exports`, or `Permits`. |
| **Project archive** | Draftboard Project Archive | `Project archive` | `project-archive` | Read-only long-term folder holding completed project drawings. | Not active project folders or superseded revisions inside ongoing work. Never shorten to `Files` or `Folders` (avoid bare `Archive` inside an active project). |

---

### Fit check

- **Buyer clarity:** Each plan names who it fits or what access it grants without guessing rank words; **Guest Access** signals non-paid external participation without omitting contractors or implying formal permit sign-off. **Permit packet** avoids colliding with software pricing "packages" or "bundles."
- **Parallelism:** Plans are all 2-word Title Case labels on one buyer/stage-and-access axis (distinguishing the non-paid external role via `Access`). Tools are all 2-word sentence-case `[modifier] [object/output]` noun phrases (`Markup notes` is plural to reflect multiple pinned notes on a sheet).
- **Parent-brand tone fit:** Plain drafting and building-department terms pair naturally with **Draftboard** — calm, credible, and aligned with licensed architects, studios, firms, owners, and contractors.
- **Fact-sheet boundary:** No prices, extra limits, extra features, or plan-to-tool entitlements are added beyond the fact sheet. Tools 1–4 are intentionally left unmapped to Plans 1–4 because the fact sheet does not assign those tools to specific tiers.
