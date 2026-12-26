# FrostGuard handback protocol

**Core principle:** escalate on **time remaining before product is harmed**, minus the time a human needs to act. A temperature threshold alone can't tell a slow drift from a fast failure.

`slack = time to product limit − (acknowledge + travel + fix time)`

Estimate time to limit from product temperature (or a thermal-mass model), not just air temperature, and check both directions, since freezing can ruin 2–8 °C biologics. If the sensors can't be trusted, assume the worst credible estimate.

## 1. Staged escalation

| Stage | Trigger | Who is interrupted | What FrostGuard does |
|---|---|---|---|
| **0: Log** | Anomaly it can correct | Nobody | Corrects and records |
| **1: Advisory** | Recurring anomaly or lost redundancy, ample slack | Ticket or shift digest | Keeps control |
| **2: Action needed** | Confidence low, or slack shrinking | Primary on-call, push and call; 5 min to acknowledge | Keeps control within fixed limits |
| **3: Urgent** | Slack near zero, or no acknowledgment | Primary, backup and supervisor at once | Starts protective actions |
| **4: Emergency** | Harm likely before anyone can arrive | Everyone, plus on-site security and QA | Runs the fallback plan |

A fast failure should jump straight to stage 3 or 4.

**Acknowledging is not taking over.** "I saw it" silences the ringing briefly. "I have control of Bay 7" is a separate action. If there's no progress after acknowledgment, escalation resumes.

## 2. The arrival card

One phone screen, readable by someone who was asleep two minutes ago:

```
BAY 7 · WARMING · act within ~25 min
Now 6.8 °C (limit 8.0), rising 0.05 °C/min
Likely cause: evaporator iced, defrost failed (medium confidence)
Tried: forced defrost 02:14, no effect
Don't trust: probe 7B (disagrees with 7A and 7C by 2 °C)
Do first: move cooling to standby compressor  [preview] [do it]
If nobody acts by 02:50: FrostGuard starts standby, holds defrost
Control: FROSTGUARD        [TAKE CONTROL]
```

Below the fold, put trends, the event timeline, inventory at risk, the runbook and contacts.

- **State what is unknown.** "Cause unknown" beats a confident guess.
- **Make control explicit.** Show who commands each actuator. Takeover should hold current outputs rather than reset them.
- **Keep safety interlocks active in manual**, such as compressor short-cycle protection and generator transfer interlocks.
- **Time out abandoned manual control.** Warn first, then escalate. Hand back to automation only if that is safe for this fault.

## 3. Alert blindness and cold-start panic

**Alert blindness**
- Page only when a human has something to do before a deadline.
- Group by cause: a power failure hitting 14 bays is one incident, ranked by which bay runs out of time first.
- Suppress expected excursions from defrost and door openings, with a time limit so a stuck defrost still alarms.
- Never allow indefinite muting. Shelved alarms expire.
- Review every page monthly. As a starting target, keep it to a couple per on-call week. ISA-18.2 and IEC 62682 give a good framework for alarm management.

**Cold-start panic**
- Use the same card layout every time.
- Offer one recommended action, its expected effect, and how to reverse it.
- Say when to expect improvement ("temperature should fall within 10 min") and what to do if it doesn't.
- Run drills, including night-time ones. A 99% unattended system leaves people out of practice.

## 4. When nobody responds

Define a fallback **per failure mode** in advance, approved by engineering and QA. "Shut down and wait" is not a safe state for cold storage.

| Failure | Fallback |
|---|---|
| Cooling loss | Start standby capacity, postpone defrost, restrict door access |
| Bad sensor | Control from the validated redundant sensors, never a single suspect one |
| Stuck valve | Isolate that circuit if there is another cooling path |
| Power trouble | Transfer to generator, then stage compressor restarts by bay priority |
| Overcooling risk | Stop or limit cooling, with a low-temperature cutout |

Meanwhile, keep calling down the chain, reach someone physically on site, and prepare instructions for moving product to another bay.

## 5. Protect against FrostGuard itself failing

- An **independent monitor**, with its own sensors, power and communications, that can page without FrostGuard.
- A **heartbeat**, so silence raises an alarm.
- **Hardwired temperature cutouts** and sane local control if the software dies.
- A **tamper-evident record** of readings, actions and acknowledgments, for QA's product disposition decisions and whatever GxP rules apply to you.

## Test before trusting it

Inject faults: a lying sensor, a stuck valve, a dead phone network, a generator that won't start, three bays failing at once. Measure **time from page to correct first action**, not just time to acknowledge.

The inputs I'd pin down first are the real warm-up and cool-down rates for each bay (full and nearly empty) and your worst-case night response time. Every timer above depends on them, and my numbers are placeholders.
