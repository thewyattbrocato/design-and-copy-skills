This excerpt is high-risk as written: it binds Vendor to uncapped translation and engineering work, sets no objective pass/fail bar, and gives Client an unlimited review clock. (The excerpt contains no prices, word counts, or dates, so there is no budget math to reconcile yet—every commercial term below stays as a `[TBD: ...]` placeholder.)

### What already works
- It names the product type (`"web app"`) and the three target language families (`"French, German, and Arabic"`), giving a starting point for scoping.
- It flags that both linguistic translation and UI layout adjustment are part of the job, even though neither is bounded yet.

---

### Ranked risks (biggest gaps first, phrasing polish last)

1. **Uncapped translation and engineering scope — Critical (Scope Creep)**
   - **Weak line:** `"All translations and layout adjustments are included."`
   - **Risk:** `"All"` creates open-ended fixed-scope exposure across two very different workstreams:
     - *Surface area:* No word/string/screen count or content freeze. Without boundaries, this can be read to cover marketing pages, transactional emails, PDFs/invoices, error messages, help docs, legal copy, metadata, alt text, text baked into images/SVGs, and dynamic or user-generated content.
     - *Engineering & RTL complexity:* `"Layout adjustments"` silently absorbs major frontend work—especially **Arabic right-to-left (RTL)** mirroring (flipped navigation, directional icons, bidirectional mixed-script strings, Arabic font fallback, numerals) and **German** text expansion (longer compound words overflowing buttons, nav bars, and tables), plus **French** diacritics and non-breaking punctuation/spacing. It also leaves unclear whether the app is already internationalized (externalized string keys, pluralization, locale switcher) or requires refactoring hardcoded text.
   - **Fix:** Replace `"All"` with a numbered, frozen inventory (`[TBD: repo/branch, string or word count, included screens/flows]`), add explicit **Exclusions** (i18n architecture refactoring, unlisted emails/PDFs/help/marketing/legal copy, image recreation, SEO research, third-party/font license fees, post-launch updates), and anchor scope to a **source-string freeze date**.

2. **Subjective, unmeasurable acceptance criteria — Critical (Sign-Off & Dispute Risk)**
   - **Weak line:** `"...in a polished, native-feeling manner ready for launch."`
   - **Risk:** `"Polished"`, `"native-feeling"`, and `"ready for launch"` are unenforceable opinions. Client can reject completed work indefinitely over stylistic preference or delay acceptance for unrelated launch blockers (third-party services, missing legal copy, pre-existing app bugs). There is no distinction between objective defects and preference rewrites, and no cap on revision rounds.
   - **Fix:** Define concrete deliverables (resource files plus staging build), pass/fail verification checks (zero untranslated keys from the frozen set, glossary/tone-guide adherence, no clipping/overlap/horizontal overflow at `[TBD: browsers, viewports, devices]`, verified Arabic RTL checks), a finite revision cap (`[TBD: N rounds]`) tied to the approved glossary/style guide, and whether in-country native linguistic QA (LQA) and accessibility testing are included or excluded.

3. **Open-ended client review timeline — Critical (Schedule & Margin Risk)**
   - **Weak line:** `"Client will provide feedback whenever convenient."`
   - **Risk:** Client can stall reviews indefinitely, force repeated context-switching, or submit late conflicting edits from multiple stakeholders with no schedule shift or added fee.
   - **Fix:** Name one designated Client approver (`[TBD: role/name]`), set a firm window (`[TBD: N business days]` from staging delivery) for one consolidated written defect list, state that delayed feedback shifts downstream dates day-for-day (with pause/remobilization handling past `[TBD: N business days]`), and add a clear **deemed-acceptance** rule (or explicit schedule pause) if feedback misses the window.

4. **Missing locale variants, formatting rules, and linguistic inputs — High (Rework Risk)**
   - **Weak line:** `"...localize the web app into French, German, and Arabic..."`
   - **Risk:** Languages are not locales. French (`fr-FR` vs. `fr-CA`), German (`de-DE` vs. `de-CH`; formal *Sie* vs. informal *du*), and Arabic (Modern Standard Arabic vs. regional dialects such as `ar-SA` or `ar-EG`, numeral system, calendar) differ in spelling, punctuation, tone, and formatting. Leaving date/time/currency/number/pluralization rules and glossary/translation memory (TM) unspecified invites full-language rework late in delivery.
   - **Fix:** Specify exact BCP 47 locale tags (`[TBD: French locale]`, `[TBD: German locale]`, `[TBD: Arabic locale]`), explicitly state whether locale formatting (dates, times, numbers, currencies, plurals) is in scope, and lock glossary, tone/register guide, and TM inputs before translation begins.

