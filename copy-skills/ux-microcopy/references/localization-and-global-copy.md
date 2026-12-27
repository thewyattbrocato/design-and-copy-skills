# Localization and global copy

Load when writing or refactoring interface strings for translation or multiple regions, handling plurals or placeholders, adding translator context notes for short labels, planning expansion headroom, or checking settings toggles, capitalization and placeholder examples across a screen. Examples are invented; adapt the pattern, not the words.

## Complete templates, never fragments

Word order, gender, case endings and agreement differ across languages. Never stitch a sentence together from pieces (`"Sent " + n + " slip(s) to " + name`), use an inline `(s)` shortcut, or rely on a two-branch singular/plural check in code.

- **One full sentence per key.** Give translators the entire clause with descriptive named placeholders (`{count}`, `{recipient_name}`, `{tray_name}`), not cryptic single letters (`a`, `b`) or numbered slots without context.
- **No spliced reasons.** When a dynamic field holds a message of its own (such as a failure cause), store and translate each cause as its own complete phrase or sentence rather than dropping a raw fragment into the middle of another sentence.
- **Do not embed fixed punctuation around a variable** when another language may move that variable to the start or end of the sentence.

## Plurals and edge cases

English splits nouns into two plural forms, while other languages have one invariable form or up to six categories (`zero`, `one`, `two`, `few`, `many`, `other`).

- Default to a structured plural format (such as ICU MessageFormat) so translators can supply every category their language requires without changing code.
- Write explicit, natural branches for zero and singular when the interface can show them (for example `=0 {No archived drafts}` and `one {Move {count} draft to {tray_name}}`), and note in translator comments when a target language needs `few` and `many` forms.
- When one string contains two counts or a name plus a remainder count, handle the `=0` and `one` cases separately so the interface never prints "and 0 others" or "1 others".

## Expansion headroom and script direction

As a starting point — test in the real layout — plan for roughly 30% to 50% more horizontal width when translating from English into longer languages such as German, Finnish or Russian. Very short English labels (roughly 1 to 10 characters, such as toolbar buttons, tabs and badges) often expand even further.

- Avoid fixed pixel widths on buttons, tabs and pills that hold translated text; let controls grow or wrap cleanly, and avoid cramped abbreviations that do not carry across languages.
- Leave vertical breathing room for taller scripts, diacritics and denser character sets.
- For right-to-left (RTL) languages, flag that layout order and directional icons (such as arrows beside forward/back navigation) mirror horizontally, while numbers and non-directional icons stay as they are.

## Homonyms and translator context notes

A single short English word can be a noun, a verb, or two different concepts — for example "Book", "Charge", "Draft", "Mark", "Open" or "Save".

- **Split shared keys by meaning and grammar.** Even when the English letters are identical, give each distinct part of speech or UI meaning its own translation key (a noun tab heading gets a different key from a verb button). Also split short adjectives such as "All", "New" or "None" when they modify different nouns in languages with grammatical gender.
- **Add a one-line context note** for any label a translator cannot decode on its own: part of speech, where it sits (button, tab, heading, toast), what happens when chosen, and what each placeholder holds with a sample value.
- **Flag ambiguity instead of guessing.** If the brief lists a bare label without saying what the control does, ask or mark the ambiguity in the handoff table rather than inventing a definition.

## Locale-neutral dates, units and global English

- **Dates and times.** Never write ambiguous numeric slash dates (such as `05/08/2027` or `08/09`, which invert month and day across regions). Default to locale-aware formatting or a spelled-out month with day and year, and include the time zone when a time matters across places. If an existing string uses an ambiguous slash date, flag it so the team confirms which date was meant instead of guessing.
- **Currency and units.** Pass currency, decimals and units (miles versus kilometers, Fahrenheit versus Celsius) through locale-aware formatting and placeholders. Never invent converted regional prices, tax rates or statutory allowances the user did not supply.
- **Global English versus local voice.** Default to literal, plain wording with no culture-bound idioms, sports metaphors, slang or puns. Change when the user explicitly states the product is strictly single-language for a local audience and wants regional phrasing: keep that voice as long as the facts stay clear.

## Systematic UI consistency

- **Settings toggles (ON-state rule).** Write every toggle label for what happens when the switch is **on**, in positive phrasing, with no double negatives ("Email monthly statement", not "Disable monthly statement" or "Don't email monthly statement"). Avoid "Disable", "Turn off", "Opt out" and "Don't"; prefer a positive verb ("Show", "Send", "Check") over "Hide" when it makes the off state clearer, and if a platform convention keeps "Mute" or "Do not disturb", state any exception beside it. When flipping an existing inverted toggle label to positive wording, add one line reminding engineering to invert the underlying default or stored flag so existing users' preferences do not silently reverse.
- **Placeholders versus labels.** Placeholders disappear once someone starts typing. Keep every required label visible outside the field, put rules or hints in short helper text, and use placeholders only for brief format examples (or leave them empty). For full form-field mechanics and validation flows, use `form-design` if installed.
- **Capitalization policy.** Default to one policy across the interface: sentence case for buttons, headings, tabs, menus and labels, capitalizing only proper nouns and established acronyms (such as "PDF" or "CSV"). Change only when a platform or brand style guide requires title case, and apply that single rule everywhere rather than mixing styles on one screen.

## Short pairs

- **Concatenation.** Before: `"Move " + n + " draft(s) to " + tray`
  After: `{count, plural, one {Move {count} draft to {tray_name}} other {Move {count} drafts to {tray_name}}}` — note: "`{count}` is an integer >= 1; `{tray_name}` is a user-named folder; localize plural categories as needed."
- **Homonym split.** Before: one shared key `draft` used for both a folder tab and a button that starts a letter.
  After: `nav.drafts_tab` (noun, heading for saved unsent items) and `action.draft_letter` (verb button, opens a new blank letter).
- **Date and idiom.** Before: `"Ballpark deadline: 05/08 — don't drop the ball!"`
  After: `"Submit by {deadline_date} ({time_zone})."` — note: "Format `{deadline_date}` per locale with an unambiguous month; confirm whether `05/08` meant May 8 or August 5 before setting the date."
- **Inverted toggle.** Before: `[ON] Disable monthly statement`
  After: `Email monthly statement` (default OFF if the prior default was ON) — note: "Invert the stored preference for existing users so nobody starts receiving emails they opted out of."
- **Placeholder as label.** Before: empty input with placeholder `"Enter dock number (required, e.g. B-14)"`.
  After: Label `Dock number` (with the required mark beside the label, not inside the field, when the form marks required fields), placeholder `For example, B-14`, helper text only if needed to explain where to find it.
