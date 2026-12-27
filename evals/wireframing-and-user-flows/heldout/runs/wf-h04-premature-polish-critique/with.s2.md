**Verdict:** Hold engineering kickoff. This is a styled happy-path mockup, not a build-ready wireframe. Keep the single-workspace concept (member list + count + primary seat-upgrade action), strip the visual polish, replace the filler data, and map every branch and failure state before handing it to engineering.

---

### 1. What Is Wrong and How to Fix It

| Issue in shared draft | Why it blocks review / engineering | Required fix |
| --- | --- | --- |
| **Premature visual polish** (`#0F172A` dark slate, indigo gradients, glassmorphic cards, custom SVG illustrations) | Steers reviewers into debating color, blur, and artwork instead of task order and missing paths, and implies visual design is locked before behavior is defined. | Redraw in strict grayscale (`#ffffff`, `#f4f4f5`, `#e4e4e7`, `#71717a`, `#18181b`) with 1px borders (`#d4d4d8` / `#a1a1aa`), system sans/monospace fonts, and `[IMG: ...]` crossed-box placeholders only if a media slot is actually needed. Limit to 3 hierarchy levels (1 primary heading/action, 2–4 secondary items, tertiary metadata). |
| **Latin placeholder copy** (`Lorem ipsum dolor sit amet` + two-line Latin subcopy) | Hides whether real billing terminology, plan tier, seat ratio, and renewal/proration warnings fit cleanly or make sense to an admin. | Replace with real domain copy and test worst-case wrapping. Example heading: `Team Billing & Seats — Business Annual (12 of 12 seats assigned)`. Subcopy: `Additional seats are billed pro-rata for the remainder of the current cycle, renewing Jan 15, 2027.` |
| **Toy table data & missing states** (`Team Members (5)` with `Alice`, `Bob`, `Carol`, `Dave`, `Eve`; no roles, pending invites, or deactivated rows) | Conceals wrapping/truncation for long names and emails, hides optional missing fields, and forces engineers to invent badges, columns, and row actions. | Populate with realistic worst-case rows covering roles (`Owner`, `Admin`, `Member`, `Billing Manager`), long wrapping text, `Pending invite`, `Deactivated`, and missing optional fields (see sample table below). |
| **Dead-end `Upgrade Seats` button** (no destination screen or flow arrow) | Leaves engineering guessing whether it opens an inline modal, a drawer, a multi-step checkout, or a contact-sales flow—and omits proration confirmation and Back/Cancel behavior. | Convert into a labeled wireflow where every connector names the trigger and condition, with explicit `Back` / `Cancel` routes noting whether draft inputs persist. |
| **Missing critical edge/error states** (no failed card payment, no remove-admin warning, no seat-cap state) | Billing and permission flows fail at the seams; omitting them guarantees bugs or unreviewed last-minute dev decisions around money and lockouts. | Add explicit frames/states for all three named cases plus the remaining non-happy states below. |

---

### 2. Fixed Table Structure (Worst-Case Sample Data)

Replace `Alice`–`Eve` with realistic rows that stress wrapping, roles, missing fields, and lifecycle states. Show the active seat count against the plan limit (e.g., `12 / 12 seats assigned — 10 active, 2 pending invites; deactivated seats do not count`).

| Name & email | Role | Status | Last active | Row actions |
| --- | --- | --- | --- | --- |
| `Alexandria Montgomery-Keller` (`a.montgomery-keller@northstar-logistics.example`) | Owner | Active | Today, 9:14 AM | `View details` (cannot remove self while sole Owner) |
| `Priya Subramanian` (`priya.subramanian@northstar-logistics.example`) | Admin | Active | 2 days ago | `Change role`, `Remove admin` |
| `Marcus Chen` (`m.chen@northstar-logistics.example`) | Billing Manager | Active | Dec 20, 2026 | `Change role`, `Deactivate` |
| `new-hire.onboarding-team@northstar-logistics.example` | Member | Pending invite (sent Dec 24) | — (Never signed in) | `Resend invite`, `Revoke invite` |
| `Devon Okafor` (`devon@northstar-logistics.example`) | Member | Deactivated (Dec 12) | Dec 10, 2026 | `Reactivate` (gated by seat cap) |

---

### 3. Fixed Wireflow (Key Branches & Recovery Loops)

Anchor entry (`Settings -> Billing & Seats`) and exit (updated seat count/receipt, invite sent, or member removed). Put the trigger and condition on every arrow:

