### Ranked risks (highest delivery and scope-creep exposure first)

**1. Open-ended translation scope — Critical**
> `"localize the web app"` / `"All translations ... are included."`
- **Risk:** Zero volume cap, source boundary, or content freeze. The clause can pull in hard-coded strings, validation/error messages, transactional emails, PDFs/exports, legal/privacy pages, help docs, SEO metadata, embedded third-party widgets, text inside images, database or user-generated content, and copy added after kickoff. It also leaves locale variants, tone/register, and translation method undefined.
- **Fix:** Cap scope to `[TBD: file paths / repo / resource format]` and `[TBD: word or string count]` from `[TBD: source locale]` as of `[TBD: content-freeze date]`. Specify exact locale tags (`[TBD: e.g., fr-FR vs. fr-CA; de-DE vs. de-AT/CH; Modern Standard Arabic vs. regional dialect]`), register (`[TBD: formal/informal]`), and translation approach (`[TBD: human translation + native review / MTPE / transcreation]`). Explicitly exclude legal/regulatory text, user-generated content, third-party embeds, embedded graphic text, unextracted strings, and post-freeze copy changes.

**2. Unbounded engineering and RTL layout rework — Critical**
> `"... into French, German, and Arabic ... and layout adjustments are included."`
- **Risk:** Treats translation and engineering rework as an unlimited flat inclusion—especially risky with Arabic Right-to-Left (RTL) support and French/German text expansion/compound words. The clause does not say whether the app is already internationalized (externalized strings, locale routing, ICU/CLDR pluralization, CSS logical properties) or whether `"Vendor"` refactors source code vs. handing back translated files for Client engineers to integrate. It hides major effort around RTL mirroring, bidirectional (bidi) rendering for mixed Arabic/Latin text/URLs/numbers, directional icons, fonts/glyph fallback, date/currency/numeral conventions (Western vs. Eastern Arabic numerals), and responsive breakpoints.
- **Fix:** State whether the app is assumed internationalization-ready (i18n-ready) and define who commits code changes (Vendor PRs vs. translated resource-file handoff only). Bound layout adjustments to `[TBD: named views/templates]` across `[TBD: supported browsers, OS, and breakpoints]`, excluding i18n architecture refactoring, redesigns, third-party library swaps, image localization, and new font licensing unless explicitly listed. Spell out required Arabic RTL items (mirroring, bidi handling, icon direction, numeral/date/currency format, font support) as explicit yes/no inclusions.

**3. Unbounded client review timeline and feedback governance — Critical**
> `"Client will provide feedback whenever convenient."`
- **Risk:** Eliminates schedule accountability, stalls sign-off and invoicing indefinitely, forces indefinite team availability, and invites conflicting feedback from multiple stakeholders or late-stage rewrites after code has moved on.
- **Fix:** Require one designated Client approver to deliver one consolidated written feedback list within `[TBD: N business days]` of each staging/file delivery. Cap included revision rounds at `[TBD: N rounds]` and separate defect fixes (against the agreed glossary/spec) from subjective rewrites or new copy. Add a clear fallback: missing the review window pauses the schedule (shifting milestones day-for-day) or triggers deemed acceptance, with any remobilization handled via written change order.

**4. Unmeasurable acceptance criteria and implied launch guarantee — High**
> `"smoothly localize ... in a polished, native-feeling manner ready for launch."`
- **Risk:** Subjective adjectives give no pass/fail exit test, letting acceptance stall over personal taste. `"Ready for launch"` can also be read as promising production deployment, full functional/regression QA, accessibility verification, SEO (`hreflang`/URL structure), analytics transfer, and post-launch bug fixes.
- **Fix:** Tie acceptance to observable artifacts and pass/fail checks—for example: delivered `[TBD: resource files / repository PR / staging URL]`, zero untranslated strings within the frozen scope, adherence to the agreed glossary/style guide, verified rendering on `[TBD: browser/device matrix]` with no clipping/overflow or RTL mirroring defects (against agreed severity levels), and a completed linguistic QA / functional QA checklist. Explicitly mark production release cutover, automated test updates, accessibility audits, SEO config, and post-launch support/maintenance as in scope or out of scope.

