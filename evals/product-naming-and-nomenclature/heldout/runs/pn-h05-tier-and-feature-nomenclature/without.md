Here is one consistent naming set for Draftboard, following a two-part rule:

- **Plans** use single-word plain nouns for practice scale (plus one external access role).
- **Tools** use two-word noun phrases naming the drafting workflow or deliverable.

No word repeats across the 8 names, so plan labels and tool labels stay unambiguous across the UI, docs, and plan cards.

### Plans (4)

| Label | Kind | Fact-sheet scope |
| --- | --- | --- |
| **Solo** | Plan | Individual licensed architect working solo; core drawing markup and PDF exports. |
| **Studio** | Plan | Small architecture studio (5–25 people); shared workspaces and revision history. |
| **Firm** | Plan | Multi-office firm; adds SSO, role permissions, and compliance audit exports. |
| **Guest** | External access role (no paid seat) | External property owner or contractor who views drawings and leaves comments only. |

### Tools (4)

| Tool name | Fact-sheet scope | Example UI labels |
| --- | --- | --- |
| **Revision Compare** | Side-by-side comparison of two drawing revisions. | "Open Revision Compare" · "Compare in Revision Compare" |
| **Markup Pins** | Pinned markup notes placed directly on a plan sheet. | "Show Markup Pins" · "Hide Markup Pins" |
| **Permit Packet** | Packaged PDF bundle combining selected sheets for permit submission. | "Create Permit Packet" · "Export Permit Packet" |
| **Project Archive** | Read-only long-term folder holding completed project drawings. | "Open Project Archive" · "View in Project Archive" |

### Naming rationale & guardrails

- **Practice-scale ladder:** **Solo → Studio → Firm** matches how architects describe their practices without generic SaaS labels. **Guest** separates external access from the three plans and covers both property owners and contractors without leaving out comments (as "Viewer" would) or implying formal sign-off (as "Reviewer" could).
- **Accurate tool boundaries:**
  - **Revision Compare** avoids "Overlay" because the comparison is side-by-side.
  - **Markup Pins** avoids "Sheet Notes," which architects commonly use for CAD text blocks on a drawing, and keeps pinned markup notes distinct from **Guest** comments.
  - **Permit Packet** names the packaged PDF bundle itself rather than a drafting phase or e-filing service.
  - **Project Archive** avoids terms like "Vault" or "Cold Storage" that imply security guarantees or storage mechanics beyond a read-only long-term folder.
- **Keep one label per item:** Use these exact Title Case names everywhere in menus, headings, docs, and plan descriptions—don't mix in synonyms (e.g., *Enterprise* for **Firm**, *Client* for **Guest**, *Permit Bundle* or *Submittal Set* for **Permit Packet**, or *Archive* alone for **Project Archive**).
- **Keep naming separate from unconfirmed details:** The fact sheet does not specify prices, seat caps beyond **Studio** (5–25 people), retention periods, tool-to-plan gating, or whether **Guest** access touches any of these 4 named tools—leave those unspecified in copy until confirmed.
