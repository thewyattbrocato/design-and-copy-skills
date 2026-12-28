# Variation matrices and iteration

Load this when designing an A/B creative test matrix, writing paired copy-plus-visual briefs for static ads, or iterating ad copy from supplied performance metrics. Every example below is invented.

## Paired copy + visual briefs (static and carousel ads)

A static feed ad has two jobs: the **visual + on-image headline** stops the thumb and identifies the buyer/problem; the **primary text + feed headline** supplies the proof, offer, and next step.

- **Avoid double-echoing:** Do not print `"Save 4 hours on weekly payroll"` on the image AND start primary text with `"Save 4 hours on weekly payroll."` Pair a visual/headline contrast with primary text that explains *how* or gives the offer.
- **Keep on-image text scannable:** 4–8 words max on the visual, legible at mobile thumbnail width, with one focal subject.
- **Brief format:** State (1) Visual concept / focal cue, (2) On-image text, (3) Primary text (hook inside ~125 chars), (4) Feed headline (~27 chars Meta / ~60 chars LinkedIn), and (5) CTA button label.

## Locked-variable variation matrices

Testing works only when one dimension moves at a time. Never swap hook, offer, format, and CTA in the same variant pair.

| Test ID | Dimension varied | What stays locked | Variant A (Control / Arm 1) | Variant B (Arm 2) | Hypothesis & primary metric |
|---|---|---|---|---|---|
| `T1` | **Opening angle** | Visual, offer ($0 setup), feed headline, CTA | Pain-first hook: *"Still chasing timesheets every Friday?"* | Outcome-first hook: *"Run crew payroll in 8 minutes from your phone."* | Outcome-first reduces bounce and lowers **cost per qualified demo** vs. pain-first. |
| `T2` | **Visual proof** | Winning primary text, headline, CTA | Product UI close-up | 2-step time comparison graphic (Friday manual vs. 1-tap) | Concrete time comparison lifts **hook rate & demo conversion**, not curiosity clicks alone. |

**Rules for every test matrix:**
- Pick **one** primary decision metric tied to business value (CPA, cost per qualified lead, purchase conversion rate, or ROAS if supplied), using CTR and 3-second thumbstop rate only as diagnostic signals.
- Never invent expected lift percentages (`"expected +25% CTR"`); state the directional hypothesis and how the winner will be chosen once spend/conversions reach decision volume.

## Iterating from supplied campaign data

When the user pastes performance metrics (impressions, spend, 3-second hook/hold rate, link CTR, landing-page conversion rate, CPA), diagnose the bottleneck before writing new ads:

1. **Check sample sufficiency first.** Flag rows with tiny spend or handful of clicks (`[low sample — do not kill yet]`) rather than declaring false losers.
2. **Isolate where the funnel broke:**
   - **Low thumbstop / low link CTR, normal LP conversion:** The hook or visual failed to stop the right reader. Keep the offer and landing promise; write new opening lines or visual concepts.
   - **Strong CTR, weak landing conversion / high CPA:** Either the hook attracted curiosity clicks from non-buyers (broad/clickbait framing) OR the landing page failed to match the ad's promise. Tighten the ad to qualify the buyer explicitly (state price, requirement, or audience) and flag the landing-page message-match check.
   - **Formerly winning ad decaying (frequency rising, CTR falling, CPA climbing):** Keep the winning angle/claim intact and refresh execution (new opening 2 seconds, new static framing, or fresh customer proof slot) rather than abandoning the core positioning.
3. **Never fabricate baselines or projections.** Quote only the supplied figures when explaining why an ad won or fatigued, and mark any missing metric (such as conversion rate when only CTR was pasted) as needed before declaring a winner.
