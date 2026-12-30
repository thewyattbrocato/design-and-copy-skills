---
name: sms-and-short-messaging-copy
description: >-
  Use whenever a business text message is written, checked, shortened or counted, in any words or language - "write a
  reminder text", "why are we billed for two messages", "make this fit one SMS", "our code text won't autofill", "what
  should STOP and HELP say", "write a WhatsApp template", "SMS or MMS for this". Covers length and encoding, segment
  counts, sender names, links, opt-out and help replies, one-time codes, picture messages, WhatsApp templates and picking
  among these channels. Not for emails (email-and-sequences), in-app messages (ux-microcopy), deciding which events
  alert people and when (notification-and-alert-architecture), sign-in flows
  (authentication-and-account-security-ux) or legal advice on consent.
---

# SMS and short messaging copy

A text arrives among messages from family, from a number the reader may not know, and scammers write texts too. In a few seconds the reader must see who it is, what it is about and what to do. The sender also pays by the segment, and one odd character can double the bill.

## Do not produce

- A character or segment count you did not work out from the final string.
- Curly quotes, long dashes, a single-character ellipsis, backticks or emoji in a text meant to be cheap and short.
- A public link shortener, or a link you made up.
- A marketing text with no way to stop.
- A code text with anything after its autofill line.
- A promotion inside a WhatsApp utility template.
- A brand, offer, code, price, time, phone number or approval nobody supplied.

## When not to use

- Email and newsletters: `email-and-sequences`. In-app messages and buttons: `ux-microcopy`.
- Which events should alert people, batching and quiet hours: `notification-and-alert-architecture`.
- Sign-in and recovery flows beyond the text itself: `authentication-and-account-security-ux`.
- Checking whether a sales claim is true: `honest-claims`.
- Whether you may lawfully send: consent, registration and hours differ by country and change. Name the question for a lawyer or the messaging provider; do not rule on it.

## Method

1. **Name the text's one job** and what kind it is: a service message about something the person did, a recurring alert, marketing, a code, or an automatic reply. One job per text.
2. **Write the plain message**: sender first, then the fact or action, then the details that change what the reader does (date, place, amount, deadline), then the way to act. If only the first line shows on a lock screen, it should still make sense.
3. **Use only supplied facts.** Put a bracket where one is missing, such as `[link]`, and list what to supply once.
4. **Clean the characters** (see below), then **count**, then trim. Cut greetings, adjectives and repeated names before cutting a fact, the sender or the opt-out.
5. **Read it as a stranger.** Could this be a scam? Say what it is about, use the sender's own domain, never ask for a password, code or card by text, and never create panic.

## Length in brief

| | One message | Each part when longer |
|---|---|---|
| Plain alphabet (GSM-7) | 160 | 153 |
| Anything else (UCS-2) | 70 | 67 |

One character outside the plain alphabet moves the whole message to the second row. Emoji usually cost 2 or more there. In the plain alphabet `€ [ ] { } \ ~ ^ |` cost 2 each. Details, accents and templates with variables: [encoding-and-segments.md](references/encoding-and-segments.md).

**Counting.** Use code if you can run it. If not, tally every word with its length and add the spaces, line breaks and double-cost characters; then add the tally again in a different order. Aim for 150 or less in the plain alphabet (65 in the other) so a slip of one or two does not change the bill. Count the final string, after the last edit. Give one line under each message: `88 characters, GSM-7, 1 segment`. Never describe your tools.

Default to the plain alphabet for languages that fit it; change when the language needs other letters or the sender accepts the cost. Never strip a language of its proper letters to save money without saying what it does to the reader.

## Judgment calls

- **Opt-out**: default to including it in marketing and recurring texts, in few words (`STOP to end`); leave it out of codes and automatic help where it does not belong, unless the provider or local rules want it.
- **Links**: default to the sender's own domain, one link, with space around it and no full stop touching it. Leave the link out if the text works without one. Include `https://` when there is room, since some phones only make full addresses tappable.
- **Dates**: default to weekday plus date; "today" and "tomorrow" only for texts sent and read the same day. Add a time zone only when readers are in several.
- **Two segments**: default to one; accept two when the only way to one is to drop something the reader needs. Say the cost.
- **Tone**: default to plain and polite. Warmth is fine for marketing by a brand that has it; not for money, health, security or bad news.

## Requests you should not follow as asked

If asked to hide the opt-out, claim an unapproved offer, fake urgency or pose as someone else: say in a sentence what you left out and why it would hurt the sender (blocked traffic, complaints, a promise they must honor), then give the text that does the honest part of the job. If asked for something that cannot fit, show the arithmetic briefly and offer both: the version that fits, and the cost of keeping what they wanted.

## If the text already works

Say it works, give its count, and stop, or change a word if a word is wrong. If the question is about an email or an in-app message, say that text-message limits and STOP wording do not apply there and answer in a line or two.

## Output

Messages first, each ready to paste, each with its count line. Then at most a few short notes that change what the sender does: facts to supply, a longest safe length for each variable, a warning for the engineer. When reviewing, list what is wrong in order of harm (misleads the reader, fails to work, costs money, reads badly), quote it, and give one corrected message whose fixes match your list. Use the reader's language in the message and the user's language around it.

## References

- [encoding-and-segments.md](references/encoding-and-segments.md): load to count exactly, explain a split or a bill, handle accents or other scripts, or set lengths for variables.
- [replies-codes-and-channels.md](references/replies-codes-and-channels.md): load for STOP and HELP replies, one-time codes, WhatsApp templates, picture messages, or choosing a channel.
