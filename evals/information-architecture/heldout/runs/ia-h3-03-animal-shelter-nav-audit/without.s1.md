### 1. What’s Broken in the Current Navigation

The current menu forces visitors to learn how Tri-County Humane Network is staffed before they can finish a basic task. Six specific problems stand out:

1. **Internal org-chart labels and jargon.** *Operations & Intake*, *Advancement & Community*, and *Administration* name departments, not visitor goals. "Advancement" in particular is fundraising jargon—a family looking for a dog or free pet food has no reason to click it.
2. **A junk-drawer catch-all.** *Resources & Misc* literally signals that items had no clear home. Mixing *Adoption Fees*, *Wishlist*, *Press Kit*, and *Rabies Laws* forces visitors to guess by elimination.
3. **Broken end-to-end journeys.** Almost every major task is split across multiple top-level menus:
   - **Adopting:** *Adopt a Dog/Cat* (Advancement) is separated from *Adoption Fees* (Resources & Misc) and *Shelter Locations* (Operations).
   - **Clinic care:** *Clinic Appointments* (Operations) is separated from *Spay/Neuter*, *Vaccination Clinics*, and *Microchips* (Veterinary Services).
   - **Helping out:** *Volunteer Shifts* (Operations), *Foster Application* (Administration), *Donate/Corporate Sponsorships* (Advancement), and *Wishlist* (Resources & Misc) are scattered across **four of five** menus.
   - **Urgent/struggling pet owners:** *Lost & Found Pets* and *Surrender a Pet* (Operations) sit apart from *Pet Food Pantry* (Advancement)—even though food assistance can prevent surrenders.
4. **High-urgency and high-value items are buried.**
   - **Donate** (your primary conversion action) is hidden inside *Advancement & Community*.
   - **Lost & Found Pets** is the most time-sensitive, panicked visit on a shelter site, yet it sits under *Operations & Intake*.
   - **Foster Application** is buried under *Administration*, where almost nobody expects hands-on animal care.
   - **Pet Food Pantry** hides community aid inside a fundraising menu.
   - **Shelter Locations** and **Contact** are split across two different menus despite being basic "where are you / how do I reach you?" lookups.
5. **Vague labels and mixed audiences.**
   - *Forms* gives zero clue which forms are inside (adoption? surrender? clinic intake? tax?).
   - *Senior Pet Care Articles* (informational) sits next to transactional vet services.
   - *Corporate Sponsorships* (B2B partners) sits beside *Adopt a Dog* and *Pet Food Pantry*.
   - *Volunteer Shifts* reads like a portal for *current* volunteers rather than onboarding *new* ones, and *Events* doesn't clarify whether events are fundraisers, adoption fairs, or shot clinics.
6. **Low-frequency admin items compete equally with public tasks.** *Board of Directors*, *Financials*, *Press Kit*, and *Careers* carry the same visual weight at the top level as adopting a pet, booking a spay/neuter, or finding a lost dog.

*(Missing context worth checking: with **three regional shelters**, the site needs to make hours and per-location service availability—which shelter houses the clinic or food pantry—immediately clear inside Shelter Locations, Adopt, and Clinic.)*

---

### 2. Proposed Visitor-Centered Structure

Replace the five org-chart menus with **a thin utility bar, five task-based menus, one standalone Donate button, and a focused footer**. All 26 original items are accounted for below:

```text
Utility Bar:  Shelter Locations & Hours  |  Contact  |  FAQs
Main Nav:     Adopt  |  Clinic  |  Lost & Pet Help  |  Get Involved  |  About  |  [Donate]
```

#### Main Navigation & Item Mapping
- **Adopt**
  - *Adopt a Dog*
  - *Adopt a Cat*
  - *Adoption Fees*
  - *(Inline/contextual links: location & hours filters for all 3 shelters, adoption FAQs, adoption forms)*
- **Clinic** *(consider labeling "Low-Cost Clinic" if space allows)*
  - *Spay/Neuter*
  - *Vaccination Clinics*
  - *Microchips*
  - *Clinic Appointments* *(featured action inside the menu)*
  - *Guides & info:* *Rabies Laws*, *Senior Pet Care Articles*
  - *(Inline/contextual links: clinic FAQs, intake forms)*
- **Lost & Pet Help** *(surface Lost & Found as a quick-action card on the homepage too)*
  - *Lost & Found Pets* *(first item—highest urgency)*
  - *Pet Food Pantry* *(also cross-linked directly on the Surrender page as keep-your-pet support)*
  - *Surrender a Pet*
  - *(Inline/contextual links: surrender/lost-pet FAQs and forms)*
- **Get Involved**
  - *Foster Application*
  - *Volunteer Shifts* *(pair with or clarify a "Become a Volunteer" starting point vs. shift login)*
  - *Events* *(tag/filter by type: adoption, fundraiser, clinic)*
  - *Wishlist* *(cross-linked on the Donate page under "Other Ways to Give")*
  - *Corporate Sponsorships* *(cross-linked on the Donate page under "Other Ways to Give")*
  - *(Inline/contextual links: foster/volunteer forms)*
