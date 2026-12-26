**Assumptions:** on-call engineers may be asleep and need travel time, a temperature excursion can destroy product, and each bay has its own limits set by QA from product stability data. All timings below are starting values to test on your site.

The core rule is to **escalate on time remaining, not temperature alone.** For each bay, keep a conservative estimate of:

`margin = time until product limit − (time to wake + travel + fix)`

A slow drift with six hours left can wait. A smaller one with 40 minutes left and a 30-minute drive cannot.

## 1. Staged escalation

| Stage | Trigger (starting value) | Who hears, and how | FrostGuard does |
|---|---|---|---|
| **0 Log** | Self-corrected, ample margin | Daily digest | Corrects and records |
| **1 Heads-up** | Correction isn't working, or redundancy is lost (one sensor or compressor down) | Silent push to primary | Compensates and states the next update time |
| **2 Act soon** | Margin under 2× response time, or cause unknown | Audible page; acknowledge within 10 min | Defers defrost, stages spare capacity |
| **3 Take over** | Margin near 1× response time, or a control fault it can't bound | Phone call to primary and secondary together | Holds the safest known state |
| **4 Emergency** | Limit will be crossed before the primary can arrive, or has been | Everyone, including supervisor and QA | Runs the pre-approved emergency plan |

Stages can be skipped: a sudden failure goes straight to 3 or 4. De-escalation needs a sustained recovery, so a bay hovering at a threshold doesn't page repeatedly.

Every message carries the bay, the trend, the deadline, the action taken and the next step:

> **Bay 7, act by 02:50.** 6.1 °C and rising; limit 8 °C, expected about 03:25. Compressor B is running but not pulling down. Defrost deferred. Acknowledge, or Sam is called at 02:20.

**Acknowledging is not resolving.** It stops the ringing, then asks for an ETA. If no one badges in by then, or the bay worsens, escalation resumes.

## 2. The arrival screen

Show it at the bay door and on the phone, readable without scrolling:

```
BAY 7 · TAKE ACTION · about 22 min to 8 °C (estimate)
Product probe 6.8 °C ↑   Air 7.4 °C ↑   Limit 2–8 °C

LIKELY CAUSE (medium confidence): liquid line valve stuck partly closed
DO FIRST: open manual bypass V-7B. Expect air temp to fall within 5 min.
IF NOT: move product to Bay 9 (space confirmed 02:31)

ALREADY TRIED: defrost cancelled 01:58 · compressor B started 02:04
DO NOT: restart compressor A (tripped on high pressure)
CONTROL: FrostGuard (auto)          [Take manual control of Bay 7]
```

- **Separate fact from inference.** Label the diagnosis with its confidence, and show which sensors disagree.
- **Show a short timeline** with the temperature trend, one tap away from the full log.
- **Transfer control narrowly**, by bay or subsystem. Taking over must not reset setpoints or stop running equipment.
- **Keep protections on in manual**: compressor anti-short-cycle, pressure cutouts and generator transfer interlocks.
- **Keep helping.** It continues monitoring, updates the countdown and says whether the action worked.
- **Return control only by consent.** A forgotten manual mode should page like any other fault.

## 3. Alert blindness and cold-start panic

**Fewer, better pages**
- Every page needs a distinct action. If there's nothing to do, it goes in the digest.
- Use deadbands and persistence delays to filter door openings and normal defrost rises. Defrost suppression must expire and never hide a limit breach.
- Group by root cause. A power failure is one incident affecting 14 bays, not 14 pages.
- Review nuisance alarms weekly. Muting one needs an owner and an expiry date. ISA-18.2 is the established alarm-management standard to borrow from.

**Less panic**
- Use the same screen layout for every incident, with one primary action.
- Print that action's equipment tag on the physical valve or panel.
- Run short drills on real layouts, clearly marked as drills, including some at night. Automation erodes the skills people need when it fails.
- Give every on-call engineer a "get backup" button that carries no penalty.

## 4. If nobody responds

Don't wait for one timeout before trying the next person. Call primary, then secondary at 5 minutes, then supervisor and a staffed 24/7 monitoring service at 10, compressing this when margin is short.

Meanwhile FrostGuard may take only actions that engineering and QA approved in advance for that fault:
- Start standby refrigeration or switch to backup power.
- Cancel defrost and enforce closed doors where safe.
- Isolate a faulty sensor and control from validated redundant ones. If it can't tell which reading is right, assume the worse one, while guarding against freezing the product.
- Activate any installed passive or emergency cooling, subject to gas and occupancy interlocks.

It should never override safety cutouts, keep cycling a tripped compressor or silence its own alarm. Life-safety alarms such as refrigerant or CO₂ leaks take priority over saving product.

If the limit is crossed, record the duration and peak, flag affected lots for **QA hold** and keep escalating. QA decides disposition; FrostGuard never declares product safe.

## 5. Don't let FrostGuard be the only safeguard

It can crash, lose network or be confidently wrong. You need independent high and low temperature alarms with their own sensors, power and dialer, plus a heartbeat monitor that pages when FrostGuard goes quiet. Equipment should fall back to a defined safe state through local controls.

**Test before trusting it:** inject a stuck valve, lying sensor, power loss, dead network and unanswered phone. Measure time to acknowledge, arrive and take the correct action. If the worst-case response is longer than a bay can hold, better alerts won't fix that; you need on-site cover, more thermal buffer or automatic backup cooling.
