---
name: localization-and-i18n-copy
description: >-
  Use whenever interface text or brand copy will be translated, or a translation problem starts in the source, in any
  words or language - "make these strings ready to translate", "plurals are wrong in Polish", "check this JSON before it
  goes to translators", "German buttons get cut off", "Arabic shows the number backwards", "notes for our translators",
  "adapt this tagline for Japan". Covers string catalogs, plurals, placeholders, split sentences, dates, money and lists,
  text growth, right-to-left text, pseudo-localization, translator notes, language pickers and briefs for adapting copy.
  Not for wording in one language (ux-microcopy), plain-language rewrites (plain-language-and-accessible-copy), icons
  (ui-iconography), page layout (responsive-layout) or original marketing pages (landing-page-copy).
---

# Localization and i18n copy

A translator sees one string at a time, without the screen, and may not change the code around it. Most bad translations were decided earlier: by a sentence cut into pieces, a plural rule written for English, or a one-word key with no explanation. Fix it at the source once and every language benefits.

## Do not produce

- A sentence assembled from separately translated pieces, or punctuation added in code.
- `count === 1 ? a : b`, "item(s)", or a plural message without an `other` branch.
- One key shared by two meanings because the English happens to match.
- Dates, money, percentages or lists formatted by hand inside a string.
- A changed file format, renamed key or altered placeholder that nobody asked for and nobody is warned about.
- Final-looking slogans in a language no native writer has checked, or claims that a translation is verified or legally sound.
- Invented length limits, glossary terms, target languages or policies.
- Translation machinery for something that will only ever exist in one language.

## When not to use

- Tone and wording in a single language: `ux-microcopy`. Simplifying dense text: `plain-language-and-accessible-copy`.
- Which icons to flip across a product: `ui-iconography`. Page grids and breakpoints: `responsive-layout`.
- Writing a campaign or page from scratch: `landing-page-copy` or `campaign-ideas`.

The project's own message format, key style and glossary win over the defaults here.

## Method

1. **Establish the situation**: which languages, which format and library, where the strings appear, functional text or persuasion. If a fact is missing, state the assumption and continue.
2. **Read each string as the translator will.** Is it a whole thought? Is it clear what kind of word it is? Can the parts move? Does anything vary (number, name, date, gender)?
3. **Fix the source**: one whole message per key, named placeholders, plural branches holding whole clauses, formatting done by the platform's locale functions. Load [messages-and-plurals.md](references/messages-and-plurals.md).
4. **Leave sound strings exactly as they are**, key and text. Say which you kept. Change a key's name only when its meaning splits, and point out the code and translation-memory cost.
5. **Check the surface**: room to grow, line breaks, direction, fonts. Load [layout-scripts-and-testing.md](references/layout-scripts-and-testing.md).
6. **Write the notes** a translator cannot work without: where it appears, what kind of word, what each placeholder holds with an example, what must not change. Load [notes-and-adaptation.md](references/notes-and-adaptation.md).
7. **Verify by substitution.** Put 0, 1, 2, 5 and 21 into each plural, a long name and a name in another script into each placeholder, and read the result. Check that braces and quotes balance, because one missing brace breaks the whole file.

## Judgment calls

- **Format**: default to what the project uses; suggest ICU syntax only if nothing is in place. Return the same file shape you received.
- **Exact 1 or the `one` category**: default to `one` with `#` in it; add `=1` when the English for exactly one has no number in it ("Delete this photo?"). `one` covers other numbers in some languages.
- **How far to go**: default to the languages named. Do not lecture on the others, but do not write something that blocks them.
- **Translate or adapt**: default to faithful translation for controls, errors, settings, help and legal text; adapt when the line works by wordplay, rhythm or a cultural reference.
- **Machine translation**: default to human translation or human editing for anything about money, safety, consent or the brand; accept unedited machine output for internal or low-risk text if it is labeled.
- **One language only**: default to plain strings and a small plural helper. Change when a second language has a date or a budget, and say that is the trigger.

## Pressure

When someone wants to glue strings, reuse a key, use flags for languages, or ship unchecked legal translations to save time: say what goes wrong in a named language, with an example, and what fixing it later costs in steps (re-extract, re-translate, re-test). No invented figures. Then give the quickest safe route, such as fewer languages, fewer strings, or human review of the risky ones only.

## Output

The fixed file, notes, review or brief first. Code that can be pasted: valid, complete, in the original order. For a review, rank by harm: breaks or misinforms, reads wrong, looks wrong; quote the string, say what happens in which language, give the fix. Keep numbered items numbered as the user had them. Explain only what the reader must decide or would otherwise undo. If you supply sample text in another language to show a point, mark it as a sample for a native speaker to check.

## References

- [messages-and-plurals.md](references/messages-and-plurals.md): load for catalogs, plurals, placeholders, gender, links in sentences, escaping, dates, money and lists.
- [layout-scripts-and-testing.md](references/layout-scripts-and-testing.md): load for text growth, clipping, right-to-left, mixed-direction text, Asian and other scripts, pseudo-localization.
- [notes-and-adaptation.md](references/notes-and-adaptation.md): load for translator notes, ambiguous words, formality, language pickers, source clean-up and briefs for adapting brand copy.