- **About**
  - *Shelter Locations* *(3 regional sites, hours, and which services each offers)*
  - *Contact*
  - *Careers*
  - *Board of Directors*
  - *Financials*
  - *Press Kit*
- **`[Donate]`** *(standalone, visually distinct top-right button—no dropdown friction; landing page covers cash giving plus links to Wishlist and Corporate Sponsorships)*

#### Utility Bar & Footer
- **Utility Bar** (desktop; collapses cleanly into the mobile drawer while keeping `[Donate]` visible in the mobile header): *Shelter Locations & Hours*, *Contact*, *FAQs*.
- **Inline Distribution + Footer:**
  - **Forms:** Stop treating *Forms* as a top-level destination. Place each form directly in the workflow that needs it (Adopt, Clinic, Lost & Pet Help, Get Involved), with an optional *All Forms* index in the footer for returning clients or partner orgs.
  - **FAQs:** Break into section-specific FAQs inside Adopt, Clinic, and Lost & Pet Help, plus the master *FAQs* link in the utility bar/footer.
  - **Footer repeats:** *Shelter Locations & Hours*, *Contact*, *FAQs*, *Rabies Laws*, *All Forms*, *Board of Directors*, *Financials*, *Careers*, *Press Kit*.

*(Tradeoff note: if the article/legal library grows significantly later, consider adding a 6th menu called **Pet Care & Info** for Senior Pet Care Articles, Rabies Laws, and FAQs. At just 3 items today, folding them into **Clinic** and the utility bar/footer avoids recreating a miniature junk drawer.)*

---

### 3. Genuinely Ambiguous Items to Card Sort or Tree Test

Most moves above are straightforward, but these items sit between two plausible visitor mental models—worth validating with a quick **15–20 person card sort** (grouping + wording) and a **text-only tree test** (findability):

| Item | Competing Homes | Why It's Ambiguous |
|---|---|---|
| **Wishlist** | *Donate* vs. *Get Involved* | Some donors see supply lists as non-cash giving (*Donate*); others group them with hands-on community help (*Get Involved*). |
| **Corporate Sponsorships** | *Donate* vs. *Get Involved* vs. *About* | B2B sponsors rarely scan beside volunteering/fostering—they may expect "Partner With Us" under *Donate* or *About*. |
| **Foster Application** | *Get Involved* vs. *Adopt* | Many people equate fostering with volunteering, while "foster-to-adopt" seekers look under *Adopt*. |
| **Pet Food Pantry** & **"Lost & Pet Help" label** | *Lost & Pet Help* vs. *Pet Support* vs. *Get Help* vs. separate *Lost & Found* | Crucial wording test: panicked owners need to spot *Lost & Found* instantly, and food-insecure owners need to recognize *Pet Food Pantry* without feeling lumped in with "surrender." |
| **Surrender a Pet** | *Lost & Pet Help* vs. *Adopt / Rehoming* vs. *Contact* | Rare, emotional task; pairing it with *Pet Food Pantry* is helpful for retention, but test whether people look under *Adopt* or *About/Contact* first. |
| **Events** | *Get Involved* vs. *Adopt* vs. *Clinic* | Depends on what dominates the calendar (fundraisers/galas, adoption fairs, or mobile vaccine drives). |
| **Rabies Laws** | *Clinic* vs. *Lost & Pet Help* vs. *Footer* | Touches vaccination (*Clinic*), bites/strays/compliance (*Lost & Pet Help*), and local policy (*About/Footer*). |
| **Senior Pet Care Articles** | *Clinic* vs. *Adopt* vs. *Pet Care & Info* | Current owners seek vet guidance (*Clinic*), while prospective adopters researching older pets may look under *Adopt*. |
| **Forms** | *Inline in each flow* vs. *Footer "All Forms"* | Confirms whether returning visitors or partners still hunt for a central forms list even when forms live in context. |
| **Careers** | *About* vs. *Get Involved* | Some job seekers treat paid roles as organizational info (*About*); others check alongside volunteering (*Get Involved*). |

#### Quick Tree-Test Prompts to Run
Give participants the unstyled text hierarchy above and measure **first-click accuracy** and **direct success** on tasks like:
1. *"Your dog just slipped out of the yard—where do you check first?"*
2. *"Money is tight and you need dog food this month—where do you look?"*
3. *"You want to book a low-cost spay appointment for your cat."*
4. *"You want to temporarily care for kittens before they're adopted."*
5. *"Your employer wants to sponsor a shelter event or program."*
6. *"You want to buy bags of cat litter for the shelter instead of donating cash."*
7. *"You need to confirm county rabies vaccination requirements."*
8. *"Someone told you to download a shelter form from the website."*

If a task drops below ~75–80% direct success—or pulls split first clicks between two menus—either relabel the parent category using words participants gave in the card sort, or add an intentional secondary link (for example, keeping **Wishlist** in *Get Involved* while surfacing it prominently on the **Donate** page).
