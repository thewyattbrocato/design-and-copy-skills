The core problem is that the directory is organized around what Cedarpath knows (clinician names), while patients arrive knowing their problem, their location, their insurance and how soon they need care. I've assumed most patients are on phones and don't already have a clinician in mind.

The one thing that works is that profiles already seem to hold insurance, availability and neighborhood. With ~650 providers, search and filters are clearly warranted.

## What's failing, worst first

1. **Search rejects how patients describe their need.** "Knee rehab", "pediatric speech" and postal codes all return "No clinicians found", which reads as "we have no one for you."
2. **Eligibility is hidden.** Patients must open profile after profile to learn whether someone takes their insurance, has openings or is nearby.
3. **Nothing narrows the list.** There's no way to exclude providers who can't see them.
4. **A–Z sorting is meaningless for care.** It favors early surnames regardless of fit, which is also unfair to independent therapists later in the alphabet.
5. **Cards spend space on the wrong things.** Bios and credential strings crowd out the facts that decide whether to click.
6. **No recovery.** A typo or an empty result is a dead end.

## Search

Use one box labeled **"Condition, specialty or name"** beside a second for **"ZIP or neighborhood"**, with a visible Search button.

- **Match** names, discipline, conditions, body areas, age groups and neighborhoods.
- **Map everyday terms** to clinical ones: "stutter" to fluency, "OT" to occupational therapy, "kids" to pediatric.
- **Tolerate typos**, plurals and partial names.
- **Autocomplete** in groups (conditions and services, then clinicians), about 6–8 rows in total.
- **On focus**, show common needs such as "Knee or hip rehab" and "Child speech therapy".

## Filters

| Filter | Notes |
|---|---|
| Insurance | Searchable list, including self-pay |
| Accepting new patients | Prominent toggle |
| Visit type | In-person, telehealth, home visit if offered |
| Distance | Applies to in-person and home visits |
| Discipline | PT, OT, speech |
| Specialty or condition | Uses the same terms as search |
| Age group | Child, adult, older adult |
| Availability | For example, within 2 weeks |
| Language | Include if collected |

Selections within a filter combine with OR, and different filters combine with AND. Show live counts, and put removable chips and **Clear all** above the results. On phones, use **Filter (N)** and **Sort** buttons, with a sheet ending in **Show [n] providers**.

## Sorting

- **With a search term:** "Best match", based on specialty fit, then openings and distance.
- **With a location but no term:** "Nearest", with those accepting new patients first.
- **With neither:** ask for a ZIP, and rotate the order daily among accepting providers.
- **Other options:** soonest appointment, distance, name A–Z.

Always show which sort is active.

## Result cards

Use single-column rows so patients can compare:

> **[Name], PT, DPT** · Physical therapist
> Knee and hip rehab · Sports injuries
> [Neighborhood] · [n] mi · In-person and telehealth
> ✓ Accepting new patients · Next opening [date]
> ✓ Lists [your plan]
> **View profile**

Keep the headshot small. Move the bio and full credential list to the profile, with credentials spelled out there.

## Zero results

Say what was searched and offer specific ways out:

> No speech therapists within 5 miles match "pediatric" with [plan].
> Expand to 15 miles → [n] · Include telehealth → [n] · Remove insurance filter → [n] (check coverage first)

## Check the data first

This design depends on structured, current data, and a wrong "accepting patients" or insurance label is worse than none.

- Audit how complete specialties, insurance, location and availability are across the ~650 profiles.
- Ask providers to reconfirm status regularly, and show "Updated [date]".
- Show "Not confirmed" for missing values, and don't treat them as a yes.
- Note that insurance listings should be verified with the plan.
- Show telehealth providers only where they're licensed to treat the patient.

## Order of work

1. Add insurance, openings, neighborhood and visit type to cards, and drop the bio.
2. Add ZIP search and the insurance, accepting and visit type filters.
3. Add condition search, synonyms and typo tolerance.
4. Refine ranking and zero-result recovery using logs of searches that fail.
