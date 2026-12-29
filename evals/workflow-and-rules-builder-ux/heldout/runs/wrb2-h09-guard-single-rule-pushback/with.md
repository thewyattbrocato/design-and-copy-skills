Design a **plain settings card (form + toggle)**—not an infinite-canvas node studio.

### Why a node canvas is the wrong fit

Your automation has a **1-trigger → 1-action** topology (*when a patient uploads an insurance card photo, email the front desk a review link*) with no branches, merges, loops, or multi-step sequencing. Every requested canvas feature solves a navigation or wiring problem that doesn't exist here:

- **Dot grid, zoom/pan HUD, and minimap** exist to navigate sprawling multi-screen graphs; on two items they just add dead chrome and visual noise.
- **Bézier wires, typed ports, and auto-layout** prevent routing chaos and type mismatches across many connected nodes; here the trigger and action are fixed, so freeform dragging and wiring only create extra ways for staff to disconnect or misalign a working notification.
- **Maintenance and usability cost:** clinic staff checking *"is the alert on and who gets it?"* are slowed down by spatial canvas controls that take far longer to scan and operate (especially via keyboard or on smaller screens) than a focused form.

### What to design instead

A single, calm **Insurance Card Upload Notification** card containing:

- **Status header:** a clear toggle with explicit text + icon (`Active` / `Paused`—never color alone).
- **Fixed trigger description:** plain-language read-only line (*When a patient uploads an insurance card photo*).
- **Action configuration fields:**
  - Front-desk recipient email address(es) (with inline format/missing-field validation)
  - Optional editable subject line and short email body preview showing where the review link sits
- **Safe test & save actions:**
  - A **`Send test email`** action (clearly marked as a sample/dry-run payload) so staff can verify delivery without waiting for a real upload
  - A **pressable `Save` button** (never silently disabled) that routes directly to inline errors if a required field is blank or malformed

### When to move up a tier

Rather than building for hypothetical complexity now, let actual workflow topology drive the editor surface:

| Surface | Fits when the automation becomes... | Leave out |
| --- | --- | --- |
| **Plain settings form / toggle** *(build now)* | One fixed trigger producing one fixed action. | Step cards, `+` insert chains, dot grid, zoom/pan HUD, minimap, ports, auto-layout. |
| **Vertical linear step list** | Strictly sequential—e.g., *upload → filter → send email → wait → send reminder*, or a second ordered action. | Freeform x/y dragging, pan/zoom HUD, minimap, Bézier wires, typed ports. |
| **Nested conditional rule tree** *(embeds inside a filter step or stands alone)* | Boolean matching/eligibility logic using `Match ALL` / `Match ANY` groups (e.g., routing rules by plan type, visit type, or card completeness). | Action nodes, execution edges, pan/zoom canvas. |
| **2D node-based canvas** | Parallel fan-out/fan-in (e.g., OCR check + payer lookup merging into one review step), 3+-way `Switch` routers, retry/iteration loops, or explicit per-step `On error` / fallback branches. | Giant multi-field forms inside node cards; blocking configuration modals. |

*(And if a canvas is ever adopted later and saved flows stay mostly 2–6 straight steps with no merges or loops, demote the default view back to a linear list.)*

### Framing this with the operations lead

Acknowledge the desire for something sleek and trustworthy, and deliver that polish through typography, instant inline feedback, a crisp email preview, and a one-click test send—while sharing the table above as the concrete roadmap for when the product will genuinely earn a step builder or node canvas.
