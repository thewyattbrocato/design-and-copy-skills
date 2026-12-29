Design a **single, structured automation settings card** (with a delivery log and test-send button)—not a node canvas.

If the portal eventually adds a few more automations, expand that into a **list of rule cards** (each opening the same linear *When → If → Then* editor). Don't even consider a graph canvas unless you genuinely hit branching, looping, multi-stage workflows that users compose themselves.

---

### What to design instead

One clean settings page centered on the rule itself:

```
┌──────────────────────────────────────────────────────────┐
│ Insurance Card Upload Alert                   [● Active] │
│ Last run: 4 min ago · Last edited by Maya, Dec 18        │
├──────────────────────────────────────────────────────────┤
│ WHEN                                                     │
│   A patient uploads an insurance card photo              │
│   [x] Wait 2 min and combine front + back into one email │
│                                                          │
│ THEN  (Email the front desk)                             │
│   To:      [ frontdesk@clinic.org × ] [ + Add recipient ]│
│   Subject: New insurance card ready for review           │
│   Body:    A patient uploaded a new insurance card.      │
│            Review it in the staff portal: {{review_link}}│
│            (No patient info or card image is emailed.)   │
│                                                          │
│   [ Send test email ]     [ Discard ]  [ Save changes ]  │
├──────────────────────────────────────────────────────────┤
│ RECENT DELIVERIES                                        │
│   Today 9:14 AM  → frontdesk@clinic.org      ✓ Sent      │
│   Today 8:42 AM  → frontdesk@clinic.org      ✗ Failed    │
│                                              [ Retry ]   │
└──────────────────────────────────────────────────────────┘
```

Put your design craft into the details a clinic actually depends on:

- **Deduplication / batching:** Patients almost always upload front and back photos separately. Combining uploads within a short window prevents double-emailing the desk.
- **Healthcare-safe messaging:** Make the email preview explicit that **no PHI or card image is attached**—just an auth-gated deep link to the portal review screen (plus a note on link/session behavior).
- **Confidence tools:** A **Send test email** button, clear recipient validation (supporting shared inboxes or staff roles), and a visible **Paused / Active** status badge.
- **Operational reliability:** A compact **Recent deliveries** log (sent, bounced/failed, manual retry), fallback alerting if delivery fails, and a **last-edited-by / audit trail** for when emails stop arriving after someone updates the address.
- **Growth seam:** If they add location routing later (e.g., *Main St* vs. *Westside*), add a simple `If location is…` dropdown row—still linear and scannable.

---

### Why *not* the infinite-canvas node studio

1. **Absurd signal-to-noise ratio.** A dot grid, pan/zoom HUD, minimap, Bézier wires, typed ports, and auto-layout exist to manage spatial complexity across dozens of nodes and branches. For a single `Trigger → Email` edge, that entire UI is two boxes floating in empty space—an interactive minimap for two nodes actually makes the product feel unfinished rather than "sleek."
2. **Wrong mental model for clinic ops.** Operations leads think in policies (*"when X happens, notify Y"*), not dataflow graphs and typed sockets. Turning a 10-second task like swapping a shared inbox email into panning, clicking ports, and dragging wires adds friction with zero payoff.
3. **Introduces failure modes that forms eliminate.** Freeform canvases make invalid states easy to create: disconnected nodes, dangling wires, accidental deletions, or nodes panned off-screen. A constrained form makes the workflow valid by construction.
4. **Hurts accessibility, mobile use, and compliance.** Canvases are notoriously painful for keyboard users, screen readers, tablets, and quick visual audits. A flat card is responsive, accessible out of the box, and trivially readable during a compliance or HIPAA review.
5. **High build & maintenance cost for zero current value.** Pan/zoom physics, hit testing, Bézier routing, auto-layout, serialization, undo/redo, and minimap sync can easily consume weeks of engineering time and create ongoing UI bugs—budget far better spent on delivery reliability, deduping, retries, and audit logging.

---

### How to align with the ops lead

People usually ask for a node studio because they've seen Zapier/n8n demos and want two legitimate things: **clarity** (seeing at a glance what the system does) and **future flexibility**.

- Show the card mockup and frame it as **faster to use, impossible to miswire, and built for real clinic edge cases** (front/back batching, test sends, failed-email visibility, HIPAA-safe links).
- Offer an explicit **threshold for revisiting** a visual canvas:
  1. **1 rule (now):** Single settings card + delivery log.
  2. **2–10 simple rules:** A table/list of rule cards with linear *When → If → Then* drawers (handles multiple triggers, clinic-location routing, and escalation timers cleanly).
  3. **Complex user-authored branching/loops/state machines:** *Then* consider a canvas editor.
- Ask two quick discovery questions to make sure no hidden complexity was left out:
  - Do different clinic locations, payers, or card types need to route to different recipients?
  - Should anything happen if a card sits unreviewed (e.g., a reminder/escalation after 24 hours)?

Even if the answer to both is yes, a **routing table** and an **"If still unreviewed after X hours" row** inside the card will still beat an infinite canvas by a wide margin.
