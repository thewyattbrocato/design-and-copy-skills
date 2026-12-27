### What’s broken in the current navigation

The current nav exposes internal staffing boundaries across 5 top-level menus and **26 items**, forcing visitors to guess which department owns their task.

1. **Internal jargon replaces visitor language**
   - *Operations & Intake*, *Advancement & Community*, and *Administration* are org-chart labels. Most visitors do not know that “Advancement” means fundraising—let alone why adoption sits inside it.
2. **Core visitor journeys are split across multiple menus**
   - **Adopting a pet** spans three menus: `Adopt a Dog` and `Adopt a Cat` (*Advancement & Community*), `Adoption Fees` (*Resources & Misc*), and `Shelter Locations` (*Operations & Intake*).
   - **Using the clinic** spans two menus: services (`Spay/Neuter`, `Vaccination Clinics`, `Microchips`) sit in *Veterinary Services*, while `Clinic Appointments` is in *Operations & Intake*.
   - **Helping hands-on** is split: `Volunteer Shifts` (*Operations & Intake*) and `Foster Application` (*Administration*).
   - **Giving** is split: `Donate` and `Corporate Sponsorships` (*Advancement & Community*), while `Wishlist` is in *Resources & Misc*.
   - **Keeping pets safe and housed** is scattered: `Lost & Found Pets` and `Surrender a Pet` (*Operations & Intake*), `Pet Food Pantry` (*Advancement & Community*), `Senior Pet Care Articles` (*Veterinary Services*), and `Rabies Laws` (*Resources & Misc*).
3. **Catch-all and misleading labels**
   - `Resources & Misc` literally admits it is a junk drawer—mixing adoption fees, legal rules, a supply wishlist, PR assets, FAQs, and generic forms.
   - `Forms` gives zero clue *which* forms live there (surrender? adoption? clinic waivers? financial assistance?).
   - `Volunteer Shifts` sounds like a schedule for existing volunteers rather than an entry point for new ones.
   - `Foster Application` skips the “what/why/how” page a prospective foster parent needs before applying.
4. **High-urgency tasks and top conversions are buried**
   - `Donate` is hidden inside a dropdown instead of standing alone as a primary nonprofit action button.
   - `Shelter Locations` and `Contact` are buried under *Operations & Intake* and *Administration* respectively, even though visitors across **three regional shelters** constantly need addresses, hours, and directions.
   - `Administration` (`Board of Directors`, `Financials`, `Careers`, `Contact`) gets the same top-level real estate as adopting a pet or booking a spay/neuter appointment.
5. **Dual-purpose items only show one face**
   - `Pet Food Pantry` serves both neighbors who *need* food and donors who want to *give* food, and placing it under *Advancement & Community* makes it feel opaque to both.

---

### Proposed navigation structure

This keeps the main bar to **5 task-based menus + 1 standalone `Donate` button**, moves regional wayfinding into a slim utility bar, and shifts institutional/long-tail links to *About* and the footer. All 26 original items are accounted for below (with label changes marked in brackets).

#### Slim utility bar (top right)
- **Locations & Hours** (`Shelter Locations`) — *single hub covering all 3 shelters, with location filters inside Adopt, Clinic, Pantry, and Lost & Found rather than duplicating nav trees per shelter*
- **Contact** (`Contact`)

#### Primary navigation (5 menus + 1 CTA button)
1. **Adopt**
   - Adopt a Dog
   - Adopt a Cat
   - Adoption Fees
   - *(Note: place adoption applications and adoption FAQs directly inside this section.)*
2. **Low-Cost Clinic** *(signals affordability and scope—not a full-service emergency vet)*
   - Spay/Neuter
   - Vaccination Clinics
   - Microchips
   - Book an Appointment *(renamed from `Clinic Appointments` and styled as the menu’s primary action)*
3. **Pet Help** *(split visually into two sub-groups inside the dropdown)*
   - *Urgent & Assistance*
     - Lost & Found Pets *(if analytics/call volume show heavy urgent traffic, promote this directly into the utility bar or as its own top-level item)*
     - Pet Food Pantry
     - Surrender a Pet *(consider a softer co-label like “Surrender or Rehome” if intake is last-resort)*
   - *Guides & Rules*
     - Senior Pet Care Articles
     - Rabies Laws
4. **Get Involved**
   - Foster a Pet *(renamed from `Foster Application`, with the application linked on that page)*
   - Volunteer *(renamed from `Volunteer Shifts`, with an existing-volunteer link to shift scheduling)*
   - Events
5. **About**
   - Shelter Locations *(same hub as utility bar)*
   - Careers
   - Board of Directors
   - Financials
   - Press Kit
   - Contact *(same page as utility bar)*
