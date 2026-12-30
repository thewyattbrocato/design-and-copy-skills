**The provider is almost certainly billing you correctly. The cause is the curly apostrophe in "We’ll".** A standard text fits 160 characters, but one character outside the basic SMS alphabet switches the whole message to a different encoding. The limit then drops to 70, or 67 per part when split. Your message is 151 characters, so it takes 3 parts (67 + 67 + 17).

Replace `’` with a straight `'` and paste this:

```
Hi Dana, your table at Olive & Rye is booked for Friday at 7pm. We'll hold it for 15 minutes. Reply C to confirm or X to cancel. Reply STOP to opt out.
```
151 characters, GSM-7, 1 segment

**What to do**
- **Fix the template where it's stored,** not just one message. If you retype the apostrophe and it turns curly again, turn off "smart quotes" on that device, or write "We will" (153 characters, still 1 segment).
- **Send yourself a test** and check that the provider logs it as 1 segment.
- **Watch longer bookings.** You only have 9 characters to spare. "Wednesday" and "12:30pm" use 7 of them, leaving room for a name of just 6 letters.

For more room, this version drops "Hi" and shortens the opt-out line:

```
Dana, your table at Olive & Rye is booked for Friday at 7pm. We'll hold it for 15 minutes. Reply C to confirm or X to cancel. STOP to opt out.
```
142 characters, GSM-7, 1 segment

With this one, names up to 15 characters fit even on a Wednesday at 12:30pm.

Some accented letters in guest names, such as á, í or ë, also trigger the 70-character limit. Your provider may have a "smart encoding" setting that swaps curly punctuation for plain characters automatically, but don't count on it to handle accented names.
