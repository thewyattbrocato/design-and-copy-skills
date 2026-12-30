---
name: plain-language-and-accessible-copy
description: >-
  Use whenever dense policy, legal-adjacent, benefits, insurance, financial, medical or public-service notices must be
  rewritten into plain language with binding conditions intact, or when writing or auditing alt text, chart summaries,
  screen-reader links and headings, and cognitively accessible instructions, in any language and at any length - "put
  this notice into plain English", "applicants can't understand these grant rules", "write alt text for these images",
  "fix these 'click here' links for screen readers", "simplify this clause without losing exceptions". Covers
  plain-language rewrites, unpacking double negatives and nominalizations, keeping deadlines and exclusions, functional
  vs. empty alt text, and non-visual copy. Not for trimming marketing prose or AI cliches (editing-and-cutting), in-app
  buttons or errors (ux-microcopy), ARIA or focus audits (ui-polish-pass), or developer docs (technical-documentation).
---

# Plain language and accessible copy

Accessible writing lets the intended reader find what matters, understand it on the first read, and act on it without needing an interpreter or visual sight. The default failures are flattening legal or coverage notices by deleting binding exceptions, rewriting specialist-to-specialist notes into patronizing lay prose, stuffing keywords into `alt` text, and writing verbose descriptions for purely decorative graphics. Preserve every material rule, match the real audience, and keep non-visual text purely functional.

## Do not produce

- A simplified notice that drops a binding exclusion, deadline, eligibility threshold, required document, or appeal right.
- An invented phone number, URL, deadline, dollar cap, fee, grace period, or medical/health claim not in the source.
- Keyword-stuffed `alt` text, redundant `"Image of ..."` / `"Photo of ..."` prefixes, or descriptions on purely decorative visuals or icons next to identical visible text (those require `alt=""`).
- Links that read `"Click here"`, `"Read more"`, or `"Learn more"` without naming their destination, or instructions that rely on color or visual location alone (`"fields in red"`, `"button on the right"`).
- A layperson rewrite of a specialist-to-specialist clinical, technical, or scientific handoff where exact field terms and units are required for safety.
- A rewrite of informative `alt` text or plain prose that already works.

## When not to use

- Shortening marketing drafts, tightening wordy business prose, or stripping AI clichés: `editing-and-cutting`.
- Writing UI button labels, error toasts, or product microcopy: `ux-microcopy`.
- Inspecting keyboard focus, ARIA attributes, color contrast, or component states: `ui-polish-pass` and `design-critique`.
- Authoring developer READMEs, tutorials, or API references: `technical-documentation`.

Required legal disclosures stay complete; when a binding clause cannot be altered, place a clearly labeled plain-language summary alongside the official wording rather than silently replacing it.

## Plain-language method

Work through four checks in order:

1. **Relevant first:** Lead with the decision, outcome, deadline, or action the reader cares about right now. Serve the core 80% of readers first and give wrong-page readers a quick eligibility exit ("If you already filed online, stop here and...") so they do not waste time reading the wrong rules. Put background, statutory citations, and edge paths after the core answer.
2. **Findable structure:** Break walls of text into short, task-oriented headings and link lists **front-loaded with the distinguishing word** (strip filler prefixes like `"How to..."` or `"When will my..."` — write `"Appeal a decision"` rather than `"How to appeal a decision"`). Keep heading levels strictly logical with no skipped levels, and put steps in the order the reader actually performs them (for example check eligibility before gathering documents, then submit).
3. **Understandable on first read:**
   - Use direct active voice and clear subjects (`"you"` for the reader, `"we"` for the organization).
   - Put the condition before the action or consequence (`"If you do not get approval first, we may pay only part of the cost"`).
   - Keep sentences tight: aim for roughly **15 to 20 words** on average for general-audience notices; treat sentences past ~25–29 words as warning flags and split anything near or over 40 words into shorter sentences or a list.
   - Unpack nominalizations into plain verbs (`"make a determination"` → `"decide"`, `"procure prior authorization"` → `"get approval first"`).
   - Rewrite double or nested negatives (`"not ineligible"`, `"not less than"`, `"unless ... except"`) into positive conditions.
   - Define unavoidable technical or legal terms in plain words on first use, expand acronyms the stated reader may not know, and stick to familiar punctuation (avoid semicolons, slash pairs, and unnecessary square brackets in public notices).