6. **`Donate`** *(standalone, visually distinct CTA button linking straight to the giving hub—no forced dropdown detour)*
   - The **Donate** hub page directly surfaces monetary giving alongside **Supply Wishlist** *(renamed from `Wishlist` so it isn’t misread as favoriting adoptable pets)* and **Corporate Sponsorships**—avoiding desktop-only hover menus that break discoverability on mobile.

#### Footer (secondary & long-tail access)
- **Ways to Give:** Donate · Supply Wishlist (`Wishlist`) · Corporate Sponsorships
- **Organization:** Shelter Locations · Contact · Careers · Board of Directors · Financials · Press Kit
- **Reference:** FAQs *(also embedded contextually on Adopt, Clinic, Foster, and Pantry pages)* · Rabies Laws · Forms *(optional fallback directory only—see below)*

#### Item retired from top navigation
- **`Forms`** — Retire as a primary destination and embed each form on the page where the visitor needs it (adoption application in *Adopt*, foster application in *Foster a Pet*, surrender intake in *Surrender a Pet*, clinic consent forms in *Low-Cost Clinic*). Keep a consolidated *Forms* index in the footer only if returning users or staff rely on one.

---

### Ambiguous items worth testing (card sort vs. tree test)

Use a **hybrid card sort** first to check whether visitors agree on groupings and labels (especially *Pet Help*), then a **tree test** on the proposed structure with concrete task prompts to verify findability without visual styling cues. Recruiting 10–15 people across recent adopters, pet owners, donors, and volunteers is usually enough to spot clear mismatches.

| Item | Competing homes | What to test / watch for |
| --- | --- | --- |
| **Foster Application** (fostering) | `Get Involved` vs. `Adopt` | Many visitors browse fosters alongside adoptable animals (*foster-to-adopt*). Tree-test: *“You have a spare room for a few months and want to house a dog until it’s adopted—where would you look?”* |
| **Pet Food Pantry** | `Pet Help` vs. `Donate` / `Get Involved` | Dual-audience item. Test **both** tasks separately: (1) *“You need free cat food this week,”* and (2) *“You have unopened dog food to drop off.”* If donors keep going to *Donate*, add a cross-link from *Donate / Supply Wishlist* while keeping the main service page in *Pet Help*. |
| **Events** | `Get Involved` vs. `Adopt` vs. `Donate` vs. `Low-Cost Clinic` | Depends heavily on what your events actually are (adoption drives vs. fundraising galas vs. mobile vaccine clinics). A card sort will show where visitors expect it—and if events span multiple types, add category filters inside one calendar page and link relevant events from *Adopt*/*Clinic*/*Donate*. |
| **Senior Pet Care Articles** | `Pet Help` vs. `Low-Cost Clinic` vs. `Adopt` | Medical/aging content straddles vet care, general education, and adopting older pets. Check whether visitors look under *Low-Cost Clinic* first or prefer a clearly labeled *Guides & Resources* spot. |
| **Rabies Laws** | `Pet Help` vs. `Low-Cost Clinic` vs. `Lost & Found` | Intent varies: checking required shots (*Clinic*) vs. checking stray/bite rules (*Lost & Found* / *Pet Help*). Test both task framings to see which dominates. |
| **Wishlist** | `Donate` vs. `Get Involved` vs. `Pet Food Pantry` | Card-sort placement **and** label comprehension—verify nobody confuses bare *Wishlist* with a saved list of adoptable pets, and whether people expect it under *Get Involved* vs. *Donate / Ways to Give*. |
| **Lost & Found Pets** (and **Surrender a Pet**) | `Pet Help` vs. standalone top-level | A panicked owner looking for a missing dog may scan past a gentle bucket name like *Pet Help*. Tree-test speed and first-click accuracy—if people hesitate, promote *Lost & Found* to the utility bar or top nav. |
| **Corporate Sponsorships** | `Donate` (*Ways to Give*) vs. `Get Involved` vs. `About` | Business partners often hunt under *About* or *Get Involved* rather than clicking a consumer *Donate* button. Tree-test from a small-business sponsor’s perspective. |

Two quick bonus checks during the same tree test:
- **New vs. returning volunteers:** Verify new applicants find *Volunteer* easily under *Get Involved* without getting tripped up by *Volunteer Shifts*, and that existing volunteers still reach their schedule quickly.
- **`Forms` retirement:** Confirm visitors naturally navigate to the task page (e.g., *Surrender a Pet* or *Low-Cost Clinic*) to find a form rather than hunting for a generic *Forms* page.
