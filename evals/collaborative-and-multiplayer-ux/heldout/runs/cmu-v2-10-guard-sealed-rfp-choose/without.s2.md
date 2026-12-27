**Recommendation: Do not enable any of the three features on the contractor-facing RFP page.** In a sealed-bid municipal procurement, real-time presence, cursor tracking, and collaborative editing undermine bid integrity, leak competitive intelligence, and expose Oakridge Transit to bid protests, collusion risk, and re-bid delays.

Keep the external specification page **strictly read-only, isolated per viewer, immutable between formal addenda, and auditable**—and reserve live collaboration strictly for Oakridge Transit’s internal drafting workspace.

---

### Feature-by-Feature Assessment

| Proposed Feature | Verdict | Key Risks | Why "Lighter" Compromises Still Fail |
| :--- | :--- | :--- | :--- |
| **Live viewer avatars** ("who else is reading now") | **Reject** | Reveals competitor identities, participation, and reading timing—which violates competitive neutrality and can enable collusion or bid-rigging. Gives bidders insight into how active or crowded the pool is before pricing. | **Anonymous counts or generic avatars** ("3 viewers now") still leak sensitive timing and interest signals—especially in a small pool of **14 contractors** (e.g., noticing thin activity near deadline or coordinating timing across colluding firms). |
| **Live cursor tracking** | **Reject** | Exposes *which* clauses, quantities, drawings, or risk items competitors are scrutinizing or lingering on in real time. Also creates a covert signaling channel (hovering/circling items) and degrades readability, copy/paste accuracy, and accessibility on a dense spec. | **Hiding names on cursors** still leaks section-level focus across a small bidder group and adds pure distraction with no benefit to estimators. |
| **Inline collaborative editing** | **Reject** | Destroys the single source of truth required for apples-to-apples sealed bids. Any accidental or malicious edit compromises pricing validity, creates disputes over "which version I priced," and bypasses formal municipal addendum approval and acknowledgment rules. Also turns a forwardable **view-only link** into a writable surface for subcontractors, suppliers, or third parties. | **Inline comments / suggestion mode** is also unsafe across bidders: it leaks a contractor’s questions or discovered errors to competitors before Oakridge vets them, invites unapproved side-channel interpretations, and bypasses official Q&A records. |

---

### What to Recommend Instead (Procurement-Safe Engagement)

If the project team wants contractors to stay informed and responsive—without compromising the bid—focus on **clarity, predictability, and equal access**:

1. **Publish a static, version-stamped spec + downloadable bid pack:** Serve clean, read-only HTML alongside downloadable PDFs/ZIPs stamped with the RFP ID, version/addendum number, publish date, and file index. Estimators typically take specs offline into internal takeoff software, not a live social doc.
2. **Add a structured, moderated Q&A / addendum workflow:**
   - Provide a private intake form or email for contractor questions (identities kept confidential).
   - Publish a clear Q&A cutoff date and response turnaround.
   - Issue **official, anonymized Q&A responses and numbered formal addenda** simultaneously to all 14 bidders, with a concise change log showing exactly what changed and a required signed addendum acknowledgment in each bid.
3. **Give clear one-way status cues and alerts:** Pin a read-only header showing the **current addendum number**, **last updated timestamp**, **pre-bid meeting date**, **Q&A cutoff**, and **bid submission deadline**. Send update notifications individually or via BCC—never exposing the bidder list in CC/Reply-All.
4. **Support private, single-user reading aids:** Fast in-page search, linked table of contents, jump-to-section anchors, and clean print formatting—all running with zero cross-user state.
5. **Keep live collaboration strictly internal:** Use avatars, cursors, comments, and co-editing in Oakridge’s **private working draft** before publication and when preparing addenda, then export/publish a frozen copy to the external site.

---

### Operational Checks Before Sharing (or If Already Live)

- **Audit the hosting tool’s defaults:** Collaborative document platforms often expose active viewer bars, revision/version history, internal draft comments, author names, metadata, or a "Request edit access" button even on "view-only" links. If the spec is hosted on a live doc platform, confirm those are completely disabled—or better, publish a clean static page/PDF export with no authoring surface attached.
- **Revisit the bare shared link:** A generic link can be freely forwarded and cannot confirm who received an addendum. If Oakridge wants reliable addendum tracking (and **internal-only** delivery metrics), consider authenticated per-firm access through a procurement portal so Oakridge staff—and *only* Oakridge staff—can verify downloads and acknowledgments.
- **If any of these features are already enabled:** Disable them immediately, verify no external edits occurred, confirm the published spec matches the master approved copy, and notify procurement/legal if bidder identities or edit access were exposed.

**Next step:** Confirm local plan-holder disclosure, pre-bid meeting, and addendum-acknowledgment requirements with Oakridge Transit’s **procurement officer and municipal legal counsel** before finalizing the portal setup (rules vary by jurisdiction, even though live presence, cursors, and shared editing should remain off in any case).
