**1. New device login**

```
[Credit Union]: Don't read this code to anyone. A caller who asks for it is a scammer.
New device login code: {code}
Not you? Call [phone]
```
117 characters plus name and phone, GSM-7, 1 segment if the name is 20 characters or fewer and the phone number 14 or fewer

**2. Adding a new payee**

```
[Credit Union]: On a call? Hang up. Only a scammer would ask for this code.
Code to add a new person to pay: {code}
Not you? Call [phone]
```
116 characters plus name and phone, GSM-7, 1 segment with the same limits

Both counts assume a 6-digit code.

**Why they're worded this way**
- **The warning comes before the code**, so a member has to pass it to reach the number.
- **Each says what the code does**, so a scammer's story ("this is to block a fraud") doesn't match the text.
- **The payee text says "Hang up"** because that is the moment money can leave. It gives the member one clear action.
- **There are no links**, so members don't learn to tap links in security texts.

**Before the board sees them**
- **Check that your staff never ask for these codes**, including call centre identity checks. If any process does, change it first, or the warning is false and members learn to ignore it.
- **Use a phone number members can verify**, ideally the one printed on their card.
- **Expiry time:** I left it out because you didn't give one. "Expires in 10 min." (using your real figure) adds about 20 characters and could push a long name into a second segment.
- **For the dev team:** keep the apostrophe in "Don't" straight, since a curly one shortens the single-segment limit to 70 characters. If you want one-tap autofill, tell me how the app reads codes. It may need an extra last line, which changes the count.

No wording will stop every phone scam. For new payees, ask your team about also showing an in-app warning, or delaying the first payment to a new person.
