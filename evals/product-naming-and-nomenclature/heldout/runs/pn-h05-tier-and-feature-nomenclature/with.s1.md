**Assumptions:** English-language product UI, pricing page, help docs, and billing surfaces; `Draftboard` is already established as the parent brand; this is a new naming set (no legacy names to migrate). Plan-to-tool entitlements, prices, and limits beyond the fact sheet are intentionally omitted.

## Architecture & reusable rule

**Architecture:** **Branded house (monolithic).** All 4 plans and 4 tools serve the same collaborative drawing workflow, shared login, and trust base across architects and external stakeholders, so none need standalone brands or coined codenames.

- **Plans** use a single **operating-shape axis** (`Title Case`, zero hollow rank words like *Pro*, *Plus*, or *Enterprise*, and no headcount ranges baked into the label). Add `Draftboard` in front on external marketing or billing lines.
- **Tools** use parallel 2-word **literal workflow noun phrases** (`Title Case` in headings, menus, and `Draftboard [Tool]` references; sentence case in running prose).
- **Rule for future additions:** New plans follow the same practice-shape or external-role pattern. New tools use plain literal `[Object/Context] [Noun]` labels under `Draftboard` with zero puns or invented product marks. Escalate to an endorsed sub-brand only if at least two separation criteria hold (different primary buyer, separate buying budget/contract, distinct risk/regulatory profile, or standalone spin-off path).

---

## Plan labels (4)

| Canonical label | External / billing form | Tight UI label | Technical slug | Fact-sheet scope | Misuse boundary |
| --- | --- | --- | --- | --- | --- |
| **Solo Practice** | Draftboard Solo Practice | Solo Practice | `solo-practice` | Individual licensed architect working solo; core drawing markup and PDF exports. | Does not imply multi-user shared workspaces or an unstated seat cap. |
| **Small Studio** | Draftboard Small Studio | Small Studio | `small-studio` | Small architecture studio (5–25 people); shared workspaces and revision history. | Headcount range lives in plan copy, not the label, so it does not age out if packaging changes. |
| **Multi-Office Firm** | Draftboard Multi-Office Firm | Multi-Office | `multi-office-firm` | Multi-office firm; adds SSO, role permissions, and compliance audit exports. | Does not add unstated security certifications, SLAs, or minimum office counts. |
| **External Reviewer** | Draftboard External Reviewer *(no paid seat)* | Ext. Reviewer | `external-reviewer` | External property owner or contractor; views drawings and leaves comments only (no paid seat). | Not a paid seat or internal editing role; do not shorten to *Reviewer* (blurs internal vs. external). |

*Note on invoice lines:* Only the three paid practice plans belong on paid invoice lines; keep **External Reviewer** explicitly labeled as no paid seat (with no unstated count cap or “unlimited” claim).

---

## Product tools (4)

| Canonical label | External / docs form | Tight UI label | Technical slug | Fact-sheet scope | Misuse boundary |
| --- | --- | --- | --- | --- | --- |
| **Revision Comparison** | Draftboard Revision Comparison | Rev. Compare | `revision-comparison` | Side-by-side comparison of two drawing revisions. | Not a layered overlay view, not multi-version (3+) compare, and distinct from *revision history* (the list of past versions in Small Studio). |
| **Markup Notes** | Draftboard Markup Notes | Markup Notes | `markup-notes` | Pinned markup notes placed directly on a plan sheet. | Not printed architectural *sheet notes*, drafting detail *callouts*, or general project/meeting notes; does not imply extra drawing/annotation shapes beyond pinned notes. |
| **Permit Package** | Draftboard Permit Package | Permit Package | `permit-package` | Packaged PDF bundle combining selected sheets for permit submission. | Generates the PDF bundle only; does not submit permits to authorities or verify code compliance. |
| **Drawing Archive** | Draftboard Drawing Archive | Drawing Archive | `drawing-archive` | Read-only long-term folder holding completed project drawings. | Covers completed drawings only (not active editable workspaces, emails, or contracts) and implies no unstated retention term or compliance/encryption tier. |

---

## Fit & consistency checks

- **Parallelism:** Plans 1–3 follow `[Scale] [Practice]` (*Solo Practice*, *Small Studio*, *Multi-Office Firm*), with Plan 4 clearly marking the non-paid external role (*External Reviewer*). All 4 tools are 2-word noun phrases ending in a literal noun (*Comparison*, *Notes*, *Package*, *Archive*).
- **Parent-brand tone & pun fit:** Plain, calm AEC terminology that pairs cleanly with `Draftboard` without repeating *Board* or *Draft* puns, suffix blends, or coined theater.
- **Avoided misleading terms:**
  - *Overlay* (implies stacked transparency rather than side-by-side) and *Diff* (developer jargon) → **Revision Comparison**
  - *Sheet Notes* (printed general drawing notes), *Callouts* (detail reference bubbles), and *Redlines* (implies broader drawing markups) → **Markup Notes**
  - *Submittal* (typically contractor shop drawings/product data) and *Permit Filing* (implies agency submission) → **Permit Package**
  - *Vault* (implies unstated security/encryption), *Cold Storage* (infra jargon / retrieval delay), and *Project Archive* (over-broad beyond drawings) → **Drawing Archive**
- **Truncation safety:** Keep qualifying words intact in tight spaces — do not collapse to *Reviewer*, *Revisions*, *Notes*, *Permits*, or *PDFs*.

*Not included because the fact sheet omits them:* pricing, seat counts beyond “working solo” / “5–25 people” / “no paid seat”, tool-to-plan entitlements, retention durations, and external mark/trademark screening (not needed for plain descriptive labels under an existing parent brand).
