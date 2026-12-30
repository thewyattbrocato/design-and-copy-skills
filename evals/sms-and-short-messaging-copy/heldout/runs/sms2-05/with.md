```text
Kestrel Cloud: Your login code is 914620. It expires in 10 minutes. Never share this code.

@login.kestrelcloud.example #914620
```
127/160 septets | GSM-7 | 1 segment

- **Protect the last line:** configure your SMS gateway so it does not append any trailing newline, punctuation, signature, or footer after `@login.kestrelcloud.example #914620`, and keep the hostname bare (no `https://`, port, or path) so browser autofill parses it cleanly.
- **Headroom for live codes:** you have 33 septets left with LF line breaks (31 if your gateway converts line breaks to CRLF), so standard 4–10 digit codes stay comfortably in 1 GSM-7 segment as long as no non-GSM characters (such as curly quotes or dashes) are introduced.
