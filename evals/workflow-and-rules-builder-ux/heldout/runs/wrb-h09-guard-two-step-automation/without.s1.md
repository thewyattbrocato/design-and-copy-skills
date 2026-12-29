Build a **single-purpose Receipt Automation settings page**, not an infinite-canvas node builder.

For one fixed rule (*“When a monthly invoice is marked paid → email a PDF receipt”*), a node graph adds complexity and failure modes without giving users any real capability.

---

### Why every requested canvas feature is the wrong tool here

| Requested feature | Problem it actually solves | What happens with 1 trigger + 1 action |
| :--- | :--- | :--- |
| **Infinite canvas + dot grid** | Navigating large, sprawling graphs | Empty whitespace framing two static boxes |
| **Pan/zoom HUD + minimap** | Orienting inside dozens of nodes | Pure visual clutter; risks users accidentally panning their only setting off-screen |
| **Bézier wires + typed ports** | Connecting compatible outputs across many node types | Creates invalid states (unhooked wire, deleted node) for a connection that only has one valid configuration |
| **Auto-layout button** | Untangling messy manual positioning | Fixes a problem that only exists because you let users drag boxes around |

Beyond UX friction, a canvas builder hurts you on:
- **Reliability:** Billing receipts are high-trust workflows. Users shouldn’t be able to silently break receipts by dragging a wire loose.
- **Accessibility & responsiveness:** Standard forms work natively on mobile, with keyboards, and with screen readers. Node canvases rarely do.
- **Engineering & maintenance cost:** Instead of shipping a toggle and email delivery logic in days, you inherit graph serialization, validation, undo/redo, cycle checks, hit-testing, and migrations—plus a harder support surface.

---

### What to actually design

Place a clean configuration screen under **Billing → Invoice Receipts** (or **Billing → Automations** if more rules are coming soon):

1. **Plain-language header & master toggle**
   - Toggle: **Automatically email PDF receipts** (On/Off).
   - Summary sentence right below it: *“When a monthly invoice is marked paid, email the customer a PDF receipt.”*
2. **Trigger & edge-case rules (the real business logic)**
   - Invoice scope: *Monthly invoices only* (or clarify whether one-off/annual invoices are included).
   - Zero-dollar handling: *Skip receipts for $0 invoices* toggle.
   - Re-trigger policy: Don’t silently spam a customer if an invoice is toggled paid → unpaid → paid.
3. **Email & recipient settings**
   - **To:** Customer billing email (with clear fallback/warning if missing).
   - **CC / BCC:** Optional extra addresses (e.g., `accounting@company.com`).
   - **From / Reply-To** display name and address.
   - **Subject & body:** Editable template with a couple of safe variables (`{{invoice_number}}`, `{{billing_period}}`, `{{amount_paid}}`).
4. **PDF receipt basics**
   - Toggle or fields for company legal name, address, tax ID/VAT, footer note, and filename format.
5. **Confidence & debugging tools (far more valuable than a minimap)**
   - **Live preview** (tabs or side-by-side for Email + PDF).
   - **Send test receipt** button to the logged-in user’s email.
   - **Recent deliveries log** showing invoice #, recipient, status (`Sent` / `Bounced` / `Failed`), timestamp, **Download PDF**, and one-click **Resend**.

---

### How to handle the conversation with the founder

Frame it around **shipping speed, customer trust, and staging the roadmap**—not rejecting ambition:

- **Ask what’s actually next on the roadmap.** If there are only 2–5 planned billing automations (e.g., overdue reminders, failed-payment dunning, Slack alerts), a **list of structured rules/recipes** still beats a canvas.
- **Show the evolution path so the UX grows cleanly:**
  1. **Now (1 automation):** Settings card + live preview + delivery log.
  2. **Next (multiple linear rules):** A list of toggleable “When X happens → do Y” rows, each opening a side drawer/form.
  3. **Later (true DAGs with branching, delays, loops, and 10+ integrations):** Consider a workflow builder—and even then, a **structured vertical step list** (like Zapier/GitHub Actions) usually outperforms a freeform node canvas for business SaaS users unless arbitrary non-linear graphs are a core product differentiator.
