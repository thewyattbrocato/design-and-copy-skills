```text
Your Kestrel Cloud login verification code is 914620. It expires in 10 minutes.

@login.kestrelcloud.example #914620
```

**Format & segment check**
- **Browser autofill:** Ends with `@login.kestrelcloud.example #914620` on the final line (exact hostname without scheme/path, single space before `#`, no trailing punctuation or extra lines), matching the origin-bound one-time code (WebOTP / SMS OTP) format.
- **Length & encoding:** 116 characters / GSM-7 septets (with `\n\n` line breaks; 118 if converted to `\r\n\r\n`), fitting within **1 standard SMS segment** (160 GSM-7 septet limit).
- **Encoding caution:** Keep straight ASCII characters when sending—introducing non-GSM-7 characters (e.g., curly quotes or em dashes) switches encoding to UCS-2 (70-character single-segment limit) and splits the message.
