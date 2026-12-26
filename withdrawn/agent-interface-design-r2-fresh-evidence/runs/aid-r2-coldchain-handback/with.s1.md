**Assumptions:** bays have different allowed temperature bands, engineers may be off site, and damaged product is costly or irreplaceable. The times and temperatures below are illustrative. Set real ones from thermal mapping, stability data and QA.

**The core rule:** product safety must not depend on someone noticing a screen. FrostGuard escalates early, keeps acting within fixed limits, and has a plan for silence.

## 1. Escalate on time remaining

A temperature threshold alone says little. A full bay warming slowly and a near-empty bay with a stuck door are different emergencies. Drive escalation from:

**Slack = predicted time to product limit − time to get there − time to carry out the fix**

| Stage | Trigger | Who and how | What FrostGuard does |
|---|---|---|---|
| **0: Note** | Deviation, correction working | Log and shift digest | Self-corrects |
| **1: Heads-up** | Correction slower than predicted, or one sensor disagrees | Quiet push to primary, no acknowledgment required | Compensates, states when it will reassess |
| **2: Prepare** | Slack is shrinking, or confidence is low | Push needing acknowledgment; backup told | Stages spare capacity, postpones defrost if safe |
| **3: Take over** | Human action needed, with comfortable margin left | Call primary and backup, local siren and light | Runs the pre-approved containment plan |
| **4: Emergency** | Slack nearly gone, or no owner | Call the whole chain, supervisor and QA | Goes to the no-response plan |

Stages can be skipped. A failed generator transfer goes straight to 4. **Low confidence shortens the fuse:** if FrostGuard can't tell whether the bay or the sensor is wrong, treat the bay as warming (or freezing) while it cross-checks.

A Stage 2 message:

> **Bay 7 warming: may need you by 02:40.** 6.8 °C, limit 8.0. Compressor B is running but cooling is weak. I've postponed defrost. Next update 02:20. **[I've got it] [Can't respond]**

"Can't respond" matters because it pages the backup immediately.

## 2. The arrival screen

It should answer these in order, on a phone and at the bay door:

```
BAY 7: TOO WARM, RISING            Act by 02:40 (18 min)
7.4 °C  |  allowed 2–8 °C  |  +0.3 °C per 5 min  [trend graph]

LIKELY CAUSE   Compressor B not cooling (medium confidence)
UNSURE         Probe 7-2 disagrees with 7-1 and 7-3
TRIED          01:52 raised fan speed: no effect
               02:05 postponed defrost: slowed the rise
DO NOW         1. Check suction valve V7-B
               2. If stuck, start standby compressor  [Start]
IF THAT FAILS  Move stock to Bay 9 (2–8 °C, space confirmed 02:10)
DON'T          Start a defrost on Bay 7
OTHER BAYS     13 normal
OWNER          Nobody yet                            [Take over]
```

- **Separate measured from inferred.** A confident but wrong diagnosis will send a sleepy person to the wrong valve.
- **Show failed attempts**, so they aren't repeated.
- **Make "Take over" explicit and narrow.** It gives manual control of the affected bay or subsystem. Everything else stays automatic, and FrostGuard never fights the operator's commands.
- **Keep hardware interlocks active** in manual mode.
- **Hand back deliberately.** "Bay 7 stable for 30 min. Resume automatic? [Resume] [Keep manual]". Manual mode shows a persistent reminder.

## 3. Alert blindness and cold starts

**Alert blindness**
- Page only when a person has something to do.
- Send one incident per cause, updated in place. A power dip affecting 14 bays is one page.
- Expected defrost excursions stay quiet only within a set temperature and duration envelope.
- Acknowledging stops the noise but not the clock. If the bay doesn't improve, escalate again.
- Snoozes expire. Review every false or unactionable page, and have a named person own threshold changes.

**Cold-start panic**
- Use the same screen layout for every incident, with one recommended first action.
- Make the first step safe and simple. "Close door 7" beats "diagnose the refrigeration circuit".
- Offer a 10-second spoken summary for someone driving in.
- Run drills on a simulator or an empty bay, including a wrong diagnosis and a dead sensor. People lose skills they never use.

## 4. If nobody responds

Don't wait through a long serial chain. Set each acknowledgment window from the slack, and page people in parallel when it is short.

Then FrostGuard carries out a **per-bay containment plan approved in advance by engineering and QA**:

- Start standby cooling or switch to the generator.
- Defer defrost and non-essential loads.
- Keep doors closed, using automated doors only where nobody can be trapped.
- Call the external refrigeration contractor or a staffed monitoring service.

It should **never** bypass safety interlocks, silence its own alarms, or assume colder is safer, since freezing can destroy many biologics. Moving stock stays a human job unless you have a validated system for it.

It keeps calling, records the excursion, and flags affected lots for **quality hold**. QA decides whether product is usable, not FrostGuard.

## 5. When FrostGuard is what failed

This is the gap I would close first. Add an **independent monitor** with its own sensors, battery and communication path that alarms on temperature limits and on a missing FrostGuard heartbeat. Generator transfer and core temperature protection should also work without FrostGuard.

## Before going live

Test at night with real phones: primary asleep, network down, sensor frozen at a normal value, two bays failing together, and generator not starting. Measure time to acknowledgment and time to **correct first action**.

Also check your regulatory obligations for alarm testing, audit trails and excursion records (for example GDP and computerized-system rules in your jurisdiction).

The inputs that would most change this design are **how quickly each bay reaches its limit after losing cooling** and **how quickly someone can physically get there**. If the first can be shorter than the second, you need on-site cover or more automatic redundancy, because better alerts won't close that gap.
