**Your provider is almost certainly billing correctly. The cause is the curly apostrophe (`’`) in "We’ll".** Replace it with a straight one (`'`) and the same message bills as 1 instead of 3.

```
Hi Dana, your table at Olive & Rye is booked for Friday at 7pm. We'll hold it for 15 minutes. Reply C to confirm or X to cancel. Reply STOP to opt out.
```
151 characters, GSM-7, 1 segment

**Why it happens:** the 160 limit applies only to the basic SMS character set. A single character outside it, such as `’`, switches the whole text to another encoding (UCS-2). That allows 70 characters in a single text, or 67 per part when it's split. Your 151 characters therefore become 3 parts.

**What to do**

1. **Fix the saved template, not just one message.** Type the apostrophe directly into your booking or SMS system. Word processors and phones often turn `'` into `’` automatically, so pasting from them can bring the problem back. If there's a "smart encoding" or "replace special characters" setting, turn it on.
2. **Send yourself a test** and check that the provider's log shows 1 segment.
3. **Watch the parts that change.** You have only 9 characters to spare. With "Dana" and "Friday at 7pm", a name can be up to 13 characters. With "Wednesday at 12:30pm", it can be only 6 before the text splits into 2. If long names are common, drop "Hi " and the comma after the name to gain 4 characters.
4. **Check guest names with accents.** Some, such as á, í or ç, will also switch the text to the costlier encoding. You can leave the name out for those guests if you'd rather not alter its spelling.