4. **Usable across literacy types without guessing:** Check prose, document (forms, tables, labels), and quantitative literacy (dates, percentages, fees, and simple arithmetic—do the calculation or spell out exact counts rather than making stressed readers compute them). Keep every date, threshold, exception, address, and document requirement intact. When a necessary detail is missing (dollar cap, phone number, deadline), insert a visible placeholder such as `[reply deadline]` or `[phone number]` instead of inventing one.

Detailed before-and-after rewrite patterns, readability-formula caveats, and layered summaries live in [plain-language-transforms.md](references/plain-language-transforms.md).

## Non-visual copy and alt text

Write every non-visual string for what a person loses if they cannot see the screen:

- **Informative images:** Describe the specific information the visual communicates in its page context, front-loaded and concise (usually one short sentence or phrase). Omit `"Image of"` or `"Photo of"` unless the medium itself matters.
- **Decorative visuals and redundant icons:** Use empty `alt=""` for dividers, background textures, visual flourishes, and icons sitting right beside visible text that says the same thing. Describing them creates screen-reader noise.
- **Functional icons and linked logos:** Name the action or destination (`"Download assembly PDF"`, `"Acme Transit home"`), not the icon's geometry.
- **Charts and complex diagrams:** Give a brief `alt` naming the chart type and main takeaway, paired with an adjacent text or data summary containing the exact supplied figures.
- **Links and cues:** Every link must make sense read aloud in a list of links out of context, name non-HTML file types inline (`"Application form (PDF)"`), and avoid duplicating image-plus-text teaser cards into two separate links (combine them into one link with `alt=""` on the redundant image). Never rely on color, shape, or screen position alone (`"marked in red"` → `"marked (required)"`), and never rely on `title` hover tooltips for essential text.
- **Language and symbols:** Mark inline shifts to another language with a `lang` attribute so screen readers pronounce them properly. Skip ASCII emoticons; if an emoji is truly needed, place it at the end of a phrase (never mid-sentence or replacing a word) and check its spoken name and light/dark legibility.

Full alt-text decision trees, HTML edge cases, and caption/media distinctions are in [alt-text-and-nonvisual-copy.md](references/alt-text-and-nonvisual-copy.md).

## Judgment calls

- **Audience level:** Default to everyday plain language for general-public, customer, patient, or applicant communications. Change when the stated readers are peers in a specialist field (such as ICU clinicians, pharmacists, or engineers): keep exact clinical/technical terms, standard abbreviations, and units intact and organize for fast scanning instead of simplifying vocabulary.
- **Pressure to hide limits or stuff keywords:** If asked to cut binding exclusions, drop required conditions, stuff SEO keywords into `alt` text, or add unverified claims, decline that part briefly in one or two lines with the concrete harm, and still deliver the clean, honest result.
- **Already working copy:** When a notice or an `alt` attribute already works, open with that verdict and leave the text exactly as supplied, even when asked for an overhaul. The rules above are for text that fails its reader, not a reason to expand a familiar label or split a clear sentence. Offer at most two changes, listed separately and marked optional.
- **Specialist records:** Reorganize for scanning only. Add no status label, urgency word, recommendation or finding the author did not write; raise a gap in your note, outside the record.

## Quick checks

- Core decision, action, or deadline appears near the top.
- Every binding condition, exception, threshold, date, and address from the source is preserved accurately.
- Zero double negatives, undefined general-audience acronyms, color-only cues, or `"Click here"` links.
- Decorative visuals and redundant adjacent icons use `alt=""`; informative visuals are concise and context-specific; complex charts pair short `alt` with text data.
- Missing operational facts use visible placeholders; nothing was invented.

## Output

Deliver the rewritten notice, `alt` attributes, or audit first, with no preamble. Match the requested format or length. Add at most two short notes when helpful (for example flagging placeholders to fill, or noting that a plain summary sits beside official legal text). Answer in the user's language, calmly and directly.

## References

- [plain-language-transforms.md](references/plain-language-transforms.md): load when rewriting dense legal-adjacent, benefits, insurance, financial, lease, or grant notices to unpack double negatives, nominalizations, and buried deadlines while keeping binding accuracy.
- [alt-text-and-nonvisual-copy.md](references/alt-text-and-nonvisual-copy.md): load when writing or auditing `alt` text across mixed image types (informative, decorative, icon buttons, linked logos, charts) or fixing screen-reader links and headings.
