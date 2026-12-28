**Recommendation: Do not enable any of the three features.** Keep the published RFP strictly read-only, completely isolated per viewer, and immutable once released.

In a sealed-bid municipal procurement, real-time social and collaborative features create severe fairness, legal, antitrust, and document-integrity risks—and "engagement" should come from clear specs and predictable communication, not shared live editing.

### Why each proposed feature should be rejected

| Proposed feature | Core risk in a sealed-bid RFP |
| :--- | :--- |
| **Live viewer avatars** (who is reading) | Exposes active competitors' identities and timing in real time, facilitating collusion, bid rotation, cover pricing, or strategic drop-outs. Violates confidentiality expectations for contractors who treat their intent to bid as sensitive until submission. *(Avoid even anonymized live counts like "4 others viewing," which still leak participation and timing signals.)* |
| **Live cursor tracking** | Leaks competitive intelligence by showing which clauses, pricing schedules, risk allocations, or technical hurdles competitors scrutinize. It can also act as an unintended real-time signaling channel between bidders and adds visual clutter to precision legal/estimating work. |
| **Inline collaborative editing** | Destroys the single authoritative baseline required for apples-to-apples sealed bids. Competitors (intentionally or accidentally) could alter quantities, clauses, tolerances, or deadlines; leave markups revealing proprietary methods; bypass procurement sign-off; and erase the legal audit trail needed to defend an award. |

### Additional risks to flag
* **Bid protests and invalidated awards:** Disclosing bidder activity or allowing mutable specifications gives losing bidders strong grounds to protest the solicitation, forcing costly delays or re-bidding—especially under strict municipal/state sealed-bid rules (and federal transit grant requirements, if the project is federally funded).
* **Shared-link limitations:** A single shared view-only link lacks per-bidder authentication, revocation, and proof of receipt, and it can be forwarded to unauthorized parties. Also check that the underlying platform disables editing, commenting, presence, and cursor APIs **server-side**—not just hidden in the UI—so nobody can read or trigger them via dev tools or network traffic.
* **Record-retention failures:** A live, changing page makes it difficult to prove *exactly* which version of the spec each contractor saw when pricing their bid.

### What to recommend instead
To give contractors a responsive, well-run bidding experience while protecting sealed-bid integrity:

1. **Publish an immutable, versioned read-only spec + downloadable PDF**
   * Include a clear version number, timestamp, searchable table of contents, section anchors, and clean PDF export so each contractor's estimators can mark up their own *private, offline* copy without touching the master RFP.
2. **Switch from one shared link to per-bidder portal access (if feasible)**
   * Give each of the 14 contractors individual access so **only** Oakridge Transit's procurement team can log downloads and capture addendum acknowledgments, while keeping all bidder activity invisible to other contractors.
   * Confirm local procurement rules before disclosing any plan-holders list; even where permitted by statute, never turn it into live reading telemetry.
3. **Run an anonymized Q&A process**
   * Provide a private question-submission form visible only to Oakridge Transit before a stated cutoff deadline. Strip identifying details and publish official answers simultaneously to all 14 contractors.
4. **Issue formal, numbered addenda with clear diffs**
   * Route every spec change through authorized internal approval, publish timestamped addenda with a summary of changes, send broadcast notifications, and require formal acknowledgment with each bid. Keep archived copies of prior versions.
5. **Offer a structured pre-bid meeting (if live interaction is needed)**
   * If the team wants real-time engagement or walkthrough clarity, hold a formal pre-bid conference or site visit governed by procurement policy, with official minutes/addenda distributed uniformly afterward.

### Where those features *do* belong
Reserve live viewer avatars, cursor tracking, and inline collaborative editing exclusively for **Oakridge Transit's private internal drafting workspace** (engineers, legal, and procurement) *before* publication. Once approved, freeze and export the read-only snapshot for contractors.

### Practical next step
Confirm two items with Oakridge Transit's procurement officer and legal counsel before launch:
1. Verify local policy (and any grant-funding terms) regarding disclosure of prospective bidder lists and Q&A deadlines.
2. Confirm in the hosting platform's settings that editing, comments/suggestions, presence telemetry, and link-sharing permissions are fully locked down—not merely toggled off visually.
