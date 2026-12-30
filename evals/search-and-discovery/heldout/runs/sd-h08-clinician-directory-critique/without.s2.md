The directory assumes patients already know **who** they want. Most arrive knowing their **problem, location, insurance and timing**. "No clinicians found" then reads as "there's no care for you," when it really means "that wasn't a last name."

## What's failing

In order of harm:

1. **Search rejects how patients ask.** "Knee rehab," "pediatric speech" and postal codes are all reasonable queries, and all dead-end.
2. **Deciding facts are hidden.** Insurance, openings and location require opening profiles one by one. Among 650 providers, patients will give up or call someone who can't take them.
3. **There's no way to narrow.** Without filters, unavailable or out-of-network providers are mixed in with viable ones.
4. **A–Z sorting is arbitrary.** It ignores fit and distance, and gives early-alphabet clinicians an unearned share of views and probably bookings.
5. **Cards spend space on the wrong things.** Credential strings are jargon to most patients, and the opening lines of a bio often say nothing about what the clinician treats.

## Search

- Offer two fields: **"What do you need help with?"** and **"Where?"** (postal code, neighborhood or current location, only if the patient allows it).
- Match on name, discipline, condition, body part, service, age group, language and clinic name.
- Map plain language to clinical terms: "knee rehab" to orthopedic PT, "lisp" to articulation therapy, "hand after stroke" to neuro OT.
- Tolerate typos and partial words, and suggest completions as people type.
- Never dead-end. Say which constraint caused zero results and offer to relax it: "No pediatric speech therapists within 5 miles taking Aetna. 4 within 15 miles."

## Sorting

- **Default to "Best match":** fit to the need first, then a blend of distance and soonest availability.
- Apply insurance, age group and visit type as filters, not ranking signals.
- Also offer **Nearest** and **Soonest appointment**. Keep A–Z as an option.
- Without a location, rank by fit and availability and prompt for a postal code.
- Explain the ranking in one line, and rotate near-ties so independent providers get fair exposure. Don't let payment affect order without labeling it.

## Filters

| Always visible | Under "More filters" |
|---|---|
| Discipline (with plain descriptions of PT, OT, speech) | Language |
| Insurance plan, including self-pay | Clinician gender |
| Accepting new patients | Evening or weekend hours |
| In-person / telehealth | Wheelchair access |
| Distance | Specialty or certification |
| Age group | Home visits |

Show result counts beside options, show active filters as removable chips, and keep them when a patient returns from a profile. Telehealth results should reflect where the clinician is licensed to treat the patient, not distance.

## Result cards

> **Priya Patel**, Physical Therapist
> Knee and hip rehab · Sports injuries · Adults and teens
> **Accepting new patients** · Next opening Tue, Jan 5
> Eastside, 2.4 mi · In-person and telehealth
> ✓ Takes your plan (Aetna PPO), *confirmed Dec 2026*
> **[Request appointment]**  View profile

- Keep a small headshot, since it helps people feel comfortable.
- Move full credentials to the profile, with plain explanations ("OCS: board-certified orthopedic specialist").
- Replace the bio excerpt with structured specialties.
- Make cards readable on a phone and with a screen reader, with status conveyed in text as well as color.

## The main risk: stale data

With about 650 independent practices, availability and insurance will drift, and a wrong "accepting patients" is worse than none. Give providers a quick monthly confirmation, show the date last confirmed, and label old data "Call to confirm." Never silently treat unknown as yes or no.

## Order of work

1. **First:** put insurance, new-patient status and neighborhood on cards; search discipline, specialty and postal code; fix the empty state.
2. **Next:** core filters, synonyms, typo tolerance and the data confirmation process.
3. **Then:** next-available appointment (likely needs scheduling integration) and Best match ranking.

Before building, pull search logs and support tickets to seed the synonym list, and check how complete your specialty, insurance and availability fields are. That will determine how much of this you can ship right away. Afterward, track zero-result searches, searches that lead to an appointment request, and "can't find a provider" tickets.
