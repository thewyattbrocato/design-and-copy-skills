**The provider is most likely billing you correctly. The culprit is the apostrophe in "We’ll".** It's a curly one (`’`) rather than a straight one (`'`).

A text gets 160 characters only if every character is in the basic SMS alphabet (GSM-7). The curly apostrophe isn't, so the **whole message** switches to another encoding (UCS-2), where long texts are split into chunks of 67 characters. Yours is 151 characters, which makes 3 chunks.

**The fix:** replace that one character, and the message drops from 3 billed texts to 1. Copy this into your template:

```
Hi Dana, your table at Olive & Rye is booked for Friday at 7pm. We'll hold it for 15 minutes. Reply C to confirm or X to cancel. Reply STOP to opt out.
```

**To keep it at 1:**

- **Turn off "smart quotes"** wherever you edit the template, or it may curl the apostrophe again. Word processors and phones often do this automatically. Some SMS providers also have a "smart encoding" setting that swaps these characters for you.
- **Watch the length.** You only have 9 characters to spare. A longer name, "Wednesday" instead of "Friday", or "7:30pm" instead of "7pm" can add up, and anything over 160 becomes 2 texts. Changing "We’ll hold it for 15 minutes" to "We'll hold it 15 min" frees 8 more.
- **Check guest names.** Some accented letters, such as á, í, ó and ú, also trigger the switch, while others like é and ñ are fine. So an occasional booking may still bill as more than one.

After updating the template, send yourself a test and check that the provider's log shows 1 segment.
