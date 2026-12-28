### What works today

- The top bar stays compact at five menus covering 26 total items, so visitors are not scanning a sprawling row of links.
- Most leaf labels use plain, concrete wording (`Adopt a Dog`, `Adopt a Cat`, `Lost & Found Pets`, `Surrender a Pet`, `Spay/Neuter`, `Pet Food Pantry`, `Adoption Fees`, `Shelter Locations`, `Contact`). The core failure is how items are grouped and named at the top level, not cryptic destination names.
- `Veterinary Services` already approximates a real visitor task area (clinic care), even though booking is missing from it and educational articles are mixed in.

---

### What is broken (ranked worst-first by user-finding impact)

1. **Top-level labels mirror internal departments, not visitor tasks.**
   `Operations & Intake`, `Advancement & Community`, and `Administration` force visitors to guess which staff team owns their need. Nobody visits a humane society thinking "Advancement" to adopt a dog, "Operations & Intake" to report a lost pet, or "Administration" to foster. High-urgency, everyday actions disappear behind bureaucratic labels with no information scent.
2. **Core visitor journeys are split across unrelated menus.**
   - **Adoption** is split between `Advancement & Community` (`Adopt a Dog`, `Adopt a Cat`) and `Resources & Misc` (`Adoption Fees`).
   - **Clinic booking and services** are split between `Veterinary Services` (`Vaccination Clinics`, `Microchips`, `Spay/Neuter`) and `Operations & Intake` (`Clinic Appointments`).
   - **Getting involved** is spread across three menus: `Volunteer Shifts` (`Operations & Intake`), `Foster Application` (`Administration`), and `Events` (`Advancement & Community`).
   - **Giving** is split between `Donate` and `Corporate Sponsorships` (`Advancement & Community`) and `Wishlist` (`Resources & Misc`).
   - **Pet-owner support** is scattered across `Operations & Intake` (`Lost & Found Pets`, `Surrender a Pet`) and `Advancement & Community` (`Pet Food Pantry`).
3. **`Resources & Misc` is a catch-all dumping ground.**
   It mixes adoption prerequisites (`Adoption Fees`), legal rules (`Rabies Laws`), material giving (`Wishlist`), media assets (`Press Kit`), general Q&A (`FAQs`), and unnamed downloads (`Forms`). Calling a bucket `Misc` guarantees guess-and-check browsing.
4. **Institutional, governance, and B2B links crowd the primary bar.**
   `Board of Directors`, `Financials`, `Careers`, `Corporate Sponsorships`, and `Press Kit` take prime navigation real estate alongside urgent public tasks like `Adopt a Dog` and `Lost & Found Pets`. Four of the five links inside `Administration` are low-frequency institutional items.
5. **High-frequency utility links are buried inside department dropdowns.**
   `Shelter Locations` (needed to visit any of the three regional shelters) is hidden under `Operations & Intake`, `Contact` sits inside `Administration`, and `Donate` is buried inside `Advancement & Community` rather than separated into a visible header utility area.
6. **Mixed organizing axes and format-based buckets appear inside groups.**
   `Senior Pet Care Articles` is an editorial format sitting inside a clinic-service menu (`Veterinary Services`). `Forms` groups destinations by file/input format rather than the job each form completes, forcing visitors to guess whether a form lives under `Forms` or beside its program (like `Foster Application`). And `Volunteer Shifts` implies scheduling for existing volunteers rather than welcoming prospective ones—just as `Foster Application` jumps straight to an application without signaling the foster program mentioned in your overview.

---

### Proposed top-level structure

This separates navigation into three clear layers—a **utility bar with a persistent giving button**, a **five-item task-based primary bar**, and a **structured footer** for institutional, B2B, and reference pages—keeping one canonical home for all 26 supplied items.

#### Header utility bar + primary action
- **Shelter Locations** *(hours, addresses, and directions for the three regional shelters)*
- **Contact**
- **Donate** *(visually distinct primary action button)*

#### Primary navigation (visitor tasks)
1. **Adopt**
   - `Adopt a Dog`
   - `Adopt a Cat`
   - `Adoption Fees`
   - *Contextual cross-link on the Adopt hub:* link to `Foster Application` ("Not ready to adopt? Foster a pet") rather than duplicating the page here.
2. **Lost & Found** *(direct top-level link—no dropdown)*
   - `Lost & Found Pets` *(kept visible on the first click for time-sensitive visitors rather than tucked inside a broader menu)*
3. **Low-Cost Clinic**
   - `Clinic Appointments` *(place first so booking is unmissable)*
   - `Spay/Neuter`
   - `Vaccination Clinics`
   - `Microchips`
   - *Contextual cross-link from `Vaccination Clinics` and `Clinic Appointments`:* deep-link to the matching county vaccination requirement inside `Rabies Laws`.
4. **Pet Help**
   - `Pet Food Pantry`
   - `Surrender a Pet`
   - `Senior Pet Care Articles`
5. **Get Involved**
   - `Volunteer Shifts` *(relabel to **Volunteer** if the destination welcomes new volunteers too, with shift scheduling inside; keep the page heading matched to the link)*
   - `Foster Application` *(relabel to **Foster** if program details sit above the application, keeping link and heading aligned)*
   - `Wishlist` *(contextual cross-link from `Donate` as a supply-donation option)*
   - `Events`

