Ranked from highest scope-creep and delivery risk down to phrasing polish.

---

### 1. Critical — Unbounded Scope & Missing Change Control
**Weak lines:** `"localize the web app"` and `"All translations and layout adjustments are included."`

**Why it fails:**
- **No content inventory or freeze:** "All translations" covers no baseline word/string count, file format, repo/branch, or string-freeze date. Any copy added or edited before launch automatically falls inside scope.
- **Blurred i18n vs. translation:** Doesn't state whether the app is already internationalized (externalized strings, ICU placeholders, pluralization, locale-aware dates/numbers/currencies/sorting). If strings are hardcoded, Vendor is implicitly signing up for front-end/back-end refactoring.
- **"All ... layout adjustments" is a blank check:** Doesn't separate minor CSS fixes for text expansion and RTL mirroring from component redesigns, new responsive breakpoints, PDF/image-text recreation, or layout bugs that already existed in the source language.
- **No exclusions or revision cap:** Doesn't exclude legal/ToS text, emails, help docs, SEO metadata, third-party widgets, user-generated content, or native mobile apps, nor cap revision rounds.

**Concrete fixes:**
- Attach a **baseline string inventory** (file formats, source locale, exact word/string count, repo/branch/commit, and string-freeze date).
- State explicitly whether **i18n engineering** is Client-completed prerequisite or Vendor scope, and list **in-scope vs. out-of-scope content** (UI strings vs. docs, emails, legal, marketing pages, embedded graphics, third-party embeds, UGC).
- Bound **"layout adjustments"** to agreed UI overflow/truncation/RTL CSS fixes across a defined browser/viewport matrix—explicitly excluding redesigns and pre-existing source-language bugs.
- Cap **revision rounds** (e.g., `[N]` rounds of linguistic review and `[N]` post-integration visual QA passes) and route post-freeze strings or extra rounds through a **written change order** adjusting timeline and fees.

---

### 2. Critical — Open-Ended Client Dependencies & No Schedule Protection
**Weak line:** `"Client will provide feedback whenever convenient."`

**Why it fails:**
- Creates a direct deadlock: Vendor can't finish or hit launch while waiting indefinitely for Client input, yet has no documented SLA, escalation, or day-for-day schedule relief.
- Allows **fragmented, contradictory feedback** from multiple stakeholders arriving out of sequence, triggering repeated re-translation and re-QA.

**Concrete fixes:**
- Set a **feedback SLA** (e.g., `[N]` business days from delivery of each batch/staging link) and require **one consolidated feedback log** from a named Client approver.
- Add a **schedule-adjustment clause:** each business day of Client delay (feedback, glossary approval, string freeze, or staging access) extends affected milestones day-for-day, with a defined pause/remobilization rule after `[N]` business days of inactivity.
- Specify a **deemed-acceptance or escalation rule** (e.g., unanswered minor comments proceed after written notice; launch sign-off still requires explicit confirmation or formal escalation).

---

### 3. High — Unspecified Locale Specs & Hidden Arabic RTL/BiDi Complexity
**Weak line:** `"into French, German, and Arabic"`

**Why it fails:**
- **Ambiguous regional variants & tone:** Doesn't specify BCP 47 locales (e.g., French in France vs. Canada; German in Germany vs. Austria/Switzerland; Modern Standard Arabic vs. regional variant), formality/register (`tu`/`vous`, `du`/`Sie`), gender-neutrality rules, numeral system (Western vs. Eastern Arabic digits), or calendar format (Gregorian vs. Hijri).
- **Arabic isn't "just another language":** Right-to-left (RTL) mirroring, bidirectional (BiDi) mixed-direction strings (URLs, emails, phone numbers, brand names, code tokens), directional icon flipping, Arabic webfont rendering/line-height, and Arabic's 6 CLDR plural categories (vs. 2 in English) carry distinct engineering and QA effort.
- **Unspecified translation process:** Doesn't distinguish human translation + separate native editor + in-context LQA from machine translation post-editing (MTPE).

**Concrete fixes:**
- Name exact **locale tags** (e.g., `[fr-FR / fr-CA]`, `[de-DE / de-AT / de-CH]`, `[ar-SA / MSA]`), register/tone rules, numeral/date/currency conventions, and approved **glossary + style guide** (or assign creation of both as an explicit deliverable with Client sign-off before translation starts).
- Call out **Arabic RTL/BiDi requirements** as a separate workstream/checklist (CSS logical properties/mirroring, BiDi isolation, directional icons, webfont licensing/fallbacks, and pluralization testing).
- Specify the **translation workflow** (e.g., human translation vs. MTPE, independent editing, and in-context linguistic QA on staging).