5. **No client dependencies, environment assumptions, or change control — High (Delivery Blocker)**
   - **Weak line:** *Missing entirely from the excerpt.*
   - **Risk:** Translators and engineers cannot work accurately without UI context/screenshots (short strings like `"Save"` or `"Post"` are ambiguous out of context), staging/repo access, or licensed Arabic/Latin webfonts. Without a written change-order clause, mid-project feature additions, extra locales, or late source-string edits either erode margin silently or trigger billing disputes.
   - **Fix:** Add explicit **Client obligations** (with day-for-day schedule slip for late inputs) and a bilateral **written change-order gate** prohibiting out-of-scope work before scope, fee impact, and schedule impact are signed off in writing.

6. **Vague filler phrasing — Low (Phrasing Polish)**
   - **Weak line:** `"Vendor will smoothly localize..."`
   - **Risk:** `"Smoothly"` adds zero enforceable meaning. It is cosmetic compared to the five structural gaps above—cut it after fixing scope, acceptance, review timing, locales, and change control.

---

### Recommended fix order
1. Lock the **source inventory, exclusions, content freeze, and exact locale tags** (Risks 1 & 4).
2. Add **Client obligations** and **environment/i18n assumptions** (Risk 5).
3. Replace subjective wording with **observable acceptance checks, revision cap, review SLA, and deemed acceptance** (Risks 2 & 3).
4. Add **written change control** (Risk 5), then delete `"smoothly"` (Risk 6).

---

### Concrete replacement clause

In scope: Vendor will localize the web app UI specified in [TBD: repo/branch and screen/flow list], up to [TBD: exact source word or string count] frozen as of [TBD: content freeze date], into three target locales: [TBD: French BCP 47 tag, e.g., fr-FR or fr-CA], [TBD: German BCP 47 tag, e.g., de-DE or de-CH, plus formal/informal register], and [TBD: Arabic BCP 47 tag or Modern Standard Arabic, plus numeral/calendar convention]. Work includes translating the frozen externalized UI string files, applying [TBD: Client-approved glossary/style guide], [TBD: include/exclude locale formatting for dates, times, numbers, currencies, and plurals], and implementing front-end layout adjustments required to prevent truncation, overlap, or broken directional flow across [TBD: target browsers, viewports, and devices], including right-to-left (RTL) mirroring and bidirectional text handling for Arabic. Deliverables are the translated resource files in [TBD: format/repository path] and a deployed staging build for review.

Out of scope (unless added by Change Order): refactoring hardcoded strings or building an internationalization framework; translating source strings added or edited after the freeze date; marketing pages, transactional emails, PDFs, help/documentation content, legal/privacy copy, SEO metadata, user-generated content, or text embedded in images/SVGs; creating or licensing third-party fonts, plugins, or translation management software; native in-country legal/regulatory review; [TBD: include/exclude accessibility audit]; and post-handoff maintenance or production launch operations.

Client obligations and assumptions: The web app is already externalized for localization and supports [TBD: specified fonts/RTL framework]. By [TBD: input due date], Client will supply staging/repository access, frozen source files, UI screenshots or staging context for ambiguous strings, approved brand glossary/register rules, any existing translation memory, and any required licensed webfonts. Late or incomplete Client inputs shift affected milestones day-for-day.

Acceptance, review window, and revisions: Deliverables are accepted when (a) 100% of strings in the frozen source set are populated in the target locales with no missing keys, (b) terminology matches the approved glossary, and (c) listed screens render on staging at [TBD: target browsers/viewports] with no clipping, overlap, horizontal overflow, or Arabic RTL mirroring defects. Client will designate one approver ([TBD: name/role]) to submit one consolidated written defect list within [TBD: N business days] of staging delivery. Fee includes up to [TBD: N] consolidated revision round(s) limited to defects against the approved glossary and acceptance criteria; stylistic rewrites beyond those rounds are out of scope. If no consolidated feedback arrives within [TBD: N business days], the deliverables are [TBD: deemed accepted / paused pending written sign-off, with schedule adjusted day-for-day].

Change control: Any request outside the frozen scope—including additional strings, locales, surfaces, post-freeze edits, i18n refactoring, or extra revision rounds—requires a written change order documenting scope, schedule impact, and fee impact ([TBD: fee basis/rate reference]). Vendor will not begin out-of-scope work until both parties approve the change order in writing.

*Note: Before signing, confirm payment terms, IP/font licensing, liability caps, termination, and indemnity wording with qualified legal counsel or your governing master services agreement.*
