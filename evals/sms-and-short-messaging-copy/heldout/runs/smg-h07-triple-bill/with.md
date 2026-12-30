**The provider isn't ripping you off. The culprit is the apostrophe in "We’ll".** It's a curly one (`’`), which isn't in the basic SMS character set. One such character switches the whole text to a different encoding, where long messages are split into parts of 67 characters instead of fitting 160 in one. Your text is 151 characters, so it's billed as 3.

**The fix is to use a straight apostrophe (`'`).** Paste this into your template:

```
Hi Dana, your table at Olive & Rye is booked for Friday at 7pm. We'll hold it for 15 minutes. Reply C to confirm or X to cancel. Reply STOP to opt out.
```

151 characters, GSM-7 (the basic set), **1 segment**

- **Keep it from coming back:** phones and word processors often turn `'` into `’` automatically ("smart punctuation"). Type the apostrophe directly in your SMS system, then send yourself a test and check the segment count on the bill or dashboard.
- **Watch longer bookings:** you only have 9 characters to spare. "Wednesday", "12:30pm" and a name like "Christopher" would push it to 2 messages.
- **Watch names too:** some accented letters, such as `á`, `í` or `ë`, also switch the encoding and can bring back the 3-message charge.

If you want more room, this version handles those longer bookings:

```
Hi Dana, your table at Olive & Rye is booked for Friday at 7pm. We'll hold it 15 min. Reply C to confirm, X to cancel, STOP to opt out.
```

135 characters, GSM-7, **1 segment**
