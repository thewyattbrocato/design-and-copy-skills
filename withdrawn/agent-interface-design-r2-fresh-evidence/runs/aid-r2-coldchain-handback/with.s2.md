**Assumptions:** bays hold product with fixed temperature limits (I use 2–8 °C as the example), excursions need QA review, and at least two people can be on call. All timings and readings below are placeholders to replace with values from your thermal mapping and drills.

**The promise:** *While you're away, FrostGuard will correct within approved limits and call you while there is still time to act. It will never silence an alarm, change a product limit, or decide whether product is usable.*

## 1. Escalate on time remaining

A full bay with a slow drift and a near-empty bay with an open door can show the same temperature and have very different urgency. For each incident, compute:

**margin = predicted time to limit − (time to respond + time to fix)**

Use the pessimistic end of the prediction. If the sensors can't support one, assume the worst plausible case.

| Stage | Trigger (starting point) | Who hears, and how | Example message |
|---|---|---|---|
| 0: Self-correcting | Drift, large margin | Log only | None |
| 1: Heads-up | Correction not working as predicted | Quiet push to primary | "Bay 7 warming, compensating. Next update in 15 min. No action yet." |
| 2: Get ready | Margin under ~30 min | Audible alert, acknowledgment required | "Bay 7 still warming. You may need to act by 03:10." |
| 3: Take over | Margin under ~15 min, or low confidence in what's happening | Repeated phone call, primary and secondary | "Take over Bay 7 now. Limit expected 03:25. Check evaporator fan 2." |
| 4: Excursion | Limit crossed | All on-call, supervisor, QA | "Bay 7 above 8 °C since 03:25. Product on hold pending QA." |

Sudden failures skip straight to stage 3 or 4. Stages step down only after readings stay recovered for a set period, so an alarm doesn't flap.

## 2. What the operator sees on arrival

One screen, opened directly from the alert, readable half-awake:

```
BAY 7 · TAKE OVER                        18 min to 8 °C (estimate)
Air 6.9 °C rising · Product probe 5.8 °C · Limits 2–8 °C

DO FIRST: Go to Bay 7, check evaporator fan 2 (no airflow reading)
IF NOT FIXABLE: Move priority lots to Bay 9 (space confirmed 02:50)

Tried: compressor 2 started 02:41 (no effect); defrost postponed 02:44
Unsure: sensor 7B disagrees with 7A by 1.4 °C. Using the warmer one.
FrostGuard still controls: other 13 bays, compressors in Bay 7
Owner: you (primary) · Next: R. Okafor at 02:58
[I'm handling it]   [I can't, escalate]   [Trend and full log]
```

The order matters: deadline, action, then evidence. "Unsure" is essential, because an operator who trusts a bad sensor can make things worse.

**Make takeover safe:**
- **Separate "seen" from "in control."** Acknowledging stops the ringing for a few minutes. It doesn't stop the escalation clock unless readings improve or the person takes control.
- **Transfer only what's needed**, such as one valve or one bay. Keep current setpoints so nothing jumps.
- **Keep interlocks active in manual**, including freeze protection, compressor restart delays and generator transfer isolation.
- **Show physical hazards first.** A refrigerant or gas alarm replaces the action line with "Do not enter."
- **Return control deliberately.** "Bay 7 stable for 20 min. Resume automatic control? [Resume] [Keep manual]." Remind anyone who leaves it in manual.

## 3. Alert blindness and cold-start panic

- **One cause, one incident.** A power failure affecting 14 bays is one call with a ranked bay list.
- **Suppress the expected.** A scheduled defrost rise is silent unless it deviates from its predicted curve.
- **Reserve the wake-up sound** for stages 3 and 4.
- **Treat noise as a defect.** Review every page that needed no action, and fix its cause or threshold. Don't let operators mute safety alarms permanently; maintenance suppressions should expire.
- **Rehearse.** Run drills on the real screen, clearly marked as drills, including a bad sensor and a failed transfer. Put each first action on a printed card at the bay too.
- **Hand over shifts explicitly**, listing open drifts, manual overrides and disabled equipment.

## 4. If nobody responds

Escalate on a fixed clock: primary, then secondary after about 3 minutes, then supervisor and a staffed 24/7 monitoring service. When margin is short, call them all at once.

Meanwhile FrostGuard takes **pre-approved, validated actions** only:
- Start standby compressors.
- Defer defrosts within their equipment limit.
- Start and transfer to the generator if mains power fails.
- Sound local alarms and keep doors closed where it controls them.

**Don't make "maximum cooling" the fallback.** Freezing can destroy biologics, and a falsely warm sensor could drive a healthy bay below 2 °C. If sensors disagree, hold a known-good cycle, rely on independent probes and keep escalating.

Moving product stays a human job. FrostGuard records the excursion, marks affected lots as held and preserves the data for QA.

## 5. Cover FrostGuard's own failure

The plan above fails if the controller, network or paging service dies quietly. You need:
- **Independent high and low temperature alarms** with their own sensors, power and communication path.
- **An external heartbeat** that pages a human when FrostGuard goes silent.
- **Hardware protection** for freeze cutout and power transfer that works without the software.
- **Scheduled end-to-end tests** proving a real phone rings.

## Answer these before building

1. **How fast does your worst bay reach a limit after total cooling loss?** If that's shorter than the time to get someone on site, escalation can't protect it. You need staff on site or more redundancy.
2. **Which fallback actions will engineering and QA approve?** This also determines your validation and audit-record obligations, so involve QA early.
