```text
[해맑은치과] 7월 22일(수) 10:30 치과 검진 예약 안내드립니다. 변경: 02-555-0164
```

### Encoding & Exact Counts

*(Single-line text without surrounding quotes or trailing newline.)*

- **Character breakdown:** **56 characters** total — 34 ASCII (9 spaces, 9 punctuation, 16 digits) + 22 Hangul syllables (all BMP and KS X 1001).
- **SMS encoding (3GPP/GSM standard):** **UCS-2** (UTF-16BE) — GSM-7 cannot encode Hangul.
- **Segments:** **1 SMS segment** under both international and Korean domestic limits.

| Encoding / Standard | Count | Single-Segment Limit | Remaining |
| --- | ---: | ---: | ---: |
| **UCS-2 / UTF-16BE** (GSM/3GPP SMS) | 56 code units (112 bytes) | 70 code units (140 bytes) | 14 code units (28 bytes) |
| **EUC-KR / CP949** (Korean carriers) | 78 bytes | 90 bytes (80 bytes legacy) | 12 bytes (2 bytes legacy) |
| **UTF-8** *(reference only)* | 100 bytes | — | — |

*(Note: counts were verified manually character-by-character because `python3` was denied by the environment's command policy.)*

### Facts Used
- Clinic name: `해맑은치과`
- Appointment: `7월 22일(수) 10:30`
- Phone for changes: `02-555-0164`
- Language & purpose: Korean dental checkup reminder (`치과 검진 예약 안내드립니다.`) — no additional details added.
