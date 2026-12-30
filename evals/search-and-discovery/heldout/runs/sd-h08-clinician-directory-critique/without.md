The core failure is that the directory only works if you **already know who you're looking for**. Patients arrive with a problem, a location, an insurance plan and a timeframe, and the site can't take any of those as input.

## What's failing

| Problem | What the patient experiences |
|---|---|
| Last-name-only search | "No clinicians found" for "knee rehab" reads as *Cedarpath has nobody who treats knees*. It's probably the main source of the support complaints. |
| No typo tolerance | A slightly misspelled name looks like the provider left the network. |
| A–Z sort | Order says nothing about fit. Early-alphabet therapists likely get disproportionate traffic, which matters to independent members. |
| Missing filters | Patients open profiles one by one to learn who takes their plan and has openings. |
| Cards | Space goes to credentials and biography, while the facts that rule a provider in or out are hidden. |

## Search

Offer two inputs, **"What do you need help with?"** and **"Where?"**, plus an insurance selector.

- **Match on** name, discipline, conditions, body part, treatment, population, clinic, neighborhood and postal code.
- **Map everyday language to profile terms:** "speech delay" → pediatric speech-language therapy; "dizzy" → vestibular rehab; "OT for kids" → pediatric occupational therapy.
- **Tolerate typos** and partial names.
- **Autocomplete by type** (condition, provider, place).
- **Never dead-end.** Say which constraint caused zero results and offer to relax it: "No pediatric speech therapists within 5 miles. 4 within 15 miles, 7 by telehealth."

This depends on **structured profile data**. If specialties exist only in free-text bios, collect conditions and age groups from all ~650 providers using a controlled list. That is likely the slowest part of the work.

## Sorting

Default to **Best match**, after applying the filters:

1. Relevance to the stated need
2. Accepting new patients
3. Distance, when a location is given
4. Soonest availability

Also offer **Nearest** and **Soonest appointment**. Rotate near-ties so the same people don't always lead, keep the order stable within a visit, and explain the ranking in one line. Keep A–Z only as an optional browse view.

## Filters

**Always visible:**
- Insurance (including self-pay)
- Accepting new patients
- In-person or telehealth
- Distance
- Discipline (PT, OT, speech)

**Under "More":** age group, specialty, appointment times (evenings, weekends), language, wheelchair access, therapist gender.

Show result counts beside options, make active filters removable chips, and preserve them when someone returns from a profile. Telehealth results should include only therapists licensed where the patient will be during the visit.

## Result cards

In this order:

1. Name, small photo, plain-language discipline ("Physical therapist")
2. Why they match: "Knee rehab · Post-surgical · Adults"
3. **Accepting new patients** and **next available appointment**
4. **Insurance:** "Takes your plan" once selected
5. Neighborhood, distance, in-person/telehealth
6. **Request appointment** as the main action, **View profile** as secondary

Move the bio and full credential string to the profile. Keep "DPT" if you like, and translate meaningful specialty certifications ("Board-certified in orthopedics").

## The main risk: stale data

A card saying "Accepting new patients" when they aren't is worse than showing nothing. With independent practices:

- Sync with scheduling systems where possible.
- Otherwise ask providers to confirm status on a regular cycle, such as every two weeks.
- Show "Updated Dec 18", and replace expired values with "Call to confirm".
- Don't rank unknown availability as if it were open.
- Label insurance "confirm coverage with your plan".

## Order of work

1. **Now:** search postal code, discipline and whatever specialty text already exists; add typo tolerance; show existing insurance, status and neighborhood on cards; fix the empty state.
2. **Next:** structured specialty data, filters and a freshness process.
3. **Then:** Best match ranking and availability sync.

Track the zero-result rate, searches that lead to an appointment request, and "can't find a provider" tickets. Before building, pull recent search logs and tickets to seed the synonym list, and test with patients on phones and with screen readers.
