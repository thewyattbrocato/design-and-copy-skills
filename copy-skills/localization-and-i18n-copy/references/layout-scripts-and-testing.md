# Layout, scripts and testing

## Growth

Short labels grow most. Starting estimates for English into European languages, to test and not to promise: a word or two can double or triple; a short phrase grows by about half; a paragraph by about a quarter to a third. Chinese, Japanese and Korean are often narrower but want more line height; words borrowed from English can be long in Japanese.

Fix in this order: let the text wrap or the container grow; shorten the source; give the translator a real limit; use a different control. Smaller type and an ellipsis on an important label are last resorts. An abbreviation in English rarely has a short partner elsewhere.

## Scripts

- German, Finnish and similar: long compounds. Set the page language and allow hyphenation.
- Japanese and Chinese: no spaces between words, so breaks need the right language tag; no italics; no letter spacing for emphasis.
- Thai, Hindi, Arabic, Vietnamese: marks above and below the line get clipped by tight line height or fixed boxes.
- Capital letters do not exist in many scripts, and forced capitals damage Turkish i, German ß and Greek accents. Do not rely on them for emphasis or apply them in code without the locale.
- Check that the font covers the script before blaming the text.

## Right-to-left

The interface mirrors; the content may not. Use start and end instead of left and right in styles and in words. Flip arrows that mean forward and back; leave clocks, ticks, media controls and logos.

Numbers, codes, phone numbers, email addresses, links and Latin names run left to right inside the sentence. Without isolation, neighboring punctuation can jump: a minus sign lands after the amount, a plus after the phone number.

- In HTML wrap the inserted value in `<bdi>`, or use `dir="auto"` on an element holding user text.
- In plain text put isolate characters around it: U+2066 for a value known to be left to right, U+2068 when unknown, closing with U+2069. Older embedding and override characters affect the rest of the line; avoid them.
- Add isolation where the value is inserted, in code, not by asking translators to type invisible characters.

Digits follow the locale: some Arabic locales use their own digits, others do not. Leave that to the number formatter; keep codes and references as issued.

## Pseudo-localization

Replace the source text automatically with accented, longer, bracketed text (`[Şéţţîñĝš one two]`), plus a mirrored version, and use the product. It shows, before any translation is paid for:

| What you see | Cause |
|---|---|
| plain English | string not in the catalog |
| several bracket pairs in one sentence | glued fragments |
| missing end bracket | cut-off text |
| accented placeholder or tag | the tool altered code: fix the tool |
| boxes or wrong letters | font or encoding |
| layout not mirrored, signs moved | direction bugs |

Rank what you find by what a user could not do, not by how odd it looks: broken values and blocked actions first, untranslatable strings next (they must be fixed before translation starts), cosmetic clipping last. Give each an owner if the brief names roles.

It does not show wrong plurals beyond English, ambiguous words, tone, sorting, name fields that reject accents, cut text by bytes, or words inside images, emails and PDFs. Test those separately, and have a native speaker use the real thing.
