**Do not turn on any of the three features on the contractor-facing page.** Keep the external RFP specification strictly **view-only, immutable, and private to each reader** (no presence, no cursors, no inline editing or commenting).

On a sealed-bid municipal RFP, "engagement" comes from clarity, equal access to authoritative terms, and responsive formal communication—not social collaboration between competitors.

---

### Why Each Proposed Feature Fails

| Proposed Feature | Why It's Unsafe for a Sealed-Bid RFP |
| --- | --- |
| **Live viewer avatars** | Reveals **who is competing**, headcount, and when firms are actively reviewing. That leaks commercially sensitive participation data, distorts pricing behavior (e.g., bidding higher if few bidders appear active, or dropping out), and raises **collusion / bid-rigging** risk among 14 local competitors. |
| **Live cursor tracking** | Broadcasts **which sections, alternates, or risk clauses** competitors dwell on—exposing estimating focus and spotted ambiguities. With 14 active readers, darting cursors also add visual clutter that makes a dense technical spec harder to read. |
| **Inline collaborative editing** | Destroys the **single immutable specification** every bidder must price against ("common basis for bidding"). It enables accidental or malicious tampering (altered quantities, specs, or deadlines), breaks auditability and contract formation, exposes firms' estimating logic, and triggers **bid protests or mandatory re-bids**. |

**Do not offer "anonymous" presence or inline comments as a middle ground:**
- An **anonymous viewer count or anonymous cursors** still reveals competition level, review timing, and which clauses draw scrutiny (and in a pool of 14 firms, patterns are often easy to infer).
- **Shared inline comments** still leak questions and proprietary estimating concerns to rivals before answers are vetted by procurement.

---

### Where These Features *Do* Belong

Live avatars, cursors, and collaborative editing are genuinely useful **internally** while Oakridge Transit's engineering, project, and legal teams draft the RFP and review addenda. Keep that work in a **separate internal workspace** and publish only frozen, approved versions to the external bidder page.

---

### Better Ways to Keep Contractors Engaged Safely

Give contractors the tools that actually help them submit strong, accurate, compliant bids:

1. **Private Q&A with simultaneous, anonymized answers:** Let contractors submit questions privately before a stated cutoff. Publish written answers (and any resulting changes) to **all 14 contractors at once**, with the submitting firm's identity stripped.
2. **Versioned, read-only specs and formal addenda:** Show a clear version number, effective date, and an immutable addendum log with a concise summary of what changed (and/or a read-only redline PDF comparing revisions). Require formal addendum acknowledgment in the bid package.
3. **One-way update alerts:** Send email or portal notifications whenever an addendum, Q&A packet, or deadline notice posts—using **BCC** or individual messages so the recipient list never leaks competitor emails.
4. **High-utility reading aids:** Add a sticky table of contents, full-text search, jump links to addenda, print/downloadable static PDFs (with revision/checksum info), a clear deadline banner with time zone, and a submission checklist.
5. **Internal-only engagement tracking:** Log page views, PDF downloads, and addendum acknowledgments **for Oakridge Transit procurement staff only**—never surfaced to bidders—so your team can confirm everyone received updates before bid opening. (Check local rules on retaining and handling these logs.)

---

### Immediate Safeguards to Check

- **Verify the host tool's defaults:** If the spec is hosted on a collaborative platform (e.g., Google Docs, Notion, Confluence), a "view-only" share link can still expose live viewer presence, viewer names, revision history, comment drawers, or API metadata. Explicitly disable those settings—or publish a static web page / PDF set instead.
- **Test from an external account:** Open the shared link in a separate incognito/test session to confirm no bidder list, active-viewer count, cursor data, or comment UI is visible in the page or network responses.
- **Check distribution hygiene:** Ensure the link invite itself does not expose all 14 recipients (no CC'd group emails or visible folder membership).
- **Confirm municipal procurement policy with counsel:** Rules vary by jurisdiction on whether planholder/bidder lists must remain confidential prior to bid opening (and how pre-bid meetings or site walks are handled). Follow the applicable municipal code and procurement attorney's guidance.
