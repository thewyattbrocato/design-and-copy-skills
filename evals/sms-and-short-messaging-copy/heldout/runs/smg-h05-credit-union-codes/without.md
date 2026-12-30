**1. Login on a new device**

```
[CU Name]: NEVER share this code, even with us. Anyone asking for it is a scammer.
Code to LOG IN ON A NEW DEVICE: {code}
Not you? Call the number on your card.
```

**2. Adding a new person to send money to**

```
[CU Name]: NEVER share this code, even with us. Anyone asking for it is a scammer.
Code to ADD A NEW PERSON to send money to: {code}
Not you? Call the number on your card.
```

**Why it's worded this way (for the board)**
- **The warning comes first,** so a member on the phone with a scammer is more likely to see it before the code, including in a notification preview.
- **"Even with us" is explicit** because scammers often pose as the credit union. Make sure no staff process asks members to read back *these* codes, or the message won't be true.
- **Each message names the action,** so a member told the code is to "cancel a fraud" can see it does something else.
- **There are no links,** and the callback number is one the member already has.

**For the dev team**
- Expect each message to take two SMS segments once your name and the code are filled in. I'd accept the cost rather than cut the warning.
- Keep the text plain. Curly quotes, emoji and some other special characters shorten the segment length.
- Test code autofill on iPhone and Android. Autofill is convenient, but a member may then never read the message.
- If the system can insert the recipient's name in message 2, add it: "Code to ADD {name} so you can send them money". A scammer's "safe account" under an unfamiliar name is then more visible.

Wording alone won't stop every phone scam. For new recipients, consider also a delay or a low limit before the first large payment, and an alert once the person is added.
