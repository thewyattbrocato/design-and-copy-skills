The directory is built for someone who already knows which clinician they want. Most patients know their problem, location, insurance and schedule, and none of those gets them to a result.

## What's failing

| Problem | Effect on patients |
|---|---|
| Search matches only exact last names | "Knee rehab", a postal code or a misspelled name returns nothing, and patients conclude nobody can help them |
| A–Z sort | Early-alphabet clinicians get the exposure, whether or not they're nearby, relevant or open |
| No filters for new patients or visit type | Patients open profile after profile to rule people out |
| Cards show credentials and bio openings | The space goes to information that rarely decides the choice, while insurance, availability and location are hidden |

The message "No clinicians found" is especially harmful because it's usually false. It means "no last name matched."

## Search

Use two fields, **"What do you need help with?"** and **"Where?"**, and accept:

- **Conditions and body parts:** knee, stroke, stutter, hand surgery
- **Plain-language synonyms:** "speech delay" → pediatric speech-language pathology; "OT" → occupational therapy
- **Population:** child, adult, older adult
- **Location:** postal code, neighborhood, city or current location
- **Names:** first, last or practice name, with typo tolerance

Autocomplete should suggest specialties and conditions. Never dead-end: say what was relaxed ("No pediatric speech therapists within 5 miles. Showing 4 within 15.") and offer telehealth or a phone number for help.

## Sorting

Default to **best match**, in this order:

1. Meets the stated need
2. Accepting new patients
3. Distance, for in-person visits
4. Soonest availability

Rotate near-ties so the same people don't always lead. Offer "Soonest appointment", "Nearest" and "Name A–Z" as alternatives, and explain the default in one line. Don't rank on profile completeness or payment without disclosing it.

## Filters

Show these up front:

- Insurance plan, including self-pay
- Accepting new patients
- In-person, telehealth or home visit
- Distance
- Discipline (PT, OT, speech)
- Age group

Put language, evening or weekend hours, accessibility and clinician gender under "More filters". Show result counts, and keep selections when a patient returns from a profile. Telehealth results should include only clinicians licensed where the patient will be during the visit.

## Result cards

> **Priya Patel** · Physical therapist
> Knee and hip rehab · Sports injuries
> **Accepting new patients** · Next opening Tue, Jan 12
> Eastside, 2.3 mi · In-person and telehealth
> ✓ Takes your plan *(confirm with the office)*
> [Request appointment] [View profile]

*(Example data.)* Keep a small headshot, since it helps build trust. Move the bio and full credential string to the profile, and explain credentials there ("OCS: board-certified orthopedic specialist").

## The dependency that could sink this

Filters are only as good as the data behind them, and 650 independent clinicians won't keep it current without help. A stale "accepting new patients" flag is worse than none.

- Collect specialties from a controlled list, not free text.
- Let clinicians update availability in one tap from a text or email.
- Show "Updated Dec 18" on time-sensitive fields.
- After a set period, such as 30 days, show "Call to confirm" instead.
- Treat missing data as "unknown", not "no", and don't silently filter those people out.

## What to do first

1. **Now:** replace the dead-end message, add postal code and typo-tolerant name search, and put whatever insurance, neighborhood and new-patient data you already have on the cards.
2. **Next:** tag specialties, add synonym search and the core filters, and change the default sort.
3. **Then:** add live availability and appointment requests.

To check that it works, track the share of searches with zero results, searches that lead to a contact or booking request, and "can't find a provider" support tickets. Reviewing actual failed search queries will also give you your first synonym list. Some complaints may reflect real coverage gaps, so log the needs and areas where no clinician exists.
