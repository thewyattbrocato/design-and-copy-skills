# FrostGuard handback-to-human protocol

**The core rule: FrostGuard never drops control just because it has asked for help.** It keeps running the safest strategy it has until a named person explicitly takes over a specific bay or subsystem.

## 1. Escalate on time remaining, not temperature alone

A bay at 6 °C and climbing fast can be more urgent than one stable at 7.8 °C. For each bay, continuously estimate:

**Slack = time until product limit − (time to acknowledge + reach the bay + fix)**

Use the pessimistic end of the estimate. Include door state, thermal load, fill level and the product's cumulative excursion allowance.

| Stage | Trigger (illustrative) | Who and how | FrostGuard does |
|---|---|---|---|
| **0: Watch** | Anomaly, self-correction working | Log and shift digest | Corrects, sets a deadline for recovery |
| **1: Advisory** | Recovery missed, slack over 60 min, or redundancy lost | Quiet notification, no wake-up | Continues, shows the trend |
| **2: Action required** | Slack 20–60 min, or low confidence in a critical sensor or valve | Page primary, repeating, ack within 5 min | Holds the safest strategy, stops optimizing (e.g. defers defrost) |
| **3: Critical** | Slack under 20 min, or no ack | Phone primary, backup and supervisor together | Starts pre-approved protective actions |
| **4: Unattended emergency** | Nobody has taken over and a limit is imminent | Entire call tree, site security, QA, local horns | Runs the fallback plan (section 4) |

Stages can be skipped. A generator that fails to start during an outage goes straight to 3.

**Acknowledge is not takeover.** "I've seen it" pauses repeat pages briefly. If there's no takeover, arrival or visible recovery by a deadline, escalation resumes.

## 2. What the operator sees on arrival

One screen, the same layout every time, also readable on a phone:

> **BAY 9: TOO WARM. About 22 min to limit (range 17–30)**
> 6.9 °C, rising 0.05 °C/min, limit 8 °C
> **Likely cause:** expansion valve stuck (medium confidence)
> **Tried:** cycled valve ×2, started lag compressor. No effect.
> **Don't trust:** probe 9B (flatlined 02:14). Reading from 9A and 9C.
> **Do first:** check valve V-9 at the north wall
> **Don't:** start a defrost
> **You control:** nothing yet. **[Take over Bay 9 valves]**
> **Other bays:** 13 normal, generator ready

Behind it, one tap away: a trend graph with events marked, raw sensor values, product contents and excursion budget, and the runbook.

For safe takeover:

- **Transfer the narrowest scope possible.** Taking Bay 9's valve shouldn't disable generator switchover or the other 13 bays.
- **Make authority unmistakable:** "AUTO", "YOU" or "AUTO, holding for you" for each subsystem.
- **Preserve state.** Takeover must not reset setpoints or restart compressors. Short-cycle protection and other equipment interlocks stay active.
- **Separate facts from guesses.** A confident wrong diagnosis sends a sleepy engineer to the wrong valve.
- **Define the return.** FrostGuard resumes only on explicit handback, after showing what it will change. A forgotten manual mode should raise its own alert.

## 3. Alert blindness and cold starts

**To limit blindness:**

- A page must require a human action. Otherwise it belongs in the digest.
- Group by root cause, so a power dip is one incident rather than 14 pages.
- Use hysteresis and persistence timers to stop chatter, but never let them delay a fast excursion.
- Allow snoozing only with a reason and an expiry, and break the snooze if things worsen.
- Set an alarm budget, such as fewer than two overnight pages per engineer per week, and review every page. ISA-18.2 and IEC 62682 give a good framework for this.

**To limit panic:**

- Lead with time remaining and one first action, preferably safe and reversible.
- Use distinct sounds for stages 2 and 3, and plain names that match the labels on the equipment.
- Run monthly drills, including a 3 a.m. one, and measure time to correct first action rather than time to acknowledge.
- Offer a "get me help" button that conferences in the backup.

## 4. When nobody responds

Decide these actions **in advance**, per bay and per product, signed off by engineering and QA:

1. Switch to redundant equipment: lag compressor, backup circuit or generator.
2. Shed nonessential load, inhibit defrost, and close automated doors only if it's verified that nobody is inside.
3. Fall back to simple, conservative thermostatic control if FrostGuard's model or sensors are suspect.
4. Prioritize bays by product value, replaceability and remaining stability budget when power or capacity is short.
5. Keep calling, and dispatch whoever can physically attend, such as security or a refrigeration contractor, with instructions written for them.

**"Maximum cooling" is not a safe default**, because many biologics are ruined by freezing. Every fallback needs a low-temperature cutoff as well as a high one.

FrostGuard should never override safety interlocks, silently widen limits, or clear its own alarm because a suspect sensor now reads normal. Product disposition after an excursion belongs to QA.

## 5. Plan for FrostGuard itself failing

The worst case is silence. You need:

- **An independent temperature monitor** with its own sensors, power and communications, covering both high and low limits.
- **An external heartbeat** that pages if FrostGuard stops reporting.
- **Two notification paths** (e.g. network and cellular), tested automatically.
- **Local hardware behavior** that stays safe if the controller dies.
- **A tamper-evident timeline** of readings, actions, pages and takeovers, for QA and regulators.

## Before setting the numbers

The thresholds above are placeholders. Replace them using measured warm-up and cool-down curves for each bay (full and nearly empty), realistic overnight travel times, and each product's stability data. If worst-case time to limit is shorter than worst-case response time, better alerts won't solve it. That bay needs more redundancy, more thermal buffer or on-site cover.
