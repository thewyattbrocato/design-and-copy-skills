# SSML and speech output

Clean writing alone does not guarantee intelligible text-to-speech. Raw ISO dates, unspaced alphanumeric codes, domain acronyms, URLs, and unusual brand names regularly come out garbled unless formatted deliberately for synthesis. This reference covers portable W3C SSML 1.1 markup, handling tricky spoken tokens, separating vendor extensions from standard markup, and avoiding robotic over-tuning.

## Portable W3C SSML 1.1 core

Always ground portable snippets in the W3C SSML 1.1 Recommendation root element:

```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  ...
</speak>
```

Use only the core standard elements inside a portable snippet:

| Element | Purpose | Discipline |
|---|---|---|
| `<p>`, `<s>` | Paragraph and sentence boundaries | Place **one sentence per `<s>` element** so prosody and pauses stay predictable across engines. |
| `<break strength="..." time="..."/>` | Pause control (`none`, `x-weak`, `weak`, `medium`, `strong`, `x-strong`, or explicit `ms`/`s`) | Use sparingly for natural rhythm and note-taking pauses (~250–600 ms between grouped digits/characters; avoid dead multi-second silences). |
| `<sub alias="...">` | Spoken replacement for written text | Ideal for abbreviations, units, or expanding acronyms into natural speech (for example, `text message` instead of unspaced `SMS`, or `Avenue` instead of `Ave`). |
| `<say-as interpret-as="...">` | Hints how to speak numbers, dates, times, phones, currencies, or characters | **Always add a short note to verify exact `interpret-as` values on the target TTS engine** (W3C SSML 1.1 leaves the token list to a separate Note, so engines vary between tokens like `characters` vs `spell-out`, or date format hints). |
| `<phoneme alphabet="ipa" ph="...">` | Explicit IPA pronunciation override | Use only for brand names, surnames, or domain terms the TTS engine actually mispronounces; prefer `alphabet="ipa"` for portability. |
| `<prosody rate="..." pitch="..." volume="...">` | Speaking speed, pitch, or loudness | Keep conservative. Slight slowdowns (for example, `rate="90%"` or `rate="slow"`) help listeners write down codes or phone numbers; avoid exaggerated pitch jumps that sound uncanny. |
| `<emphasis>` | Subtle stress (`strong`, `moderate`, `none`, `reduced`) | Support varies across neural voices; test before relying on it for meaning. |
| `<lang xml:lang="...">` | Embedded foreign phrase or name | Switch language briefly for proper nouns or borrowed words when supported. |
| `<voice>`, `<audio>`, `<mark>` | Voice selection, recorded audio clips, sync markers | Use `<audio>` fallback text inside the element in case the clip fails to load. |

## Keeping vendor extensions separate

Cloud providers offer helpful proprietary tags (whisper effects, breathing, custom neural styles, provider-specific `<say-as>` values, or sound-library elements). **Never mix unflagged vendor-only tags inside a portable W3C SSML 1.1 core snippet.** If a project targets a specific engine and genuinely benefits from an extension, list it separately in a clearly labeled *"Optional target-engine extension (non-portable)"* note so portability stays intact.

## Formatting tricky spoken tokens

- **Alphanumeric codes (confirmation codes, order IDs, tracking IDs):** Never dump a code raw. Group characters into small two-to-four-character chunks with explicit `<break>` pauses, speak separators (such as `"dash"`) when listeners must enter them, slow down with portable `<prosody rate="slow">` (or `rate="85%"`–`90%` as a starting point), and provide a repeat turn that slows further and adds plain phonetic disambiguation (for example, `"T, as in Tango"`). Keep `[placeholder]` notes outside the SSML body.
- **Phone numbers:** Do **not** rely solely on an ungrouped `<say-as interpret-as="telephone">` tag; engines vary widely in pacing. Break numbers into explicit spoken groups matching local dialing rhythm with `<break>` pauses inside `<prosody rate="slow">` (for example, `5 5 5`, pause, `0 1 4 8`). Repeat once or offer a text follow-up for callers without a pen.
- **Dates and times:** Never feed raw ISO strings (`2025-10-08`) straight to TTS—convert to natural spoken words (`October 8, 2025`) or wrap in `<say-as interpret-as="date">` only with a note to verify format-attribute support on the target engine. Use clear AM/PM or 24-hour phrasing consistent with the locale.
- **Acronyms and jargon:** Follow the product's exact terminology. Do not call a pickup code a "PIN" or vice versa. If an acronym should be pronounced as letters (`S M S`), test whether the engine spells it naturally; otherwise use `<sub alias="text message">` or `<say-as interpret-as="characters">`.
- **URLs and email addresses:** Avoid reading long paths, query parameters, hyphens, or slashes aloud. Say the short human-friendly action instead ("I'll text you the link") or, if a short vanity domain must be spoken, use natural phrasing ("example dot org slash help") without `https://`.
- **Street addresses:** Expand abbreviations and clarify tricky house/building numbers explicitly via `<sub alias="...">` (for example, `<sub alias="seven eighteen Linden Avenue">718 Linden Ave</sub>`) rather than hoping TTS guesses correctly.
- **Currency and exact amounts:** State dollars and cents clearly on high-stakes billing read-backs so "$14.05" is unmistakable; verify decimal rounding is never dropped.

## Anti-patterns to remove on audit

- Over-engineering pauses after every phrase (sounds halted and artificial).
- Wrapping entire turns in `<prosody pitch="+20%">` to sound "cheerful" (sounds synthetic and fatiguing).
- Mixing unescaped XML characters (`&`, `<`, `>`, `"`) inside SSML text bodies (`&` must be `&amp;`).
- Marking a snippet "guaranteed natural across all TTS engines" before live listening tests with real voices and target users.

## Worked example (invented scenario: hardware-store tool-rental pickup call)

```xml
<speak version="1.1" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <p>
    <s>Hi, this is <phoneme alphabet="ipa" ph="ˈkɛldrən">Keldron</phoneme> Hardware calling about your tile saw rental.</s>
    <s>It is ready at <sub alias="counter number 3">Counter #3</sub> at <sub alias="seven eighteen Oakmont Avenue">718 Oakmont Ave</sub>.</s>
  </p>
  <p>
    <s>
      Your claim code is
      <prosody rate="slow">
        <say-as interpret-as="characters">T9</say-as>
        <break time="200ms"/>
        <sub alias="dash">-</sub>
        <break time="200ms"/>
        <say-as interpret-as="characters">316</say-as>
      </prosody>.
    </s>
    <s>Pick it up by <say-as interpret-as="date" format="mdy">September 22, 2025</say-as>.</s>
  </p>
  <p>
    <s>
      For questions, call
      <prosody rate="slow">
        <say-as interpret-as="digits">555</say-as>
        <break time="300ms"/>
        <say-as interpret-as="digits">0148</say-as>
      </prosody>.
    </s>
    <s>Say repeat code, send text message, or goodbye.</s>
  </p>
</speak>
```

*Repeat turn (phonetic clarification):* `"T, as in Tango"` <break time="150ms"/> `9` <break time="250ms"/> `dash` <break time="250ms"/> `3` <break time="150ms"/> `1` <break time="150ms"/> `6`.

*Engine check note:* Verify `<say-as interpret-as="characters">`, `interpret-as="digits"`, `interpret-as="date" format="mdy"`, and the IPA mapping for `Keldron` on the target TTS processor; no vendor-only extensions are included above.
