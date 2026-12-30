**The provider is billing you correctly. The culprit is the curly apostrophe in "We’ll".**

A text gets 160 characters only if every character is in the basic SMS alphabet (GSM-7). The curly `’` isn't, so the **whole message** switches to Unicode, where a single text holds 70 characters, or 67 per part when split. Your message is 151 characters, which makes 3 parts.

**The fix:** replace `’` with a straight `'`. This version should bill as 1 message:

```
Hi Dana, your table at Olive & Rye is booked for Friday at 7pm. We'll hold it for 15 minutes. Reply C to confirm or X to cancel. Reply STOP to opt out.
```

Edit it in the template your system actually sends from. Phones and word processors often turn straight apostrophes curly ("smart punctuation"), so type it directly there and send yourself a test. Then check that the provider's log shows 1 segment.

**Watch the length.** You only have 9 characters to spare, and longer names, days or times use them up. "Wednesday at 12:30pm" leaves room for a name of only 6 letters. Changing "Reply C to confirm or X to cancel" to "Reply C to confirm, X to cancel" buys you 2 more.

**Accented names** can cause the same problem. Some, like é, are fine, but others, like á or í, switch the message back to Unicode. Many providers have a "smart encoding" setting that swaps curly punctuation for plain characters, but check whether it covers accented letters too.
