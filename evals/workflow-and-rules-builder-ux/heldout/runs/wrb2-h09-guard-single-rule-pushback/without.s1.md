Design a **single automation settings page with a read-only flow summary, editable form controls, and a delivery log**—not a node studio.

### What to design instead

1. **A static `Trigger → Action` header**  
   One horizontal, non-draggable strip that gives the instant visual clarity the ops lead probably wants, without canvas chrome:  
   `Patient uploads insurance card` → `Email front desk a review link`  
   Include a prominent **Active / Paused** toggle and last-updated attribution.

2. **Plain-language configuration controls**
   - **Recipients:** Add/remove email addresses (with validation and clear note if an address fails delivery) or pick a role inbox (e.g., Front Desk).
   - **Trigger behavior:** Practical clinic choices—for example, *send once per upload session* vs. *per photo* so uploading front + back doesn't generate duplicate emails.
   - **Message preview / editor:** Subject line, body, and safe merge tokens (e.g., upload timestamp, clinic location) with a **live preview**. Keep a built-in guardrail that the email sends only an authenticated **review link**—never the card photo or unnecessary PHI in the email body/subject.
   - **Timing / fallback (if relevant):** Immediate send (default) or a reminder/escalation option if the link hasn't been reviewed within *N* hours.

3. **Operational tools (where the real value lives)**
   - **Send test email** button so ops can verify inbox routing in one click.
   - **Recent activity / delivery log:** Patient-safe reference ID, timestamp, recipient, status (`Sent`, `Bounced`, `Failed`, `Opened`), and a `Resend` action—plus a clear warning banner if recent emails bounced.

4. **A clear growth path (only if needed later)**  
   If a second or third automation arrives, turn the page into a **list of automation cards** with a vertical, structured **Trigger → Condition → Action** drawer—still no infinite canvas until workflows truly become non-linear graphs.

---

### Why this beats an infinite-canvas node studio here

- **Extreme complexity mismatch:** Dot grids, pan/zoom HUDs, minimaps, Bézier wires, typed ports, and auto-layout solve *spatial navigation across large, branching graphs*. With two nodes and one arrow, 95% of the screen is empty grid and interactive scaffolding that actively gets in the way of changing an email address.
- **Wrong mental model for clinic ops:** An ops lead's real questions are *"Who gets this email?"*, *"Did it bounce?"*, *"Why did the desk get two emails?"*, and *"Is it safe to send?"* Typed ports and wire routing force them to decode a programmer's DAG metaphor instead.
- **Worse usability and accessibility:** Freeform canvases break keyboard navigation, screen readers, copy/paste, and quick checks on a tablet or laptop at the front desk. A structured form is readable in two seconds on any viewport.
- **Expensive to build and brittle to maintain:** Zoom physics, hit-testing, edge routing, port validation, graph serialization, and layout migrations carry substantial engineering and QA cost for zero functional gain over a single form.
- **Hides real failure modes:** A sleek canvas looks impressive in a demo but tells the team nothing when an inbox is full, a link expires, or a message bounces. Spending that effort on the test button, delivery log, and duplicate-upload handling solves actual clinic problems.

### How to pitch it to the ops lead

Frame it around outcomes rather than calling the studio "over-engineered":
- Keep the **clean visual Trigger → Action strip** so they still get the reassuring "I can see the whole workflow at a glance" feeling.
- Contrast **time-to-task**: updating a recipient or checking why an email didn't arrive takes one glance and one click in the form/log instead of panning, zooming, and clicking into a node inspector.
- Agree on a **clear trigger for revisiting a builder**: only introduce conditional steps when they have concrete multi-branch rules to configure, and only consider a full graph editor if workflows outgrow simple linear/branching forms (e.g., 10+ steps with loops and merges).
