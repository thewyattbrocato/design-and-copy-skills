**The core problem:** the directory assumes patients already know which clinician they want. Most know what's wrong, where they are and what insurance they have. I've assumed they mostly arrive that way, often on a phone.

**What to keep:** name search for referred patients, headshots, and a full profile behind "View Profile".

## What's failing, worst first

1. **Search fails on normal queries.** "Knee rehab" returning "No clinicians found" tells the patient no such provider exists, which may well be false.
2. **The deciding facts are hidden.** Insurance, openings and location require opening profiles one by one.
3. **You can't rule anyone out.** With about 650 therapists and no filters, patients can't remove those who don't take new patients or are too far away.
4. **A–Z sorting is arbitrary.** It ignores fit and gives early-alphabet clinicians more exposure.
5. **Cards spend space on the wrong things.** Hiking stories and credential strings don't answer "Can this person treat me soon?"

## Search

Use two labeled fields and a visible Search button:

- **What do you need help with?** Condition, service, specialty or name
- **Where?** Postal code, neighborhood or "Use my location"

It should:

- Map plain language to specialties: "knee rehab" to orthopedic PT, "stutter" to speech therapy for fluency, "hand therapy" to OT
- Read "pediatric speech" as both an age group and a discipline
- Tolerate typos and partial names ("Okafr" finds Okafor)
- Group suggestions into conditions and services, specialties, and clinicians
- Offer common starting points before the patient types

## Filters

| Filter | Behavior |
|---|---|
| Discipline | PT, OT, speech |
| Condition or specialty | Plain-language labels |
| Insurance | Includes self-pay |
| Distance | Radius from the entered location |
| Accepting new patients | Prominent toggle |
| Visit type | In-person, telehealth |
| Age group | Pediatric, adult, older adult |
| More | Language, evening or weekend hours, accessibility |

- Combine choices within a filter with OR, and across filters with AND.
- Show a count beside each option.
- Put active filters above the results as removable chips, with "Clear all".
- On phones, use "Filter" and "Sort" buttons, with a "Show N providers" button in the filter sheet.
- For telehealth, only show clinicians licensed where the patient will be during the visit.

## Sorting

- **With a query or location:** "Best match", based on specialty fit, then accepting status, distance and next opening. Explain this on the page.
- **With neither:** prompt for a location, and rotate the order daily so the same names aren't always first.
- **Other options:** nearest, soonest appointment, last name.

## Result cards

Use rows rather than a photo grid, so patients can compare:

> **[Photo] Name, DPT** · Physical therapist
> **Knee and sports rehab** · Adults
> Neighborhood · 2.4 mi · In-person and telehealth
> ✅ Accepting new patients · Next opening: Jan 12 *(confirmed Dec 28)*
> Takes: **your plan** ✓
> [View profile] [Call or request appointment]

Move the bio and full credential string to the profile, and spell out the credentials there.

## Zero results and paging

Say what was searched and offer specific fixes with counts, such as "Expand to 25 miles: [N] providers" or "Include telehealth: [N] providers". Don't silently drop insurance or other requirements.

Use numbered pages, and preserve the search, filters and position when someone goes back.

## The dependency to settle first

**Stale data would be worse than hidden data.** With independent practices, someone needs to own updates to insurance, accepting status and openings. Show when each was confirmed, label missing values "Call to confirm", and don't treat unknown as "no".

## Suggested order

1. Audit the profile data and add specialty tags and synonyms.
2. Fix search, including location and typos.
3. Put the decision facts on cards and add the accepting, insurance, distance and visit type filters.
4. Change the sort, then add the remaining filters.

To check the result, track zero-result searches and how often a search leads to a call or appointment request. Support's "can't find a provider" messages are a good source for the first synonym list.
