Design a **single settings card with an on/off toggle, a plain-English `When → Then` rule summary, a live receipt preview, and a delivery log**—not a node canvas.

### Why the node builder hurts the product

Every widget in that request exists to solve **spatial navigation and graph complexity**. A single trigger and a single action is a 2-node, 1-edge graph—there is zero topology to manage:

| Requested feature | Problem it solves | Reality for 1 automation |
|---|---|---|
| Infinite canvas + dot grid | Placing dozens of freeform nodes | Two boxes floating in empty space; looks unfinished, not sleek |
| Pan/zoom HUD + minimap | Finding your way around a large graph | Nothing is ever off-screen |
| Bézier connector wires | Disambiguating crossing edges | There is one straight line |
| Typed ports | Preventing invalid data-type wiring | There is only one valid connection |
| Auto-layout button | Untangling messy user layouts | Zero degrees of freedom—it's always `A → B` |

Beyond wasted engineering time (hit-testing, viewport math, cycle detection, layout algorithms, keyboard accessibility, mobile breakage), it **actively hurts billing users**:
- **Wrong mental model.** A billing admin wants to answer three questions in 3 seconds: *Is it on? What triggers it? What does the customer receive?* A node graph turns a checkbox into a diagram-reading task.
- **Dangerous failure modes.** An editable graph implies the user can disconnect the wire, delete a node, or wonder where the rest of the node palette is.
- **Weak trust signal.** Receipts are table stakes. Making customers "wire up" their own receipt email makes the product feel DIY instead of finished.

---

### What to design instead

Put it under **Settings → Billing & Receipts** (not a top-level "Automations" tab that draws attention to having only one item):

1. **Header + toggle**
   - Title (`Automatic payment receipts`), status badge, and an on/off switch.
   - One crisp, read-only horizontal/vertical flow strip:  
     `When a monthly invoice is marked paid` → `Email the customer a PDF receipt`  
     *(This gives the founder a tiny nod to the visual "flow" concept with zero canvas chrome.)*
2. **Configuration that actually matters for billing**
   - **Sender & template:** From / Reply-To, subject line, body copy with variable tokens (e.g., `{{invoice_number}}`, `{{amount_paid}}`).
   - **Recipients:** Customer billing email (default) + optional BCC to the internal finance inbox.
   - **Edge cases:** Clear checkbox toggles for whatever your billing logic actually supports (e.g., skip `$0` invoices, attach PDF vs. link only).
3. **Live side-by-side preview + "Send test receipt"**
   - Show the rendered email and PDF receipt (logo, tax/VAT ID, line items, "PAID" stamp) updating live as settings change.
   - In a founder demo, a polished live receipt preview converts far better than a blank grid with two boxes on it.
4. **Recent activity / delivery log**
   - Last 10 sent receipts with recipient, timestamp, status (`Delivered`, `Bounced`, `Failed`), and a one-click **Resend** button. That solves the real support ticket (*"A customer says they never got their receipt"*).

---

### How to pitch it to the founder (and when to revisit)

Founders usually ask for a node canvas for one of two reasons: **visual polish in demos**, or **future-proofing for a bigger automation engine**. Reframe the choice around staged investment:

- **Now (1 automation):** Toggle card + live receipt preview + delivery log. Ships in days, nails accessibility and mobile, and makes the app feel buttoned-up.
- **At 3–10 automations** (e.g., dunning retries, overdue reminders, annual renewal notices): A list of toggleable rule cards, opening into a **structured vertical step list** (like Slack Workflow Builder or Zapier's linear editor)—still no pan/zoom, minimap, or freeform coordinates. Even most branching flows are clearer as an auto-stacked vertical tree than an infinite canvas.
- **When an infinite canvas actually pays off:** Customers regularly author **custom, non-linear workflows from scratch** with 10+ steps, fan-out/fan-in branches, or reusable sub-flows—*and* workflow authoring is a core differentiator you plan to maintain long-term.

*(If you want to push back visually, put two quick wireframes side by side—the 2-node grid vs. the receipt card with live PDF preview—and ask which one they'd rather show a buyer in a 20-second demo.)*
