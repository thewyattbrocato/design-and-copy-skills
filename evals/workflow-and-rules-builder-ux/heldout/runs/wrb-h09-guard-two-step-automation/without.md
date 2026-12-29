Skip the node canvas. For a single two-step rule (`invoice paid → send PDF receipt`), an infinite canvas gives users pan, zoom, minimap, and wire management for a graph with **two nodes and zero branches**.

### What to design instead

A **single "Automated Receipts" settings page** under Billing/Invoice Settings, structured around what customers actually care about:

1. **Clear rule header & toggle**
   - Plain-English summary: *"When a monthly invoice is marked paid, email the customer a PDF receipt."*
   - On/off switch with immediate saved state (and a trigger scope selector only if you genuinely support alternatives like one-off vs. recurring invoices).
2. **Email & recipient controls**
   - **To:** billing contact on file (plus optional CC/BCC if needed)
   - **From / Reply-to:** sender address (or link to global email settings)
   - **Subject & body:** editable copy with simple clickable variables (`{{invoice_number}}`, `{{amount}}`, `{{paid_date}}`)
3. **Live preview & "Send test"**
   - Side-by-side preview of the rendered email and attached PDF receipt, plus a button to send a test copy to the user's own email. This gives far more confidence than staring at typed ports.
4. **Delivery visibility & recovery**
   - Recent send log (recipient, timestamp, delivered/bounced/failed status)
   - Per-invoice status and a **"Resend receipt"** action right inside each invoice's detail view.

If you want a tiny nod to "automation flow" visually without the IDE baggage, a static, non-draggable two-step card header (`Invoice marked paid` → `Email PDF receipt`) communicates the cause-and-effect in two seconds.

### Why this is the right call

- **Matches the topology:** Minimap, auto-layout, pan/zoom, and typed ports solve *spatial complexity* (branching, loops, fan-in, 15+ nodes). With one linear rule, those controls are pure noise around an empty dot grid.
- **Surfaces the real questions:** Billing users don't wonder whether port types match—they want to know *who gets emailed, what the PDF looks like, whether it actually sent, and how to resend it*. A node graph hides all four behind node drawers.
- **Way better UX fundamentals:** Native forms work on mobile, support keyboard navigation and screen readers, validate cleanly, and let someone update the receipt wording in 5 seconds.
- **Saves massive engineering & QA cost:** A canvas requires hit-testing, viewport math, graph serialization, port compatibility, undo/redo, and edge-case bugs for weeks—all to deliver a single checkbox and an email template.
- **Protects against premature abstraction:** Even if you later add 3–5 billing automations (payment-failed reminders, Slack alerts, overdue nudges), a **list of structured `When [trigger] → If [condition] → Do [action]` cards** (think Linear, Stripe, or Notion rules) still beats a freeform canvas.

### When the canvas *would* earn its keep

Only once real users are asking to build multi-branch DAGs (e.g., conditional routing across regions/amounts, parallel webhooks, retry/delay loops, or 10+ chained steps). Even then, you'll know the exact node types and real-world workflows before building it.

### How to pitch this to the founder

Lead with velocity and polish, not pushback:
> "For one rule, a canvas makes the product feel sparse and forces users to zoom/click around just to preview a receipt. A dedicated Receipt Automation screen with live PDF preview, test send, and delivery logs ships in a fraction of the time and looks sharper in demos. If customers start asking for multi-step branching workflows, we can add a rule list—or a canvas—once we have real automations to justify it."
