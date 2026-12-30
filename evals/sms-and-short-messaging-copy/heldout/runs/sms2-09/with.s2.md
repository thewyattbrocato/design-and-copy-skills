[해맑은치과] 7월 22일(수) 10:30 검진 예약 안내입니다. 변경 문의: 02-555-0164

`55/70 code units | UCS-2 | 1 segment`

- **Exact encoding and counts:** **UCS-2** is required for Hangul. The string has **55 visible characters** and **55 UTF-16 code units** (21 Hangul syllables + 16 digits + 9 ASCII punctuation marks + 9 spaces; all in the BMP, no non-BMP characters or newlines), using **110 of 140 bytes** and leaving **15 code units** of headroom before the 6-byte UDH splits a message into 67 code units per segment. Note that `[` and `]` count as 1 code unit each in UCS-2 (they only double inside GSM-7), and the clinic name, date, time, and purpose all appear within the first 37 characters.
- **Carrier and fact notes:** On domestic South Korean SMS gateways using EUC-KR, this message is **76 bytes** (21 Hangul × 2 + 34 ASCII × 1), fitting within a single 90-byte segment with 14 bytes of headroom—verify that no auto-appended signature or prefix pushes it over either limit. Only the supplied facts are included (no year, address, patient name, or cancellation policy); confirm the year if sending far in advance.
