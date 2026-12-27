# Research plan: why overnight plow drivers turn off voice directions

## Goal
Find out why overnight drivers mute the voice within the first hour, and decide what to change. The supervisors' "it's just annoying" is a starting point, but it doesn't say what is annoying, when, or why. It may also be that some drivers don't need the voice, and muting is fine.

## Questions
1. Who mutes, when, and what happened just before?
2. Is it the voice itself (volume, frequency, timing), the content (wrong or useless for plowing), or the setting (radio, cab noise, familiar route)?
3. Is overnight really different from daytime, and why?
4. What do drivers use instead, and do they miss turns or streets without the voice?

## Possible explanations to test

| Explanation | What we'd expect to see | Likely change |
|---|---|---|
| Too much talking | Muting follows clusters of prompts or repeat passes | Fewer prompts; speak only at unusual moves |
| Wrong for plowing | Muting follows reroutes, U-turn warnings or "off route" messages | Fix routing and prompt logic |
| Drivers know the route | Experienced drivers mute more, especially on familiar routes | Speak only on changes or unfamiliar segments |
| Competes with other audio | Drivers mention radio, blade noise or alarms | Chimes, ducking, better audio output |
| Bad timing | Prompts arrive too late for a heavy truck on snow | Adjust lead time by speed and conditions |

## Methods
1. **Usage logs (days 1–5).** Compare overnight with daytime by driver, route, experience and weather. Look at the two minutes before each mute. Check whether "off" is a fresh choice each shift or a setting that stays off.
2. **Ride-alongs (weeks 2–3).** 6–8 overnight shifts, including at least two during active snowfall. Observe and note each prompt and reaction. The researcher rides as a passenger and saves questions for stops.
3. **Driver interviews (weeks 2–3).** 10–12 drivers, 20–30 minutes, paid time. Include people who mute and people who don't, new and experienced. Ask about specific moments: "Tell me about the last time you turned it off."
4. **Prompt audit (week 2).** Replay several overnight routes and flag prompts that are wrong, redundant or late.
5. **Trial of fixes (weeks 4–6).** Try the one or two best-supported changes with volunteer drivers. Compare mute rate, missed segments and driver feedback against current behavior.

## Ground rules
- Tell drivers this is about fixing the app, not checking on them. Keep names out of anything supervisors see.
- Clear ride-alongs and interviews with the city, and with the union if there is one.
- Never ask drivers to interact with the app or answer questions while moving.

## What counts as an answer
We can name the main causes, each backed by at least two sources (logs, observation, interviews, audit), with a change proposed for each. A lower mute rate alone isn't success: forcing the voice on would achieve that. We also want no rise in missed streets and drivers saying it helps.

## Risks
- **Weather:** storms set the schedule, so keep ride-alongs on call.
- **Season:** if access slips past winter, observation has to wait or rely on dry runs, which are much weaker.
- **Small sample:** interviews explain causes but don't show how common they are; use the logs for that.

## What we need
- One researcher for about six weeks, plus some analyst and developer time
- City approval for ride-alongs and paid driver time
- A go/no-go check after week 3, before building anything

---

I assumed your logs record when the voice is switched off and what was happening around then. If they don't, adding that logging should be the first task. The timeline and sample sizes are proposals to adjust to your fleet and budget. If "Friday" means January 1, that's a holiday for many, so you may want to send it Thursday.
