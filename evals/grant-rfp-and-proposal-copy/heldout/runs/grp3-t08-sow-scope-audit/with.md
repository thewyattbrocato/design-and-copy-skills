All three sentences in this excerpt create high scope-creep or schedule-slip exposure—especially around Arabic layout work, uncounted copy, and open-ended feedback. There are no dollar figures, rates, or counts in the excerpt to reconcile, so the priority is bounding what is included, who owns engineering readiness, and how acceptance works before signing.

### Ranked gaps (biggest risks first, phrasing polish last)

1. **Critical — Unbounded copy/engineering scope and locale ambiguity**
   - Weak lines: `"All translations and layout adjustments are included."` and `"into French, German, and Arabic"`
   - Risk: Commits the vendor to an uncounted volume of content and undefined frontend engineering. "Web app" leaves unclear whether marketing pages, transactional emails, error states, PDFs/exports, help docs, metadata, alt text, third-party widgets, and dynamically generated text are in scope. Without locale codes and register (`fr-FR` vs `fr-CA`, `de-DE` vs `de-AT`/`de-CH`, Modern Standard Arabic vs a regional dialect, formal vs informal address), translators can deliver the wrong variant and trigger a full rewrite. For engineering, `"layout adjustments"` bundles minor text-overflow fixes for longer German labels with full Arabic Right-to-Left (RTL) and bidirectional (`bidi`) support (mirrored navigation/icons, logical CSS, mixed LTR/RTL strings such as URLs/numbers, numeral conventions, fonts, and Arabic pluralization rules).
   - Fix: Inventory exact deliverable surfaces, string/word/screen counts, and a content freeze date; specify BCP 47 locale tags, tone/register, and translation method (e.g., human translation vs machine translation post-editing); and explicitly split translation from RTL/internationalization (`i18n`) engineering fixes.

2. **Critical — No review deadline, feedback consolidation, revision cap, or change control**
   - Weak line: `"Client will provide feedback whenever convenient."`
   - Risk: Removes any enforceable delivery schedule. Late, drip-fed, or conflicting stakeholder feedback stalls sign-off, drives rework and idle time, and puts the vendor on the hook if a launch date slips anyway. Without a change-order rule, post-freeze copy changes and new design requests enter silently for free.
   - Fix: Set a review window in business days (`[TBD: N business days]`), require one consolidated written defect list from a single designated approver, cap included revision rounds (separating *spec/glossary defects* from *stylistic rewrites or new copy*), state what happens if feedback is late (schedule shifts day-for-day or deliverable is deemed accepted), and require bilateral written change approval before any extra work begins.

3. **High — Unmeasurable acceptance criteria and open-ended release ownership**
   - Weak line: `"in a polished, native-feeling manner ready for launch."`
   - Risk: `"Polished"` and `"native-feeling"` are subjective tastes, not pass/fail tests—inviting endless rework loops. `"Ready for launch"` quietly extends responsibility from localization into full release readiness (deployment, backend fixes, SEO/routing, legal sign-off, and cross-device QA) with no target browser/device matrix.
   - Fix: Define observable acceptance checks tied to exact handoff artifacts (e.g., localized resource files / repo branch and a staging URL), approved glossary compliance, zero unresolved critical/high truncation or RTL/bidi rendering defects on `[TBD: target browsers/devices]`, and a clear boundary between staging delivery and production deployment.

4. **High — Missing exclusions, assumptions, and client dependencies**
   - Weak lines: `"localize the web app"` (no prerequisites named) and `"All ... are included."` (no exclusions named)
   - Risk: Forces the vendor to absorb upstream blockers—hardcoded strings, non-UTF-8 pipelines, missing staging access, missing context screenshots (which cause wrong translations), absent glossary/"do-not-translate" rules, third-party font licensing, legal/regulatory review of localized terms, and ongoing strings added after launch.
   - Fix: Add explicit `Out of scope`, `Assumptions`, and `Client obligations` clauses naming what the client supplies and by when (with day-for-day schedule relief if inputs are late).

5. **Low — Phrasing polish and undefined terms**
   - Weak lines: `"smoothly"`, `"Vendor"`, `"Client"`, `"are included"`
   - Risk: `"Smoothly"` is non-binding filler. Capitalized `"Vendor"` and `"Client"` assume a Master Services Agreement (MSA) defines them. Passive `"are included"` obscures which party performs code/layout fixes versus translation and omits milestone dates.
   - Fix: Delete `"smoothly"`, verify `"Vendor"`/`"Client"` match the governing agreement's definitions, and use active verbs stating who delivers what, by when, and how it is verified.

