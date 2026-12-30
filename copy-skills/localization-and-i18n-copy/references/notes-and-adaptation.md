# Translator notes and adaptation

## Notes

Write a note when the string alone could be translated two ways. Useful parts, as needed: where it appears and what it does; kind of word (a command on a button, a status, a column heading); what each placeholder holds, with an example; a matching label it must agree with; a real length limit; what stays untranslated. A picture of the screen beats a paragraph.

> `queue.hold` "Hold" - Button on the call screen. A command: puts the caller on hold. Not a noun. Must match `queue.holdHelp`.

Skip notes that repeat the string. Put them where the format has room for them (a description field, a comment) or in a separate table when it has none; adding fields to a file the code reads can break it.

## Words that hide two meanings

Short English labels are often verb and noun at once: Report, Filter, Archive, Post, Record, Order, Contact, Schedule. Adjectives such as Open, Free, Clear and Complete split too. Most languages need different words, and adjectives must agree with the thing described. Give each meaning its own key, named for its role.

When splitting a live key, keep the old one for the main meaning so existing translations survive, add a new one for the other, and list the places in code to change.

## Formality and form of address

Many languages make you choose. Ask once per language and record it: du or Sie in German, tu or vous in French, tú or usted (and the region) in Spanish, polite level in Japanese and Korean, você or a more formal form in Portuguese. If nobody has decided, leave it as a question, with a recommendation and its reason. Mixed formality in one product looks careless.

## Locale names and language pickers

Use standard tags (`pt-BR`, `zh-Hant`, `es-419`), with a hyphen, language first: Japanese is `ja`, Ukrainian is `uk`. Traditional and Simplified Chinese differ in vocabulary as well as script, so do not convert one into the other and call it done.

List each language in its own name (Deutsch, 日本語, العربية). Flags stand for countries, not languages. Let people pick language apart from country or currency when the product allows.

## Cleaning the source

Remove what cannot travel: idioms, sports and holiday references, seasons, puns in controls, "simply", stacked nouns, "it" with no clear owner. One term per thing. Say what is meant: "about two weeks", not "a fortnight or so". This makes the English better too.

## Adapting brand copy

A slogan often works by something that will not cross over. Send writers a brief, not a sentence to translate.

1. **What the line must do**: the feeling or idea to leave behind, where it runs, what is next to it.
2. **How the original works**: the pun, contrast, rhythm or reference, explained plainly.
3. **What is fixed**: product facts, offer terms, names, legal lines. **What is free**: image, structure, wording.
4. **Who reads it there**, tone, and form of address. Mark what is assumed.
5. **Real limits**: length, picture, voice-over timing.
6. **What to send back**: two or three routes, each with a literal back-translation, what a local reader would understand by it, and any risk.
7. **Who decides**: someone in that market, not only head office.

Invented example, for the line "Rain or shine, we deliver" (umbrella maker): it plays on weather and dependability. Must keep: reliable, a little wry. May lose: the weather. Must not become: a promise about delivery times.

You may sketch directions to help the brief. Label them as directions, not finished lines, and never claim one is free of problems in the culture.
