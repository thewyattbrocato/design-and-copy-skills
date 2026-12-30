```text
Your Kestrel Cloud login verification code is 914620. It expires in 10 minutes.

@login.kestrelcloud.example #914620
```

**Format & segment checks**
- **Origin-bound autofill (WebOTP / domain-bound OTP):** The last line uses `@login.kestrelcloud.example #914620` — exact hostname (no scheme or trailing slash), single space, `#`, then the code. Do not append any text, blank lines, signatures, URLs, or phone numbers after that line.
- **Encoding:** All characters are in the basic GSM-7 alphabet (1 septet each; no extended GSM-7 or Unicode characters). Send as **GSM-7** — forcing UCS-2 would cut the single-segment limit to 70 characters and split this into 2 segments.
- **Length:** **116 GSM-7 septets** with LF (`\n\n`) line breaks (118 with CRLF `\r\n\r\n`), fitting in **1 standard SMS segment** (160-septet limit) with 44 septets to spare.