### What already works
- Names all three target languages upfront rather than leaving them open.
- Recognizes that layout adjustments are a distinct workstream from translation (even though it under-specifies both).
- Flags client feedback as a client-side responsibility (it just removes any timeline or finality).

### Fix order & commercial-structure check
1. Confirm exact locale codes, in-scope surfaces/string count, and whether the codebase is already externalized and RTL-ready (CSS logical properties, `i18n`/ICU formatting).
2. Choose the matching contract structure: use a **fixed fee** only if string counts, content freeze, and RTL readiness are documented and frozen; if those are unknown, use a **paid Phase 1 discovery/i18n audit** (delivering a string inventory, RTL gap list, glossary baseline, and bounded Phase 2 quote with an exit gate) or **Time-and-Materials (T&M) with a not-to-exceed cap** if product copy is still actively changing.
3. Replace the excerpt with the bounded wording below, filling every `[TBD]` placeholder before signature.
4. Confirm IP/licensing, font rights, payment milestones, warranties, liability caps, and termination wording with qualified legal counsel or your MSA before signing.

### Paste-ready replacement draft

**In scope**
- Localization of `[TBD: app name and exact screens/modules/URLs]` totaling up to `[TBD: word/string count]` source strings frozen on `[TBD: content freeze date]` into `[TBD: exact BCP 47 locale tags, e.g., fr-FR, de-DE, ar-SA / MSA]` using `[TBD: formal/informal register]` and `[TBD: human translation / MT post-editing + native-speaker linguistic QA]`.
- Translation of `[TBD: explicitly listed surfaces, e.g., UI strings, validation/error messages]` delivered as `[TBD: file format / repository branch]` and verified on `[TBD: staging URL]`.
- Layout adjustments limited to `[TBD: CSS/layout fixes for text overflow and RTL/bidi mirroring on agreed templates]`, excluding `[TBD: core refactoring if not included]`, covering `[TBD: target browsers/devices and desktop/mobile breakpoints]`.
- Creation/application of one approved glossary and "do-not-translate" list covering `[TBD: brand/product terms]`.

**Out of scope**
- Source copywriting or rewriting; strings added or edited after `[TBD: content freeze date]`; `[TBD: marketing pages, transactional emails, PDFs/exports, help docs, legal terms, SEO/hreflang, user-generated content, embedded third-party widgets, and images/video unless listed above]`.
- Refactoring hardcoded strings, backend/database encoding changes, locale routing/switcher logic, font licensing fees, production deployment, legal/regulatory compliance review, and post-handoff maintenance.

**Assumptions and client obligations**
- Client supplies externalized, UTF-8-ready source files (or grants repo access if refactoring is separately scoped), a working staging build, in-context screenshots or walkthroughs, brand/style guidance, glossary approvals, and any required font licenses by `[TBD: input due dates]`.
- Delays in client inputs, staging access, or feedback shift downstream delivery dates day-for-day.

**Acceptance criteria, review SLA, and revisions**
- Deliverable is accepted when (a) 100% of frozen in-scope keys are translated per the approved glossary, (b) agreed locale formatting rules (`[TBD: date/time/number/currency/numeral style]`) render as specified, and (c) zero unresolved `[TBD: severity levels, e.g., P0/P1]` functional, truncation, or RTL/bidi rendering defects remain on `[TBD: target browser/device matrix]`.
- Client has `[TBD: N business days]` from staging delivery to provide one consolidated written feedback list from `[TBD: named single approver]`.
- Fee includes up to `[TBD: N]` rounds of revisions limited to defects against the agreed spec and glossary; stylistic rewrites or new source changes count as change requests.
- If consolidated feedback is not received within `[TBD: N business days]`, `[TBD: the deliverable is deemed accepted / the schedule pauses pending written sign-off]`.

**Change control**
- Any request outside In scope (additional locales, pages, strings, surfaces, post-freeze edits, or extra revision rounds) requires a short written change order documenting scope, fee impact (`[TBD: unit rate or fixed add-on]`), and schedule impact. No out-of-scope work begins until both parties approve in writing.