**5. Missing dependencies, change control, and commercial-readiness gate — High (structural gap in excerpt)**
> *(Omitted from this excerpt — confirm whether covered elsewhere in the SOW or Master Services Agreement.)*
- **Risk:** Without explicit client dependencies, a change-order gate, and a commercial structure matched to codebase clarity, every missing asset (repo access, glossary, test accounts, frozen strings) or newly discovered hard-coded module turns into unpriced rework or an invoice dispute.
- **Fix:** Confirm or add:
  - **Client obligations & assumptions:** repo/staging access, frozen source files, brand glossary and "do not translate" list, font licenses, test data/accounts, context screenshots, and single approver—noting delayed inputs shift the schedule day-for-day.
  - **Bilateral written change control:** extra strings/locales, post-freeze copy changes, discovered i18n refactoring, or extra revision rounds require a written scope, fee (`[TBD: fixed add-on or rate]`), and schedule update signed by both parties **before** out-of-scope work begins.
  - **Commercial fit:** If codebase i18n readiness and string counts are not yet verified, use a paid discovery/audit phase (delivering a string inventory, RTL readiness gap list, and bounded Phase 2 quote) or capped Time-and-Materials rather than locking `"all ... included"` as a fixed fee.

**6. Pure phrasing polish — Low**
> `"smoothly"`, `"polished, native-feeling manner"`
- Once item 4 defines concrete acceptance checks, drop `"smoothly"` and `"polished, native-feeling"`—they add dispute surface without protecting quality. Also standardize `"Vendor"`/`"Client"` definitions and reference exact app/environment names consistently with the rest of the agreement.

---

### What already works
- Names the three target languages upfront (`French`, `German`, `Arabic`) and scopes the target product to `"the web app"` (rather than leaving mobile apps or other products implied).
- Acknowledges that localization covers **both** translation and layout adjustments, which is the right conceptual pairing for French/German expansion and Arabic RTL.

---

### Fix order
1. Confirm exact locale variants, source-string scope/count, content-freeze date, and explicit exclusions (Risk 1).
2. Confirm codebase i18n readiness, delivery handoff model (PRs vs. files), and exact RTL/browser/layout boundaries (Risk 2).
3. Replace `"whenever convenient"` with a review SLA, single approver, revision cap, and deemed-acceptance or schedule-pause rule (Risk 3).
4. Replace `"smoothly / polished / native-feeling / ready for launch"` with pass/fail acceptance checks and launch/post-launch boundaries (Risk 4).
5. Verify dependencies, written change control, and fee structure fit—plus confirm IP ownership of translation memory/glossaries, payment terms, third-party tool/font licensing, warranties, liability, and termination in the full SOW/MSA with qualified legal counsel before signing (Risk 5).
6. Trim leftover subjective wording (Risk 6).

---

### Suggested replacement excerpt

Vendor will localize the `[TBD: web app name]` from `[TBD: source locale]` into `[TBD: target BCP 47 locales, e.g., fr-FR, de-DE, ar]` using `[TBD: translation method and review tier]`, strictly limited to `[TBD: exact resource files / repository path]` totaling up to `[TBD: string or word count]` as frozen on `[TBD: content-freeze date]`. Deliverables comprise `[TBD: translated resource files and/or pull request to staging branch]` and layout/RTL adjustments on `[TBD: named views/templates]` across `[TBD: supported browsers, OS, and breakpoints]`, including `[TBD: specify Arabic RTL mirroring, bidi handling, directional icons, font support, and numeral/date/currency formatting]` as agreed in `[TBD: spec/reference]`. This assumes the application is already internationalization-ready; excluded unless added by change order are `[TBD: confirm exclusions — e.g., hard-coded string extraction, i18n refactoring, marketing/legal copy, emails, PDFs, embedded graphic text, third-party widgets, user-generated content, font licenses, production deployment, accessibility audit, and post-launch support]`. Deliverables are accepted when `[TBD: pass/fail checks — e.g., 100% of frozen keys localized, glossary/style guide applied, and no unresolved high-severity truncation, overflow, or RTL defects on the agreed browser matrix]`. Client will supply `[TBD: repo/staging access, frozen source files, glossary/do-not-translate list, test accounts, and context screenshots]` by `[TBD: date]`, and one designated Client approver will return one consolidated written defect list within `[TBD: N business days]` of delivery (up to `[TBD: N rounds]` of in-scope fixes against the agreed spec); late Client inputs shift milestones day-for-day, and missing the review window `[TBD: pauses the schedule / constitutes deemed acceptance]`. Any scope expansion, post-freeze copy change, additional locale, or extra revision round requires a written change order approved by both parties specifying scope, fee (`[TBD: basis]`), and schedule impact before work begins.

*(Note: verify legal/commercial clauses—IP ownership of translation memories and glossaries, confidentiality, warranties, payment milestones, liability, and termination—in the full SOW/MSA with qualified legal or procurement counsel before signing.)*
