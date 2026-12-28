Harborline Cargo is currently combining the **worst parts of a live canvas app** (visual noise, intrusive pings) with **none of the safety of a real-time system of record** (silent data loss, broken permissions). Right now, a spreadsheet beats it on calm readability, predictable conflict behavior, and alert hygiene—so switching back is the rational move for supervisors.

## Summary & Severity Ranking

| Priority | Issue | Area | Severity | Score (1–5) | Core Failure |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | Silent overwrite on bay capacity rows | Data Integrity & Trust | **Critical (P0)** | **1 / 5** | Invisible data loss on an operational record |
| **2** | Email + push to 15 followers on every cell edit | Signal-to-Noise | **High (P1)** | **1 / 5** | Alert flooding drives users to mute or abandon the app |
| **3** | `@name` emails unpermitted users → Access Denied | Coordination & Access Safety | **High (P1)* ** | **2 / 5** | Broken handoffs; **check for data leak in email body** |
| **4** | 22 bright cursors & banners, incl. 30-min-idle tabs | Visual Hierarchy & Presence | **Medium (P2)** | **2 / 5** | Clutters dense table data and fakes active presence |

*\*Escalate to **P0 immediately** if mention emails currently include the row note text, bay details, or shipment data.*

---

## Critique by Issue (in Fix Order)

### 1. Silent overwrites on bay capacity rows — **P0 (Fix First)**
- **What fails:** Last-write-wins with no conflict detection, no attribution, and no warning silently destroys edits. Because the prompt notes conflicts on the same *row*, there is also a high risk that two supervisors editing **different columns** (e.g., notes vs. pallet count) overwrite each other if saves replace the whole row.
- **Why supervisors leave:** One lost bay allocation causes real dock damage (double-booked bays, stalled trucks, radio double-checking). Once supervisors cannot trust that a saved cell stays saved, they keep a local spreadsheet as their real source of truth.
- **What to build:**
  - **Optimistic concurrency control (`version` / ETag) on every save**, with **field-level merging** for independent columns and row-level invariant checks for coupled capacity math (e.g., `allocated` vs. `remaining` vs. `max`).
  - **Non-destructive conflict banner:** Never discard the second write silently. Keep the supervisor's draft intact in place and surface *who changed the field, when, the previous value, current saved value, and their draft*, with explicit choices: *Keep current*, *Use mine*, or *Review row*.
  - **Scoped active-edit indicator:** Highlight only a cell/row currently being edited (*"Maya editing"*)—not idle viewers or floating arrows. Avoid hard row locks (supervisors walk away to the dock with cells focused); if a brief soft lock is used, auto-release on blur or short inactivity.
  - **Recovery & trust cues:** Add per-row audit history (`who`, `field`, `old → new`, `timestamp`), single-step **Undo** for own edits, and a clear sync state (`Saving…` / `Saved` / `Offline — unsynced`).

### 2. Email + push to all 15 followers on every cell edit — **P1 (Fix Second)**
- **What fails:** Routine cell tweaks, typo fixes, and multi-cell updates fire two high-interrupt channels (email *and* mobile push) to 15 people every time. Twenty edits across a shift becomes 300 pushes and 300 emails.
- **Why supervisors leave:** Editors feel punished for updating the table because every edit spams 15 coworkers; followers immediately mute notifications or route emails to trash, which guarantees they miss genuinely urgent bay changes later.
- **What to build:**
  - **Stop outbound email and push on routine cell edits by default.** Live updates belong in the grid and an in-app activity/history log—not inboxes or lock screens.
  - **Split events into tiers with matching defaults:**
    - *Routine edits* (cell tweaks, drafts, incremental adjustments): silent live sync + in-app row history.
    - *High-signal exceptions* (over-capacity, shipment held/delayed, post-cutoff reassignment): optional immediate alert or shift digest based on explicit rules.
    - *Direct `@mentions` / assignments*: immediate in-app alert; send email/push only if unread after a brief grace window (e.g., 2–5 min) and suppress while the user is actively viewing the table.
  - **Coalesce bursts:** Collapse rapid edits by the same user on the same bay into one summary event (*"Luis made 6 updates to Bay 3"*) instead of 6 alerts.
  - **Replace all-or-nothing warehouse following:** Default new followers to *Mentions only*, offer opt-in *Exceptions* or *Shift digest*, and include one-click mute/unsubscribe on every email.

