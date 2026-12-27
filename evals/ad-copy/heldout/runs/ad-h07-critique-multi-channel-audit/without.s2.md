### Findings (ranked by risk and wasted spend)

1. **Blocker — LinkedIn Sponsored Ad | CTA: `'Download Whitepaper'` → Pricing Calculator page**
   - **What breaks:** The button promises a downloadable whitepaper, then drops the reader onto a **Pricing Calculator**. That breaks ad-to-page continuity, misleads the click, and wastes high-cost LinkedIn clicks on immediate bounces. Nothing in the ad mentions pricing, cost, or estimating.
   - **Fix:** Switch `'Download Whitepaper'` to a native LinkedIn CTA that matches a calculator (e.g., `'Get Quote'` or `'Learn More'`, depending on your campaign objective) and rewrite the ad to set up the calculator before the click.

2. **Blocker — LinkedIn Sponsored Ad | Intro text & Image headline**
   - **Quoted:** `'Unlock next-gen synergy for enterprise workforce compliance and digital transformation across your job sites.'` / `'Modernize Payroll'`
   - **What breaks:** Two separate failures. First, `'enterprise'` targets the wrong buyer—Silverton is built for **construction subcontractors**, so small/mid-size subs bounce and enterprise buyers waste budget. Second, the intro text (109 chars) never uses the word **payroll** and is pure buzzword soup (`'Unlock'`, `'next-gen'`, `'synergy'`, `'digital transformation'`). `'Modernize Payroll'` fails the glance test alone—a rival could sign both lines unchanged.
   - **Rewrite (intro text, 132 chars — fits before mobile truncation):**
     `Payroll software for construction subcontractors, with certified payroll. Estimate your cost with our pricing calculator ([inputs]).`
   - **Rewrite (image headline, 29 chars):**
     `Subcontractor Payroll Pricing`

3. **Blocker — Google Search RSA | All 4 headlines shown exceed the 30-character hard limit**
   - **Quoted:**
     - `'Best Construction Payroll Software Now'` (38 chars — 8 over)
     - `'#1 Rated Subcontractor Payroll App'` (34 chars — 4 over)
     - `'Save Time With Construction Payroll'` (35 chars — 5 over)
     - `'Construction Payroll Made Effortless'` (36 chars — 6 over)
   - **What breaks:** Google Search RSA headlines have a hard **30-character limit**. None of these four can save or serve verbatim in a standard RSA—either these are drafts that don't match what's live, or the live account has different text you haven't audited. Separately, `'Best'` and `'#1 Rated'` are unsubstantiated superlatives (`needs a source on file`: named third party, date, and scope), `'Now'` and `'Made Effortless'` are filler, and every headline could carry a rival's name unchanged.
   - **Rewrites (strictly ≤30 chars, distinct angles):**
     - `Subcontractor Payroll Software` (30 chars)
     - `Run Certified Payroll` (21 chars)
     - `Save [X] Hrs/Wk on Payroll` (26 chars — replace with a measured typical figure or swap for `Built for Subcontractors`, 24 chars)
     - `Estimate Your Payroll Cost` (26 chars — matches your existing Pricing Calculator)
   - *Note:* Re-count after filling `[X]` and avoid pairing `'Run Certified Payroll'` with a description that repeats the same phrase, or pin one category+audience headline.

4. **Blocker — Meta Feed Ad | Unsubstantiated savings, absolute claim, and condition-free guarantee**
   - **Quoted:** `'Silverton Payroll fixes everything. Save 12 hours every single week—guaranteed, or your money back.'`
   - **What breaks:** `'fixes everything'` is an impossible absolute that breaks credibility. `'Save 12 hours every single week'` states an exact, universal outcome with no basis, scope, date, or typical range (`needs a source on file`). `'guaranteed, or your money back'` gives no conditions, timeframe, remedy mechanics, or claim path beside the promise.
   - **Fix:** Cut `'fixes everything'`. Either substantiate the time saved and put guarantee terms directly beside the claim, or drop the guarantee until ops approves terms.

