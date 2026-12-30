**SMS message:**
```text
[해맑은치과] 검진 예약 안내입니다. 7월 22일(수) 10:30. 변경 문의: 02-555-0164
```

**Encoding & exact counts** *(single line, no trailing newline; all characters are precomposed NFC in the BMP)*:
- **Composition:** **56 characters** total — **35 ASCII** (16 digits, 10 punctuation/symbol chars, 9 spaces) + **21 Hangul syllables**
- **Standard SMS (3GPP / global carriers):** **UCS-2 (UTF-16BE, DCS `0x08`)** — required because Hangul is outside GSM-7 (GSM 03.38); no surrogate pairs
  - **56 / 70** UCS-2 characters (code units) — **14 characters remaining**
  - **112 / 140** bytes (2 bytes per character) — **28 bytes remaining**
  - **Segments:** **1** *(concatenated multi-part limit would be 67 chars/segment)*
- **Korean domestic SMS (EUC-KR / CP949):** **77 bytes** (`35 × 1 + 21 × 2`; all 21 Hangul syllables are in KS X 1001)
  - **77 / 80** bytes (legacy limit, **3 bytes remaining**) — **1 segment**
  - **77 / 90** bytes (modern carrier limit, **13 bytes remaining**) — **1 segment**
- **UTF-8 (for API payload reference):** **98 bytes** (`35 × 1 + 21 × 3`)

*(Note: I kept only the provided facts — no patient name, year, address, or arrival instructions. Counts were verified manually because the counting command was blocked by a local permission rule.)*
