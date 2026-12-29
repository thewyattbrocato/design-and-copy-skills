Design a **plain settings form with an enable/pause toggle**—not an infinite-canvas node builder.

An automation UI should match the **branching topology** of the rule, not visual flair. *"When a monthly invoice is marked paid, email the customer a PDF receipt"* is a fixed 1-trigger, 1-action rule with no ordering choices, branches, merges, or loops. Turning two fixed steps into a spatial graph makes a 15-second billing setting slower to scan, harder to maintain on small screens, and full of dead chrome.

### Why each requested canvas feature fails here

- **Dot grid & pan/zoom HUD:** There is nothing to pan or zoom; two items always fit on screen.
- **Interactive minimap:** A minimap only earns space once a graph spills past one viewport (roughly 7–10+ branching nodes). Here it just echoes two rectangles.
- **Bézier wires & typed ports:** A single hardwired relationship cannot be rewired, disconnected usefully, or mis-typed—so ports invite accidental disconnects and false complexity.
- **Auto-layout button:** Two fixed items already have one optimal layout; a cleanup button solves a problem the interface itself would create.

### What to actually design

Put the visual craft into a calm, high-polish receipt configuration screen—where billing admins actually feel quality:

1. **Header & explicit state toggle:** Automation name, a quiet `Saved` / `Unsaved changes` label, and an `Active` / `Paused` toggle paired with icon + text (never a green/gray dot alone).
2. **One-line rule summary card:** Plain-English framing right at the top: **When** a monthly invoice is marked paid → **Email** the customer a PDF receipt.
3. **Inline configuration form (no canvas cards, drawers, or blocking modals):**
   - **Trigger scope:** Locked/read-only summary (`Monthly invoices · Status: Paid`) so users understand exactly when it fires without hunting inside a node.
   - **Sender & recipients:** From address, Reply-To, default `Customer billing email`, and optional CC/BCC input.
   - **Email & PDF controls:** Subject line, body editor, clickable variable chips (e.g., `{{invoice.number}}` · *sample: `INV-1042`*, `{{invoice.amount_paid}}` · *sample: `$49.00`*), and a toggle to attach the PDF receipt.
   - **Live preview pane:** A side-by-side preview rendering the email and PDF thumbnail from a sample invoice—this gives the founder the "sleek" showcase feel while actually helping users verify output.
4. **Dry-run test action:** A `Send test receipt` / `Preview with sample invoice` control clearly tagged `Dry-run · Sample data` so admins can inspect formatting without emailing a real customer.
5. **Actionable validation:** Keep `Save` / `Enable` pressable rather than silently disabling it; if a required field is blank or an email address is invalid, clicking focuses the offending input and shows inline plain-language error text (never a fleeting toast).

### When to move up a tier

| Tier | UI surface | Exact topology change that justifies it |
| --- | --- | --- |
| **Current** | Plain settings form + toggle | Single trigger → single fixed action (no extra steps or gates). |
| **Next** | Vertical linear step list (`Trigger → Filter → Actions → Delay` with `+` insert buttons and a right-side inspector; still no dot grid, zoom, wires, or minimap) | The rule gains a second ordered action (e.g., also log to accounting or Slack), a delay, a conditional skip, or a filter gate. If the filter needs compound `ALL`/`ANY` criteria, embed a **nested conditional rule tree** inside that filter's inspector rather than adding graph nodes. |
| **Later** | 2D node canvas (dot grid, zoom HUD, typed ports, Bézier wires, auto-layout; minimap only once flows overflow one screen or reach ~7–10 branching nodes) | Authors need parallel fan-out/fan-in that merges back together, 3+-way routers/switches, retry or iteration loops, explicit per-step `On error`/fallback branches, or free spatial grouping. |

If you ever do build the node canvas later and find most saved billing flows stay at 2–6 straight steps with no merges or loops, demote the default view back to the linear list.
