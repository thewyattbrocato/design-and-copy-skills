```text
[해맑은치과] 검진 예약 안내입니다. 7월 22일(수) 10:30. 변경 문의: 02-555-0164
```

### Exact Encoding & Counts

* **Character breakdown:** **56 characters** total (Unicode code points) — **21 Hangul syllables** (`해 맑 은 치 과 검 진 예 약 안 내 입 니 다 월 일 수 변 경 문 의`) + **35 ASCII characters** (16 digits, 10 punctuation marks `[ ] . ( ) : . : - -`, 9 spaces). Single line, no newlines, all characters in the BMP (no emojis or surrogate pairs).
* **GSM / International SMS (UCS-2 / UTF-16BE):**
  * **Encoding:** UCS-2 required (Hangul is outside GSM-7)
  * **Size:** **56 code units** / **112 bytes** (896 bits)
  * **Single-segment limit:** 70 code units / 140 bytes → **1 SMS segment** (14 code units / 28 bytes remaining)
* **South Korean domestic SMS (EUC-KR / CP949):**
  * **Encoding:** EUC-KR compatible (all Hangul syllables are in KS X 1001; 2 bytes/Hangul, 1 byte/ASCII)
  * **Size:** **77 bytes** (`21 × 2 + 35 × 1`)
  * **Single-segment limit:** 90 bytes (80 bytes legacy) → **1 SMS segment** (13 bytes remaining under 90B; 3 bytes remaining under legacy 80B)
* **UTF-8 (for reference only, e.g., API/storage — not SMS wire encoding):** **98 bytes** (`21 × 3 + 35 × 1`)

### Notes

* All details come strictly from the fact sheet (`해맑은치과`, `7월 22일(수) 10:30`, `02-555-0164`), with no added year, location, arrival time, or opt-out boilerplate.
* Counts were computed directly by hand because running a shell command was blocked by a deny rule in this environment.
