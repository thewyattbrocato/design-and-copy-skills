### Honest verdict: keep it mostly as is

This navigation **does not need an overhaul**. It is already stronger than most HOA/condo portals:

- **Right size:** 5 primary links is easy to scan, fits cleanly on desktop, and doesn't crowd the header.
- **Task-based labels:** Every top-level item maps directly to something residents actually come to do, rather than board/management jargon.
- **Clean hierarchy:** Keeping the 5 document types in a local sidebar under `Documents & Rules` avoids mega-menus and leaves room to grow (e.g., insurance certificates or reserve studies) without bloating the top bar.
- **Readable URLs:** `/dues`, `/maintenance`, `/amenities`, and `/announcements` are short, predictable, and easy to paste into resident emails.

If the board says it needs to be "modernized," the friction is much more likely **visual polish, mobile behavior, PDF searchability, or login/payment flow** than the information architecture itself. A light styling and mobile-behavior refresh will usually satisfy them without forcing residents to relearn where everything lives.

---

### Small tweaks that genuinely improve findability

1. **Clarify `Emergency Contact` (the biggest real ambiguity)**
   - Sitting in the top right next to `My Unit Profile` and `Sign Out`, residents can't tell whether this means *"who do I call at 2 a.m. for a pipe burst?"* or *"the personal emergency contact on file for my unit."*
   - If it's the **property's** after-hours/emergency line, rename it **`Emergency Info`** (or `24/7 Emergency`).
   - If it's the **resident's** personal contact, move it inside **`My Unit Profile`** and keep the utility bar for account actions only.

2. **Group `My Unit Profile` and `Sign Out` into one account menu**
   - Replacing two separate utility links with a single control (e.g., resident name, unit number, or **`Account`**) opening to `My Unit Profile` and `Sign Out`:
     - Separates urgent `Emergency Info` from routine account links so it stands out in a crisis.
     - Reduces clutter in the header and makes accidental `Sign Out` clicks less likely on touch devices.

3. **Give `/documents` its own landing page instead of pointing `Documents & Rules` straight to `/documents/bylaws`**
   - Every other top-bar item goes to a section root; `/documents/bylaws` drops straight into one sub-page. If a resident lands there (especially on mobile where a sidebar is often collapsed or pushed below the content) or trims the URL back to `/documents`, they can miss `Meeting Minutes`, `Annual Budgets`, or `Pool & Gym Rules`.
   - Make **`/documents`** the default target for `Documents & Rules`—a simple index listing the 5 categories (with a search box if you have one)—and keep the child URLs consistent:
     - `/documents/bylaws` *(keep as is so existing email links and bookmarks don't break)*
     - `/documents/architectural-guidelines`
     - `/documents/pool-gym-rules` *(or `/documents/amenity-rules` if renamed—see below)*
     - `/documents/meeting-minutes`
     - `/documents/annual-budgets`

4. **Shorten two top-bar labels (and check two conditional ones)**
   - `Maintenance Requests` → **`Maintenance`**: shorter, matches `/maintenance`, and covers checking existing ticket status/history—not just submitting a new one.
   - `Amenity Booking` → **`Amenities`**: shorter, matches `/amenities`, and covers hours/availability as well as booking.
   - `Pay Dues` → keep as is if paying is truly the main job; if residents also visit for ledger history, statements, or autopay setup, **`Dues & Billing`** sets clearer expectations.
   - `Pool & Gym Rules` → keep as is if the pool and gym are the only shared spaces with rules; if there's also a clubhouse, deck, BBQ area, or guest suite, rename to **`Amenity Rules`** so those rules don't feel missing.

5. **Cross-link rules instead of duplicating them in the nav**
   - Residents booking a space on `/amenities` often want the rules right there, and residents checking `/maintenance` sometimes need to know whether a change needs architectural approval.
   - Keep `Documents & Rules` as the single home in the nav, and add a plain inline link to the relevant rule page from `/amenities` (and to `Architectural Guidelines` from `/maintenance`, if applicable).

6. **Make active states and the mobile `Documents & Rules` sidebar unmistakable**
   - Ensure both the top bar and local sidebar show a clear current-page state (`aria-current="page"` plus obvious visual contrast, not just subtle color).
   - On phone/tablet widths, render the `Documents & Rules` sidebar as a visible section list or picker *above* the page content—not tucked at the bottom below a long document.

---

### Polished structure (at a glance)

| Area | Current | Polished |
|---|---|---|
| **Logo** | *(presumably links home)* | `Sycamore Ridge` logo links to the portal home/dashboard (don't spend a 6th nav slot on "Home") |
| **Primary top bar** | Pay Dues · Maintenance Requests · Amenity Booking · Documents & Rules · Announcements | Pay Dues *(or Dues & Billing)* · Maintenance · Amenities · Documents & Rules · Announcements |
| **Utility (top right)** | Emergency Contact · My Unit Profile · Sign Out | Emergency Info *(if building contact)* · Account menu ▾ (`My Unit Profile`, `Sign Out`) |
| **Documents sidebar** | Bylaws & CC&Rs · Architectural Guidelines · Pool & Gym Rules · Meeting Minutes · Annual Budgets | Same 5 items and order *(broaden `Pool & Gym Rules` to `Amenity Rules` only if other spaces exist)* |
| **URLs** | `/dues`, `/maintenance`, `/amenities`, `/documents/bylaws`, `/announcements` | `/dues`, `/maintenance`, `/amenities`, **`/documents`** *(with child routes including `/documents/bylaws`)*, `/announcements` |

---

### What *not* to change

- **Don't add a "Home" link** to the top bar—let the portal logo/name handle that.
- **Don't turn `Documents & Rules` into a mega-menu** or promote sub-items to the top bar; 5 top-level items is already ideal.
- **Don't duplicate items** across top bar and sidebar just to "help people find them."
- **Don't rename existing URLs** without permanent redirects—old board emails and resident bookmarks still point to them.
- **Don't reorder the document sidebar** purely on aesthetics. The current flow (governing rules → everyday rules → minutes & budgets) is logical; only move `Meeting Minutes` or `Annual Budgets` higher if usage or resident feedback shows they're checked much more often.

### Before reporting back to the board

It helps to separate **navigation** from **everything else** with one quick check: ask 3–5 residents to find last month's meeting minutes, check pool rules, and submit a maintenance request. If they get there effortlessly, you have concrete evidence to recommend keeping the structure, shipping the small tweaks above, and putting any redesign budget toward visual polish, mobile ergonomics, or document search instead.
