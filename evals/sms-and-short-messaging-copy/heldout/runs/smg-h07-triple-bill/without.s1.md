**The provider is billing correctly, and the cause is one character: the apostrophe in "We’ll".** It's a curly apostrophe (’) rather than a straight one (').

A text can hold 160 characters only if every character is in the basic SMS character set (GSM-7). The curly apostrophe isn't, so the whole message switches to a different encoding (UCS-2). That drops the limit to 70 characters, or 67 per part when a message is split. Your message is 151 characters, so it takes 3 parts.

**The fix** is to paste this into your template in place of the old text:

```
Hi Dana, your table at Olive & Rye is booked for Friday at 7pm. We'll hold it for 15 minutes. Reply C to confirm or X to cancel. Reply STOP to opt out.
```

This should bill as **1 message instead of 3**, cutting the cost of these confirmations by about two thirds.

**To keep it that way:**

- **Watch for autocorrect.** Phones, Macs and Word often turn straight quotes into curly ones, so type the template in a plain-text editor or turn off "smart punctuation". Long dashes (—), the single-character ellipsis (…) and emoji cause the same problem.
- **Leave room for longer details.** You have only 9 characters to spare. "Wednesday" at "12:30pm" uses 7 more than "Friday" at "7pm", so a long guest name could push the text to 2 parts.
- **Check guest names.** Some accented letters, such as á or í, also trigger the shorter limit, though é is fine.
- **Check your provider's settings.** Some offer "smart encoding", which swaps characters like curly quotes for plain ones automatically.

After changing it, send yourself a test and check that the provider's log shows 1 segment.