```text
[Team Billing & Seats] (entry: Settings nav / plan-limit banner)
   |
   |-- Click "Upgrade Seats" (self-serve plan)
   |      v
   |   [Select Seat Count & Review Proration] <--(Edit seat count, keeps card choice)--+
   |      |-- seat count < currently assigned --> inline validation error              |
   |      |-- exceeds self-serve max -----------> [Request Enterprise Quote]           |
   |      |                                         `-> [Confirmation: Sales Pending]  |
   |      |-- Click "Confirm & Charge" ---------> [Processing (submit disabled)]       |
   |                                                |-- card succeeded --> [Receipt + updated seat count]
   |                                                |-- card declined ---> [Payment Error (inline on same screen)]
   |                                                |                        inputs kept -> Retry / Update Card / Support
   |                                                `-- Click "Cancel" --> [Team Billing & Seats] (no charge)
   |
   |-- Click "Invite Member"
   |      |-- seats available (assigned < cap) -> [Invite Drawer / Modal]
   |      |                                         |-- valid email -> row added as "Pending invite"
   |      |                                         `-- invalid/duplicate email -> inline field error
   |      `-- at seat cap (assigned == cap) ----> [Seat Cap Blocked State]
   |                                                `-> "Upgrade Seats" (branch above) OR "Deactivate a Member"
   |
   |-- Click "Remove Admin" / "Revoke Access"
          |-- target is sole Owner/Admin -------> [Blocked Warning]
          |                                         `-> must promote another Owner/Admin first
          `-- another Admin/Owner exists -------> [Confirm Admin Removal Modal]
                                                    |-- names consequence (loses billing & member access)
                                                    |-- "Cancel" -> returns to table, no change
                                                    `-- "Remove Admin" -> updates role/status + confirmation notice
```

---

### 4. Additional Non-Happy States to Add

Besides failed payment, admin removal, and seat cap, specify these before build:

- **Empty (zero extra members / zero invites):** Single-owner workspace explaining how seats work, with `Invite teammate` as the one primary action.
- **Zero search/filter results:** Show the active query and role/status filter chips clearly, with a `Clear filters` action.
- **Loading / slow work:** Skeleton rows on initial table load; inline progress + disabled duplicate-submit button during `Confirm & Charge` and `Send Invite`; timeout message with safe retry (preventing double charges).
- **Inline validation:** Bad/duplicate email on invite; seat quantity reduced below currently assigned active + pending seats.
- **Pending / async hold:** `Pending invite` (awaiting invitee action, with `Resend`/`Revoke`), pending 3DS/bank payment verification, or scheduled downgrade taking effect at period end (with `Cancel change`).
- **Permission / role-gated view:** What a `Member` or non-billing user sees (read-only summary or denied notice naming who to ask—no clickable dead buttons).
- **Narrow / mobile collapse:** Explicit stacking order (summary + seat cap status -> primary `Upgrade Seats` / `Invite` -> search/filters -> member cards or horizontally scrollable priority columns).

---

### 5. Engineering Handoff Annotations (What to Attach)

Keep notes behavioral—do **not** put hex colors, pixel redlines, or font specs in wireframe handoff annotations (those belong to the downstream design system / UI pass):

1. **Triggers & transitions:** Every click/submit target, success destination, and whether `Back`/`Cancel` preserves entered inputs.
2. **State matrix per screen:** Empty, zero-results, loading/disabled submit, inline validation, payment/system failure, pending/async, and permission-gated view.
3. **Data bounds & truncation:** Default sort order (e.g., Role priority then name, or Pending first), pagination threshold, max characters/wrapping rule for names and emails, duplicate-invite handling, and seat min/max rules (mark `[confirm with backend]` for exact limits).
4. **Responsive stacking order:** Which columns/actions stay visible and which move under a row menu or collapse below the primary action on narrow screens.
5. **Boundary note:** Explicitly state that colors, spacing tokens, typography, and component skins will come from the design system in a separate visual pass.

---

### 6. Framing the Re-Review

When the designer shares the revised greybox wireflow, open with a fidelity contract (*"Styling is intentionally stripped; review step order, permissions, and failure paths only"*) and ask concrete structural questions:

- *"Should deactivating an Admin immediately free their seat and revoke active sessions, or wait until the next billing cycle?"*
- *"When the team hits the seat cap, should `Invite Member` remain visible and route to an upgrade prompt, or be disabled with inline explanation?"*
- *"Does `Upgrade Seats` belong as an inline modal over the table or a dedicated checkout screen with a persistent billing summary?"*
- *"On failed payment during seat upgrade, should the pending invite stay blocked or hold as a draft until the card succeeds?"*

If someone comments on colors, spacing, or polish during that review, redirect to structure (*"Which detail at the top needs to stand out first to make the seat-upgrade decision?"* or *"Which row column isn't needed to decide whether to remove someone?"*).