5. **Blocker / Major — Meta Feed Ad | Fear opener, personal-attribute risk, and wasted first 125 chars**
   - **Quoted:** `'In today's fast-paced construction industry, managing your back office is harder than ever. Are you stressed out by IRS audits and falling behind on your payroll taxes?'`
   - **What breaks:** The opening sentence burns **91 characters** on a dead warm-up cliché. Combined with the next line, the entire first **125 characters** before Meta's `"See more"` cutoff read:
     `"In today's fast-paced construction industry, managing your back office is harder than ever. Are you stressed out by IRS audit"`
     A subcontractor never sees *payroll*, *subcontractors*, or what Silverton does before truncating. Worse, asking `'Are you stressed out by IRS audits and falling behind on your payroll taxes?'` uses shame/dread with no documented risk scale or remedy, and risks flagging Meta's ad rules against asserting or implying a viewer's personal financial/tax troubles.
   - **Rewrite (primary text, 128 chars without guarantee / 189 chars with guarantee — core value prop front-loaded):**
     `Built for construction subcontractors running certified payroll. Cut [typical hrs/wk, basis, date] from weekly back-office work.`
     *(Add only if backed and approved:)* `[X-day] money-back guarantee: [conditions and how to claim].`

6. **Major — Google Search RSA | Unsourced social proof and empty qualifiers in description**
   - **Quoted:** `'Run certified payroll fast and easy. Trusted by thousands of builders everywhere.'` (81 chars — within Google's 90-char cap)
   - **What breaks:** `'Trusted by thousands of builders everywhere.'` has no count, source, date, or scope (`needs a source on file`), and `'builders'` blurs the audience vs. construction subcontractors. `'fast and easy'` says nothing concrete about how or why.
   - **Rewrite (78 chars — re-count after replacing bracket):**
     `Run certified payroll for construction subcontractors. [Verified count, date].`
     *(If no verified count exists, cut the second sentence rather than guessing.)*

7. **Major — Meta Feed Ad | Headline wastes the highest-visibility slot**
   - **Quoted:** `'Silverton Payroll'` (17 chars)
   - **What breaks:** Your Page Name already shows Silverton Payroll above the ad. Repeating the brand name to a cold feed reader fails the glance test—it doesn't say what the product does, who it's for, or why to click.
   - **Rewrite (26 chars):**
     `Certified Payroll for Subs`

8. **Minor — Meta Feed Ad | Generic CTA**
   - **Quoted:** `'Learn More'`
   - **What breaks:** Tells the reader nothing about what happens after the click—especially disconnected from a bold guarantee offer.
   - **Fix:** Match the literal action on the destination page (not supplied here)—e.g., `'Get Quote'` / `'See Pricing'` if it lands on the Pricing Calculator, or the exact step the page offers.

**Also noticed:** Audience labels drift across all three channels (`'builders'`, `'construction industry'`, `'enterprise'`) instead of sticking to **construction subcontractors**; and showing only **4 of 15** Google RSA headlines leaves the algorithm starved unless you fill the other 11 slots with distinct angles (brand, certified payroll, pricing calculator, payroll-tax workflow, verified proof, verified guarantee terms).

---

### What works (keep these)

- **Google Description phrase:** `'Run certified payroll'` — the single concrete, category-specific job your buyers recognize.
- **Meta domain cues:** referencing `'back office'` and `'payroll taxes'` — right problem territory, just wrapped in fear and warm-up filler.
- **LinkedIn destination & phrase:** the **Pricing Calculator** page itself (stronger, higher-intent conversion asset than a generic whitepaper once the ad names it) and `'across your job sites'` (construction context, just buried in jargon).

---

### Fix order (before spending the next $3,000)

1. **Fix or pause LinkedIn's CTA mismatch and `'enterprise'` buzzword copy** — *small effort* (stops paying LinkedIn CPCs for bounces and wrong-size leads).
2. **Audit live Google RSA character counts, pull `'Best'` / `'#1 Rated'` / `'thousands'` unless sourced, and fill remaining headline slots** — *small to medium effort* (ensures valid ads and real angle diversity).
3. **Strip Meta's `'fixes everything'`, unsourced `'12 hours'`, condition-free guarantee, and IRS fear/warm-up opener** — *small effort* (cuts policy risk and fixes the first 125 chars).
4. **Replace Meta's `'Silverton Payroll'` headline and align its CTA with its destination** — *small effort* (makes cold-feed ads readable at a glance).
5. **Verify landing-page continuity and lock one audience term (`construction subcontractors`) across all 3 ads** — *medium effort* (confirms each landing page repeats the exact ad promise and any verified proof/terms).

---

### Notes
- *Not reviewed:* the other 11 Google RSA headlines and 3 descriptions, all ad visuals/videos, targeting, Google/Meta landing pages, the Pricing Calculator page itself, and conversion/CPA data.
- *Have these claims checked before running:* `'Best'`, `'#1 Rated'`, `'Trusted by thousands'`, `'Save 12 hours every single week'`, `'guaranteed, or your money back'`, and Meta's IRS-audit/payroll-tax phrasing (platform policy and substantiation rules vary and change; this isn't legal review).
