# Research plan: why overnight plow drivers turn off spoken directions

## Problem

Usage logs show that many overnight drivers turn off voice guidance within their first hour. Daytime supervisors say it's "just annoying". That is a lead, but it isn't first-hand evidence from overnight drivers, and it doesn't say what to change.

## Questions

1. Who turns the voice off, when, and what happens just before?
2. What is the voice getting wrong, or getting in the way of?
3. What do drivers use instead, and does muting cause missed streets, wrong turns or extra passes?
4. What guidance do they want, and when?

## Hypotheses

| Possible cause | What we'd expect to see | Likely change |
|---|---|---|
| Drivers know the route | Veterans mute more, especially on familiar routes | Speak only at exceptions and route changes |
| Instructions don't fit plowing (repeat passes, cul-de-sacs, skipped segments) | Muting follows reroutes or repeated prompts | Plow-specific guidance logic |
| It can't be heard over blade, engine and heater | Drivers can't repeat what it said | Different audio output, tones, visual cues |
| It competes with the radio or other talk | Muting follows radio traffic | Shorter prompts, or pause while the radio is active |
| Timing is wrong at plowing speeds or in poor GPS | Prompts come too early, too late or wrong | Fix timing and positioning |
| It grates over a long, tiring shift | Complaints about frequency, tone or length | Verbosity levels |

## Method

**1. Log analysis (week 1).** Break muting down by driver, experience, route, truck type, shift and storm severity. Look at the 60 seconds before each mute, and whether drivers turn the voice back on. Compare with daytime drivers. Check whether the setting persists between shifts, since that changes what the numbers mean.

**2. Ride-alongs (weeks 2–4).** 6–8 overnight shifts, covering new and experienced drivers and different truck types. The researcher rides as a passenger, notes each prompt and the driver's reaction, and saves questions for stops. Nothing should ask for the driver's attention while the truck is moving.

**3. Short interviews (weeks 2–4).** 10–12 drivers, 20 minutes each, paid time, at shift start or end. Include some who keep the voice on. Ask about specific moments:

- "Tell me about the last time you turned it off. What was going on?"
- "How do you know where to go next when it's off?"
- "When has it helped?"
- "What would a good passenger tell you, and when?"

**4. Test changes (weeks 5–7).** Prototype the two or three best-supported fixes. Try them parked or in a yard first, then on live routes with a few volunteers who can switch back at any time.

## Ground rules

- Tell drivers this is about the app, not their performance. Don't share individual logs or comments with supervisors.
- Check with the city, and the union if there is one, about consent, ride-along insurance and paid time.

## Timing

Storms set the schedule, so line up volunteers and approvals now and keep a researcher on call. If the season ends before we have enough shifts, we rely more on interviews and logs, and our confidence will be lower.

## What we'll deliver

- **End of week 1:** what the logs show
- **End of week 4:** ranked causes with evidence, and proposed changes
- **End of week 7:** test results and a recommendation

We'll judge a change by whether more drivers keep guidance on past the first hour, **and** whether missed streets and wrong turns hold steady or improve. If muting turns out to cause no problems, the right answer may be to make quiet mode the better experience.

## What we need

A researcher available overnight, part of an analyst's time in week 1, a developer for prototypes in weeks 5–7, and a city contact who can arrange access to drivers.

---

The timeline, sample sizes and staffing are my assumptions, so adjust them to what you have. Before sending, check that your logs record mute events with timestamps and that you can measure missed streets. If they can't, say so in the plan and rely on ride-alongs for those questions.
