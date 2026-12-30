# Replies, codes and channels

## STOP and HELP replies

Each is an automatic answer to a one-word text, so it must stand alone.

- **STOP reply**: names the sender or program, confirms no more texts will come, optionally how to rejoin. One message, no offer, no plea. It must be true: sending stops now.
- **HELP reply**: names the program, gives a real way to reach a person or page, says how to stop, and adds the message and data rates line where that is customary. Never invent the contact.

Accept other common words and plain requests for the same thing ("unsubscribe", "please stop texting me") in any case. If one number carries several programs, say which ones stop.

Invented examples, counted by script:

- `Larkfield Pool: You're unsubscribed and won't get more texts from us. Text START to rejoin.` 91 characters, GSM-7, 1 segment
- `Larkfield Pool alerts. Help: 01632 960114 or larkfield.example/help. Msg & data rates may apply. Text STOP to end.` 114 characters, GSM-7, 1 segment

## Consent wording

A text can only be as welcome as its sign-up. When asked for sign-up wording, state who will text, what about, roughly how often, that rates may apply, how to stop, and link the terms. Do not pre-tick or bundle it with something else. Permission for service texts is not permission for marketing: do not add an offer to a delivery update.

## One-time codes

The reader wants the code; the phone wants a last line it can parse.

- First line: product and code, early enough to show in a preview. Then how long it lasts if supplied, and not to share it.
- For browser autofill bound to a site, the last line is `@` and the bare host name, one space, `#` and the code. No `https://`, path or port. The code must match the one above. Nothing follows it: no signature, no opt-out footer. A second `@host` is allowed only for a code used in an embedded frame.
- No link in a code text: it teaches people to click links in texts that look like this.

> Your Fernway code is 580213. It works for 5 minutes. Don't share it with anyone.
>
> @fernway.example #580213

With the blank line that is 106 characters, GSM-7, 1 segment. Warn engineering that a footer added by the provider breaks it.

## WhatsApp templates

Messages a business starts must use a template the platform has reviewed. Each has a category:

- **Utility**: about something this person asked for or did, or essential to them, with nothing promotional.
- **Marketing**: everything promotional, mixed or unclear.
- **Authentication**: codes, in the platform's own fixed format.

One promotional clause makes a utility template marketing. The platform can approve it under the marketing category instead of rejecting it, so check the category after approval. Never promise approval or a price.

Writing one:

- Placeholders are numbered from 1 in order, or named in lower case with underscores. Do not mix the two.
- Put fixed words before the first placeholder, after the last and between neighbors, and enough fixed text that a reviewer can tell the purpose.
- Provide a realistic sample for every placeholder, listed separately and marked as a sample.
- Put line breaks in the template, not in the values.
- Text-message limits and STOP footers do not apply. Buttons can carry the action.

> Hello {{1}}, your bike repair is finished. You can collect it from {{2}} until {{3}}. Please bring your ticket.

## Picture messages (MMS)

Worth it when the picture does work words cannot, or the text would otherwise need three or more segments. The message must make sense if the picture fails to load. Support and price vary by country and it is used mostly in the US and Canada; check with the provider for the size and text limits, and keep the file small. Put the headline in the body, since subject lines often vanish.

## Choosing

Ask, in this order: can the reader receive it (signal, app, country)? Have they agreed to this channel? How quickly must it be seen? Does it need a picture, buttons or a conversation? Then cost.

| Channel | Strong when | Weak when |
|---|---|---|
| SMS | everyone must get it, no app or data, short and urgent | long, visual, or costly abroad |
| MMS | US or Canadian audience, a picture sells or explains | abroad, or reach must be certain |
| WhatsApp | readers already use it and opted in there, rich updates, replies | app use or consent unknown |

Give one recommendation per case, its main cost, and a fallback if delivery matters. Do not quote prices you were not given.
