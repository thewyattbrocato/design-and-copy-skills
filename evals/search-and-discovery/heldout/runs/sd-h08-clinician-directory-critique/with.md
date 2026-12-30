Patients search by problem, place and practicalities (cost, timing), but the directory assumes they already know a clinician's name. With about 650 providers, search and filters are clearly worth having. I've assumed insurance, location and availability are stored as structured profile fields, or can be.

**What works:** last-name search serves someone with a named referral, and profiles already show the practical details. Keep both.

## What's failing, in priority order

1. **Search rejects how patients ask.** "Knee rehab", "pediatric speech" and a postal code all dead-end. "No clinicians found" also implies that no such care exists.
2. **Deal-breakers can't be filtered.** Insurance, new-patient status, distance and visit type decide whether a provider is usable at all.
3. **Cards hide the deciding facts.** Patients must open profiles one by one, while bios and credential strings take up the space.
4. **A–Z sorting is irrelevant to care.** It also gives early-alphabet providers an advantage over other independent therapists.
5. **No typo tolerance.** A slightly misspelled name looks like a provider who isn't listed.

## Search

- Label it **"Condition, service or clinician name"**, with a separate **"ZIP or neighborhood"** field and a visible Search button.
- Match specialties, conditions, age groups, services, names, clinics and neighborhoods.
- Map everyday language to your terms: "kids" → pediatric, "stutter" → fluency, "PT" → physical therapy.
- Tolerate typos and partial names.
- Suggest grouped matches while typing: conditions or services, then clinicians.

## Filters

| Filter | Notes |
|---|---|
| Insurance | Include self-pay; searchable list |
| Accepting new patients | Prominent toggle |
| Visit type | In person, telehealth, home visit if offered |
| Distance | 5, 10 or 25 miles, adjusted for your region |
| Discipline | PT, OT, speech |
| Specialty or condition | Plain language |
| Age group | Child, adult, older adult |
| Availability | Within 1, 2 or 4 weeks |
| Language, accessibility | If collected |

- Choices within one filter combine with OR; different filters combine with AND.
- Show counts beside options, and applied filters as removable chips with **Clear all**.
- On mobile, use a **Filter (N)** and **Sort** bar. The filter sheet ends in **"Show N providers"**.

## Sorting

- **With a search term:** "Best match", based on clinical fit, then distance and availability.
- **Browsing with a location:** "Nearest".
- **Browsing without one:** ask for a location, and meanwhile rotate the order daily (stable within a visit).
- **Other options:** soonest appointment and name A–Z.

For telehealth, ignore distance and only show clinicians licensed where the patient is located.

## Result cards

Use horizontal rows, which are easier to compare:

> **[Photo] Priya Patel, DPT** · Physical therapist
> Knee and sports rehab · Adults
> **Accepting new patients** · Next opening: Jan 8
> Takes [your plan] · In person and telehealth
> [Neighborhood] · [distance] mi
> **View profile**

Move the bio and full credentials to the profile. If no insurance is selected, show "Accepts [N] plans". Highlight why a result matched the search.

Show about 20 per page with numbered pagination, and preserve search, filters and position when someone goes back.

## When nothing matches

> No providers match "pediatric speech" with 3 filters.
> Remove "within 5 miles" → [N] providers
> Include telehealth → [N] providers
> Clear all filters

Don't silently relax insurance or other filters.

## Check the data first

Stale "accepting patients" or appointment information is worse than none, especially across independent practices. Show "Updated [date]", ask providers to reconfirm regularly, and show "Call to confirm availability" when it's out of date. Unknown values shouldn't appear as "No".

## Suggested order

1. Audit the profile fields and standardize specialty and insurance values.
2. Add the practical facts to cards, plus location search and the insurance and new-patient filters.
3. Add condition search, synonyms and typo tolerance.
4. Add availability sorting and filtering once the data is reliable.

Support tickets and search logs are a good source for the first synonym list and for testing whether these changes work.