### 3. Org-wide `@name` mentions that dead-end on Access Denied — **P1 (Fix Third; P0 if leaking content)**
- **What fails:** The mention picker ignores warehouse permissions, gives the sender false confirmation that a teammate was looped in, and strands the recipient on an unrecoverable error page.
- **Security risk to audit first:** If the outbound email contains the note text, warehouse name, customer, or shipment fields, Harborline is emailing restricted data to unauthorized staff—fix that server-side **before** everything else.
- **Why this comes right after #2:** Once broadcast alerts are silenced, `@mentions` become the main way supervisors pull coworkers into a specific row. If mentions keep failing, teams won't adopt the quieter notification model.
- **What to build:**
  - **Permission-aware picker:**
    - Separate results into *Has access* and (only if directory visibility policy allows) muted *No access to this warehouse* entries—do not silently email a raw link to someone without access.
    - If a sender selects someone without access, show a pre-send choice: *Grant access and notify* (only if the sender is authorized and policy allows), or *Request access from [Warehouse Admin]*—making clear the person **has not seen the note yet**.
    - If internal policy forbids revealing warehouse membership/non-access, filter `@name` strictly to authorized members and label the picker *"Only members with access to this warehouse."*
  - **Enforce authorization at email generation:** Strip restricted note/row content from any email sent to a user who lacks current access.
  - **Actionable landing page:** Replace the bare Access Denied dead-end with a **Request Access** screen (who to request from, one-click request, confirmation state) without revealing sensitive row contents.

### 4. Bright floating cursors and full-name banners for 22 tabs (incl. idle) — **P2 (Fix Fourth — or Ship in Parallel)**
- **What fails:** Copying whiteboard/Figma-style floating pointers onto a **dense operational data grid** covers bay numbers and shipment statuses with decorative chrome. Keeping pointers visible after 30 minutes idle creates dishonest presence—making it look like 22 people are actively watching the grid when most walked away.
- **Why supervisors leave:** Dense tables depend on fast row/column scanning. Floating arrows break alignment, hide data, add visual tension, and make plain spreadsheets look calm and usable by contrast.
- **What to build:**
  - **Remove floating pointer arrows completely.** On a table, raw XY mouse coordinates carry almost no meaning; the unit of coordination is the **cell or row**.
  - **Move presence to a calm header bar:** Show active viewers as a compact avatar stack + count (*"4 active"*, overflow popover for the rest). Hide idle tabs from live highlights rather than parking them on the grid.
  - **Separate viewing from editing:** Passive viewers appear only in the header bar. Only users *actively focused on or editing a cell* get a muted, thin cell border—with a compact name chip shown while actively typing or on hover, never permanently stamped across the screen.
  - **Aggressive idle decay:** Fade active cell highlights after ~2 minutes of inactivity and clear grid presence entirely after ~5 minutes idle (and immediately on disconnect/tab close). Never linger to 30 minutes.

---

## Recommended Fix Order (and Quick-Win Sequencing)

1. **P0 — Data integrity (and security check):** Audit mention emails for leaked note content immediately (fix at P0 if present). Simultaneously build optimistic concurrency (`version`/ETag), field-level merging, non-destructive conflict UI, and row audit history.
2. **P1 — Notification storm:** Turn off routine cell-edit emails/pushes, batch rapid edits, and default followers to *Mentions only* + optional exceptions/digests.
3. **P1 — `@name` permission mismatch:** Make the picker permission-aware, gate email content server-side, and add an actionable *Request Access* landing flow so `@mentions` can reliably carry coordination once broadcasts stop.
4. **P2 — Presence clutter *(good parallel quick win)*:** Even though it ranks fourth on severity, deleting floating cursors and adding a 2–5 minute idle timeout is small, low-risk frontend work. Ship it **in parallel with #1** so supervisors immediately get a readable table while backend conflict handling lands.

---

## What to Keep
- **Real-time shared state** as the single source of truth—once conflicts are safe and edits are quiet.
- **Row notes and `@mentions`** as the targeted replacement for 15-person warehouse blasts.
- **Cell-level edit presence** (knowing someone is updating Bay 4 right now), stripped down to header avatars and muted active-cell borders.
- **Warehouse-level access controls**—the authorization boundary is right; the mention picker and mailer just bypass it in UX.

## Check Before Building
1. **Email payload audit:** Do `@mention` emails currently include the row note body, bay ID, or shipment details?
2. **Save model & dock connectivity:** Are updates full-row PUTs or field-level patches, and do supervisors hit Wi-Fi dead zones on the warehouse floor? (Offline retries multiply silent overwrites.)
3. **Coupled capacity rules:** Which columns on a bay capacity row depend on each other (e.g., `allocated`, `remaining`, `max`) so two valid edits to *different* fields can still create an invalid bay state?
4. **Permission policy:** May supervisors grant warehouse access when mentioning a teammate, or must every grant go through an admin—and is showing *"No access"* status acceptable under internal policy?
5. **Follower makeup:** Who makes up the 15 followers vs. 22 open tabs? Separate active floor supervisors from passive stakeholders so digests vs. live alerts map cleanly to real roles.