---

### 4. High — Unmeasurable Acceptance Criteria & Undefined Launch Gate
**Weak line:** `"in a polished, native-feeling manner ready for launch."`

**Why it fails:**
- "Polished," "native-feeling," and "ready for launch" are subjective judgments, not testable pass/fail criteria. Either party can stall sign-off indefinitely over stylistic preference.
- Doesn't clarify whether **"ready for launch"** means handing over translated files, completing staging LQA, or deploying to production.

**Concrete fixes:**
- Replace subjective terms with a **written acceptance standard**: agreed LQA defect rubric (e.g., zero unresolved Critical/Major truncation, BiDi, placeholder, or mistranslation errors), passing functional smoke tests on specified locales/viewports/browsers, and conformance with the Client-approved glossary/style guide.
- Separate **linguistic/functional errors** (fixed within scope) from **stylistic preference changes** (capped or handled via change order).
- Define **completion** explicitly (e.g., signed-off staging build or merged PR to `[branch]`, with production release owned by Client unless stated otherwise).

---

### 5. Medium — Missing Roles, Environments, Assets, and Data Hygiene
**Weak lines:** `"Vendor will ... localize the web app"` and `"All ... are included."`

**Why it fails:**
- **No RACI:** Unclear who extracts/re-imports strings, manages the TMS/repo, provides staging environments and test accounts, fixes broken dynamic placeholders, runs regression QA, and pushes to production.
- **No asset/data boundaries:** Doesn't say who owns the resulting **translation memory (TM)** and glossary, who supplies licensed webfonts, or whether staging contains production PII (triggering confidentiality/security obligations).

**Concrete fixes:**
- Add a brief **responsibility split** (string extraction, TMS/repo integration, staging deployment, defect fixing, regression QA, production launch).
- Name the **test matrix** (supported browsers, OS, and desktop/mobile breakpoints).
- State **deliverable ownership** (TM, glossary, style guide transfer to Client upon final payment) and require **anonymized/non-production data** in staging environments (plus applicable NDA/security terms).

---

### 6. Low — Phrasing Polish
**Weak words:** `"smoothly"`, `"polished"`, `"native-feeling"`

**Why it fails:** Pure filler adjectives that add no enforceable obligation once items 1–4 are defined—and `"smoothly"` in particular invites disputes over routine iteration noise.

**Concrete fix:** Delete them and let the workflow, SLA, and LQA acceptance rubric carry the meaning.

---

### Drop-In Replacement Draft

> Vendor will localize the `[web app name]` web application (branch/commit `[ref]`) from `[source locale]` into `[locale tags, e.g., fr-FR, de-DE, ar-SA]` using `[translation workflow, e.g., human translation + independent review + in-context LQA]`, covering the externalized UI string files (`[format]`, baseline cap of `[N]` source words, string freeze on `[date]`). Included scope covers translation, `[N]` review rounds, glossary/style-guide adherence, Arabic RTL/BiDi layout verification, and CSS layout adjustments for text expansion and mirroring across `[browsers/viewports]`. Excluded unless added by written change order: i18n refactoring of hardcoded strings, redesigns, pre-existing source-language bugs, `[legal/docs/emails/marketing/embedded images/third-party widgets/UGC]`, post-freeze copy, and production deployment (owned by `[Client/Vendor]`).
>
> Client will provide glossary/style-guide approval, anonymized staging access, and one consolidated feedback log from `[named approver]` within `[N]` business days of each delivery. Each business day of Client delay extends dependent milestones day-for-day; delays exceeding `[N]` business days may trigger a pause and remobilization schedule.
>
> Work is accepted upon Client sign-off against the agreed acceptance criteria: zero unresolved `[Critical/Major]` linguistic, placeholder, BiDi, or layout defects in the staging build under `[agreed LQA rubric]`, and passing locale smoke tests across `[browsers/viewports]`. Stylistic preference changes outside the approved glossary or beyond `[N]` rounds require a written change order. Translation memory and glossary assets become Client property upon `[milestone/final payment]`.

*(Brackets mark terms you should fill in before signing; no pricing or vendor specifics are assumed.)*
