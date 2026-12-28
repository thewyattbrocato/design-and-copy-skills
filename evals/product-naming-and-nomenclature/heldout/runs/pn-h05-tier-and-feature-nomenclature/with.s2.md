### Architecture and reusable rule

**Architecture: Branded house** — All 4 plans and all 4 product tools sit directly under **Draftboard**. They serve the same architectural collaboration workflow, share one workspace, and rely on the same trust base across licensed architects, studios, firms, and invited external collaborators.

*Assumptions:* English-language architectural teams and collaborators; no prices, seat caps, billing cadences, or features beyond the supplied fact sheet are assigned.

**Reusable rule for future additions:**
- **Plans:** `Draftboard [Practice Scope]` in Title Case for paid practice tiers, and `Draftboard [Role/Type] Access` for non-paid collaborator access. Keep numeric headcount bands, prices, and limits out of canonical names and identifiers so they do not age out. Avoid hollow rank words (*Basic*, *Pro*, *Plus*, *Max*, *Ultimate*, *Enterprise*).
- **Tools:** Plain, 2-word **sentence-case** workflow noun phrases inside the app, help docs, and onboarding (`[Modifier] [Object]`). When referencing a tool outside the app where `Draftboard` is not already in context, write *“[tool] in Draftboard”* rather than Title-Casing it as a separate product mark.
- **When to break this rule:** Only escalate to an endorsed sub-brand or standalone name if at least two separation tests hold — a different primary buyer, an independent budget or contract, a conflicting brand tone/risk profile, or a realistic spin-off path.

---

### Plans (4)

Parallel practice-scope axis for the three organizational plans, paired with one access-level label for non-paid external collaborators.

| Canonical display name | In-app / short label | Technical identifier | Fact-sheet scope | Invoice / billing line | Misuse boundary |
| --- | --- | --- | --- | --- | --- |
| **Draftboard Solo Practice** | Solo Practice | `solo_practice` | Individual licensed architect working solo; core drawing markup and PDF exports. | `Draftboard Solo Practice` | Does not imply multi-user shared workspaces, revision history, or team admin controls. |
| **Draftboard Small Studio** | Small Studio | `small_studio` | Small architecture studio (5–25 people); shared workspaces and revision history. | `Draftboard Small Studio` | Headcount band (`5–25 people`) stays in descriptive copy, not the name or key; does not cover SSO, role permissions, or compliance audit exports. |
| **Draftboard Multi-Office Firm** | Multi-Office Firm *(tight space: `Multi-Office`; never `Firm`)* | `multi_office_firm` | Multi-office firm; adds SSO, role permissions, and compliance audit exports. | `Draftboard Multi-Office Firm` | Does not imply custom contracts, SLA promises, or security certifications beyond the stated features. |
| **Draftboard Guest Access** | Guest Access | `guest_access` | External property owner or contractor who views drawings and leaves comments only (no paid seat). | Not billed (no paid seat) | Does not include drawing markup, edits, PDF exports, approval/sign-off authority, or unauthenticated public links. |

---

### Product tools (4)

Parallel 2-word literal noun phrases in sentence case — same exact wording across the UI, help docs, and user support.

| Canonical display name | Tight-space UI label | Technical identifier | Fact-sheet scope | Misuse boundary |
| --- | --- | --- | --- | --- |
| **Revision comparison** | Compare *(inside an open drawing only; otherwise keep `Revision comparison` — never `Revisions`)* | `revision_comparison` | Side-by-side comparison of two drawing revisions. | Covers comparing two revisions side by side only — not revision history as a whole (and avoid shortening to *Revisions*, which blurs into Plan 2's revision history). |
| **Markup notes** | Markup notes *(never `Notes`)* | `markup_notes` | Pinned markup notes placed directly on a plan sheet. | Covers collaborative pinned overlay notes only — not general project notes or CAD drafting “sheet notes” printed on the drawing itself. |
| **Permit bundle** | Permit bundle *(never `Permits`)* | `permit_bundle` | Packaged PDF bundle combining selected sheets for permit submission. | Covers the combined PDF sheet package only — not permit applications, municipal forms, fee tracking, or agency submission/approval. |
| **Drawing archive** | Drawing archive *(never `Archive`)* | `drawing_archive` | Read-only long-term folder holding completed project drawings. | Covers read-only completed drawings only — not active editable drawings, non-drawing project files, or regulatory retention guarantees. |

*(For URL paths, mirror the same slugs in `kebab-case` — e.g., `/revision-comparison`, `/markup-notes`, `/permit-bundle`, `/drawing-archive`.)*

---

### Consistency and scope checks

- **Buyer clarity and architectural collisions:** **Markup notes** avoids colliding with CAD drafting “sheet notes”/keynotes; **Permit bundle** stays tied to the PDF sheet package rather than permit filings; **Guest Access** avoids implying sign-off authority the way *Reviewer* or *Approver* can; **Drawing archive** avoids promising archiving for non-drawing project records.
- **Parallel structure:** All three paid plans share one practice-scale shape (zero rank words or numeric caps baked into names), paired cleanly with one non-paid access tier. All four tools are 2-word literal noun phrases with no coined or branded suffixes.
- **Parent-brand tone fit:** Calm, plain, high-trust labels aligned with **Draftboard** — zero puns, drafting clichés (*Blueprint*, *Keystone*, *Atelier*), or UI branding theater.
- **Short-label scope safety:** Do not trim **Multi-Office Firm** to *Firm*, **Revision comparison** to *Revisions*, **Markup notes** to *Notes*, **Permit bundle** to *Permits*, or **Drawing archive** to *Archive* — each shortened form over-broadens the label past its actual workflow or plan scope.
