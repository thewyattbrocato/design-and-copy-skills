# FrostGuard handback protocol

The organizing idea is to **escalate on time remaining, not temperature alone**. For each bay, continuously estimate:

**Margin = time until product leaves its safe range − time for a human to respond and fix it**

A bay warming slowly with six hours of thermal mass is a different event from a near-empty bay with 25 minutes, even at the same air temperature. When the estimate is uncertain, use the pessimistic end. Cover both directions, since freezing can ruin 2–8 °C biologics.

## 1. Staged escalation

| Stage | Trigger (illustrative) | Who and how | FrostGuard does | If unacknowledged |
|---|---|---|---|---|
| **0: Log** | Self-corrected anomaly | Daily digest | Corrects and records | Nothing |
| **1: Advisory** | Recurring anomaly or degraded redundancy, ample margin | Ticket or quiet push | Keeps control | Review next shift |
| **2: Assist needed** | Low confidence, or margin under ~2 h | Page primary | Holds conservative control | Page secondary after 10 min |
| **3: Take over** | Margin under ~45 min, or control is unreliable | Loud call to primary and secondary | Starts pre-approved protective actions | Widen after 5 min |
| **4: Emergency** | Margin nearly gone, or no responder | Everyone on the tree, site security, QA, external monitoring service | Runs the fallback plan | Keeps calling |

- **Skip stages when physics demands it.** A failed generator transfer goes straight to 3.
- **Acknowledging is not owning.** "Seen" pauses redials briefly. "I have it" assigns an owner. If conditions keep worsening with no action, escalate again.
- **De-escalate with hysteresis**, so a value hovering at a limit doesn't page repeatedly.

## 2. What the operator sees on arrival

The first screen should fit on a phone and be readable in about ten seconds:

```
BAY 9 · TAKE OVER · ~35 min to product limit (range 25–50)
PROBLEM   Air 7.1 °C and rising. Product probe 5.4 °C. Limit 8 °C.
LIKELY    Liquid-line valve stuck closed (medium confidence)
DOUBT     Valve reports OPEN but suction pressure disagrees
TRIED     02:11 cycled valve, no change · 02:14 delayed defrost
NOW       FrostGuard controls compressors. Valve needs a human.
DO FIRST  Check valve at panel 9B
DO NOT    Start defrost on Bay 9
IF NO ACTION  At 02:35, staff will be called to move product to Bay 11
```

One tap deeper: trends with control actions overlaid, sensor disagreements, door events, power status, affected lots, spare capacity and the runbook.

Separate **measured** from **inferred**. A confident wrong diagnosis is more dangerous than "cause unknown."

### The transfer of control

- Show one unambiguous owner per subsystem: FrostGuard, a named person, or local hardware.
- Let the engineer take just the valve or just Bay 9, leaving the rest automated.
- Make the switch bumpless: nothing changes state merely because control changed hands.
- Keep hard interlocks (compressor short-cycle protection, generator transfer safeguards) active in manual.
- Require handing control back explicitly, and remind the owner if they haven't.

## 3. Avoiding alert blindness

- **Page only when a human must act.** Everything else is a log or ticket.
- **Group by cause.** A power dip affecting 14 bays is one incident, ranked by margin.
- **Suppress expected behavior**, such as a normal defrost temperature rise, but only within a bounded time and temperature envelope.
- **Never let a mute be permanent.** Every shelved alarm has an owner and expiry.
- **Review weekly.** Any page that needed no action gets fixed. ISA-18.2 is a good reference for alarm rationalization and load.

## 4. Avoiding cold-start panic

- Give each stage a distinct sound, and open the alert directly to the incident.
- Lead with time remaining and one first action. A half-asleep person shouldn't have to diagnose from raw graphs.
- Offer a **"stabilize" button** that runs a validated, reversible holding action and shows how much time it should buy.
- Put the same summary on the bay's local panel.
- Drill monthly, including at night, and rehearse manual control so skills don't decay.
- Protect the engineer too: lone-worker check-in before entering a bay, and gas alarms (refrigerant, CO₂, generator exhaust) that override product-saving instructions.

## 5. When nobody responds

Silence should never leave the system waiting. For each bay and fault type, engineering and QA should agree in advance on what FrostGuard may do alone:

1. Use standby refrigeration and postpone defrosts.
2. Switch to backup power through the normal interlocked sequence.
3. Shed non-critical loads and prioritize bays by margin and product criticality.
4. Fall back to simple local thermostat control if sensors or software are suspect.
5. Dispatch people to move product or add dry ice where validated. FrostGuard shouldn't assume this happens until someone confirms.

"Safe state" depends on the fault. Shutting everything off is not safe here, and running flat out can freeze product.

Keep calling throughout. Afterward, quarantine affected lots and give QA the temperature and duration record. FrostGuard should not decide whether product is usable.

## 6. Don't depend on FrostGuard to report its own failure

Add independent temperature alarms with their own battery, sensors and cellular path, plus an off-site heartbeat monitor that pages if FrostGuard goes quiet. Test the full paging chain regularly.

## How to prove it works

Inject faults in drills: a lying sensor, a stuck valve, a failed generator start, a dead network, an unreachable primary. Measure time to acknowledge, time to correct first action, and margin left at resolution. The thresholds above are placeholders until you've measured each bay's warm-up curve (at different fill levels) and your real night-time travel times.