#### Footer (governance, B2B, and reference)
- **About & Governance:** `Board of Directors`, `Financials`, `Careers`
- **Partners & Media:** `Corporate Sponsorships` *(also cross-linked from `Donate`)*, `Press Kit`
- **Info & Reference:**
  - `FAQs` *(embed task-specific questions inline on `Adopt`, `Low-Cost Clinic`, and `Pet Food Pantry`, keeping this as the general index)*
  - `Rabies Laws`
  - `Forms` *(keep each form linked directly from its task page; use this only as a lightweight printable index pointing to those same canonical forms)*

*(Repeat footer links to `Shelter Locations`, `Contact`, and `Donate` are fine if your layout needs them, as long as they point to the same canonical pages rather than separate copies.)*

**Item count check:** 3 utility items (`Shelter Locations`, `Contact`, `Donate`) + 15 primary items (3 under `Adopt`, 1 direct `Lost & Found`, 4 under `Low-Cost Clinic`, 3 under `Pet Help`, 4 under `Get Involved`) + 8 footer items (3 + 2 + 3) = **26 of 26 supplied items**, each with one canonical home.

---

### Ambiguous items and lightweight validation

This proposal is reasoned information-architecture judgment, not yet validated user behavior. **Before testing**, check whatever existing logs you already have: top internal searches, zero-result queries, back-and-forth menu paths, and recurring phone, email, or front-desk questions (for example, people calling to ask where to book vaccines or drop off supplies).

Skip testing obvious placements (`Adopt a Dog`, `Adopt a Cat`, `Board of Directors`, `Careers`, `Press Kit`) and focus a quick check on the genuinely contested items:

| Ambiguous item | Competing homes | Why it is contested |
| --- | --- | --- |
| `Foster Application` | `Get Involved` vs. `Adopt` | People may think of fostering as helping out alongside volunteering, or as bringing a shelter pet home. |
| `Wishlist` | `Get Involved` vs. grouped with `Donate` | In-kind supply giving sits between community participation and financial giving. |
| `Senior Pet Care Articles` | `Pet Help` vs. `Low-Cost Clinic` vs. footer `Info & Reference` | It currently sits under `Veterinary Services`; visitors looking for aging-pet guidance may think "medical/vet" instead of general support. |
| `Rabies Laws` | Footer `Info & Reference` vs. `Low-Cost Clinic` vs. `Pet Help` | It is a legal rule (footer), yet most visitors need it while checking vaccination requirements (clinic) or local ownership rules (pet help). |
| `Surrender a Pet` | `Pet Help` vs. a distinct intake/rehoming cue | Pairing `Surrender a Pet` with `Pet Food Pantry` can feel jarring—one helps people keep pets, the other ends ownership—so verify whether `Pet Help` scents clearly for both. |
| `Events` | `Get Involved` vs. `Adopt` (if mostly adoption fairs) | Placement depends on whether visitors expect fundraisers and community nights or weekend meet-and-greets. |

#### Smallest useful checks

1. **Hybrid card sort** (conceptual grouping): Test the six contested items mixed with a handful of clear anchors (`Adopt a Dog`, `Spay/Neuter`, `Pet Food Pantry`, `Volunteer Shifts`) against the proposed top-level buckets, allowing participants to suggest a missing group or rename.
   - *Guardrail:* Never reuse a contested item's exact name as a bucket label (avoid labels like `Foster & Volunteer`, `Donate & Wishlist`, or `Senior Care & Vet`), or the sort trivially primes the answer. Watch for near-even splits where two buckets collide.
2. **Tree test** (actual findability in a plain-text clickable tree with no styling): Run realistic prompts that **never repeat the target label**, comparing competing placements directly (for example, `Foster Application` under `Get Involved` vs. `Adopt`; `Rabies Laws` in footer `Info & Reference` vs. `Low-Cost Clinic`; `Senior Pet Care Articles` under `Pet Help` vs. `Low-Cost Clinic`). Example prompts:
   - *Foster Application:* "You can't adopt permanently right now, but you have room to house a dog temporarily while it waits for a forever home. Where would you apply?"
   - *Wishlist:* "You have unopened kibble and clean towels to drop off. Where would you check what supplies the shelters need?"
   - *Senior Pet Care Articles:* "Your 13-year-old dog is slowing down on walks and you want tips on keeping an aging pet comfortable at home. Where would you look?"
   - *Rabies Laws:* "You moved to the county and want to know whether local rules require vaccines against fatal bite-transmitted disease for an indoor cat. Where would you check?"
   - *Surrender a Pet:* "Your lease changed and you can no longer keep your cat. Where would you start the process of turning her over to the shelter?"
   - *Events:* "You want to see whether there are any weekend meet-and-greets or fundraisers this month. Where would you look?"
3. **Practical decision rule (set before testing):** Measure task success, directness (no backtracking), and first-click distribution—reporting small qualitative runs as raw counts (e.g., *n of N*), not percentages, since small samples catch gross confusion rather than proving small rate differences. Keep an item in its proposed canonical home when a clear majority reach it directly without competing wrong-branch clusters. If first clicks split closely between two branches, place the canonical home in the stronger branch on success and directness and add a clearly separated contextual cross-link from the runner-up (or tighten the parent label, as with `Pet Help`).
