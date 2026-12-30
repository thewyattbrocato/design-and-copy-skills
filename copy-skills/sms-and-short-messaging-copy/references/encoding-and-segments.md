# Encoding and segments

A segment carries 140 bytes. The plain alphabet, GSM-7, packs 160 characters into that; UCS-2 uses two bytes a unit and fits 70. When a message needs more than one segment, each part gives up six bytes to a header that lets the phone join them, leaving 153 or 67.

| Parts | GSM-7 up to | UCS-2 up to |
|---|---|---|
| 1 | 160 | 70 |
| 2 | 306 | 134 |
| 3 | 459 | 201 |

So 161 plain characters cost the same as 306. Trim to under the line or use the room.

## What is in the plain alphabet

- Letters A to Z in both cases, digits, space, line break (1 each).
- `@ $ £ ¥ ! " # % & ' ( ) * + , - . / : ; < = > ? _ ¡ ¿ § ¤`
- `à è é ì ò ù ä ö ü ñ å æ ø ß` and capitals `Ä Ö Ü Ñ Å Æ Ø É Ç`
- Some Greek capitals.
- At double cost: `€ [ ] { } \ ~ ^ |`

Not in it, though people expect it: `á í ó ú â ê ô ç ã õ ë ï` in lower case, most accented capitals, and the backtick. Spanish, Portuguese and French texts therefore often fall into UCS-2 because of a single letter. Keep correct spelling, look for a natural word without the letter if cost matters, and say what you did.

## The usual hidden causes

| Pasted character | Use instead |
|---|---|
| curly single or double quotes | straight `'` or `"` |
| long or medium dash | hyphen, or a full stop |
| one-character ellipsis | three dots, or nothing |
| non-breaking or zero-width space | ordinary space |
| bullet, multiplication sign, trademark sign | hyphen, `x`, nothing |
| emoji | words |

They come from word processors, phones and content systems, and from customers' own names in variables. Some providers swap them automatically and some do not; do not rely on it.

Same text, two encodings (both counted by script):

- `Larkfield Pool: Lane 4 is closed – we’ve moved you to lane 2.` is 61 characters, UCS-2, 1 segment with 9 left.
- `Larkfield Pool: Lane 4 is closed - we've moved you to lane 2.` is 61 characters, GSM-7, 1 segment with 99 left.

`Your deposit is €40.` has 20 visible characters and costs 21.

## Explaining a bill

Say which character changed the encoding, the count in that encoding, the division (`units / 67`, rounded up), then the count after the fix. The euro sign and square brackets cost double but do not change the encoding; do not blame them for it.

## Other scripts

Cyrillic, Arabic, Chinese, Japanese, Korean, Hindi, Thai and others need UCS-2. Write for 70 from the start: sender, fact, action, no decoration. Do not suggest switching to Latin letters or English to save money. `Ларкфилд: занятие перенесено на пятницу, 18 ч.` is 46 units, 1 segment. Characters outside the basic range, including most emoji, count 2; joined emoji (families, flags, skin tones) count more.

## Variables

Count the fixed text without the variables, subtract from 160, and share what is left, using the longest real values and not the average. For `[venue]: your table for [name] is ready. Reply 1 to keep it.` the fixed text is 47, leaving 113: for example 30 for the first and 40 for the second, with room to spare. Tell engineering to cap or shorten long values and to replace curly characters in them. If a name can contain letters outside the plain alphabet, plan for the 70 limit or accept the extra segment.
