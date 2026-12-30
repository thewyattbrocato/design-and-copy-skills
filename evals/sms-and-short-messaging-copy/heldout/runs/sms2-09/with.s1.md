```text
[해맑은치과] 7월 22일(수) 10:30 검진 예약 안내입니다. 변경 문의: 02-555-0164
```
55/70 code units | UCS-2 | 1 segment

- **Encoding breakdown:** Korean Hangul requires **UCS-2** (all 55 characters are BMP: 21 Hangul syllables + 34 ASCII characters, each 1 UTF-16 code unit / 2 bytes = 110/140 bytes, leaving 15 units of headroom). Inside UCS-2, `[` and `]` count as 1 code unit each (the 2-septet escape cost applies only in GSM-7). Crossing 70 units adds a 6-byte UDH, shrinking every segment to 67 code units (2 segments max out at 134).
- **Gateway caveats:** If sent through a domestic Korean gateway that uses **EUC-KR** (90-byte SMS limit), this exact message is **76/90 bytes** (21 Hangul × 2 bytes + 34 ASCII × 1 byte) — still 1 segment with 14 bytes of headroom. Ensure no automatic signature or extra line longer than 15 UCS-2 code units (or 14 EUC-KR bytes) is appended by your sending platform.
