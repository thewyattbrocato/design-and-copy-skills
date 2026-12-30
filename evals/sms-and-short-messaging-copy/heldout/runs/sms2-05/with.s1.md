```text
Kestrel Cloud: Your login code is 914620. It expires in 10 minutes. Never share this code.

@login.kestrelcloud.example #914620
```
`127/160 septets | GSM-7 | 1 segment`

- **Keep the last line clean:** Configure your SMS sender not to append a signature, footer, punctuation, or trailing newline after `@login.kestrelcloud.example #914620`, and keep `https://`, ports, and paths out of that line so browser autofill parses it reliably.
- **Template headroom:** Fixed boilerplate is 115 septets (LF newlines), leaving 45 septets for both occurrences of the code — a numeric code up to 22 digits still fits in 1 GSM-7 segment (or 21 digits if your gateway converts `\n` to `\r\n`, which adds 2 septets). Keep all characters in standard GSM-7 so the message does not switch to UCS-2 (70 code units per segment).
