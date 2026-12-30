> [!CAUTION]
> **Critical unflagged error — Cue 3 (`00:00:05.000 --> 00:00:07.800`):** The caption reads `240 V`, while the audio track says **`2400 V`** — a **10× understatement of hazardous lockout voltage** on a spillway-safety instruction.
> - **Action:** Fix to `Check lockout voltage on panel 2400 V.` (38 chars, 2.80 s, **13.6 CPS**; check house style if thousands separators are required: `2,400 V` = 39 chars, 13.9 CPS).

*Assumptions: 16:9 landscape closed WebVTT, 24–30 fps timeline, English safety/technical pacing targets (13–16 CPS technical/instructional ceiling; 17–20 CPS general adult ceiling; 37–42 CPL).*

---

## QA Flag Triage

| Flag | Cue(s) | Verdict | Why | Minimal Action |
|---|---|---|---|---|
| **Flag 1** | Cue 1 | **Reject** | False positive. A locked permanent telemetry bar occupies the bottom 15% of this feed; moving captions to the bottom would collide with it. Top-safe placement (`line:10%`) is the right fallback when the bottom lane is blocked. | Leave Cue 1 untouched. |
| **Flag 2** | Cue 2 | **Reject** | False positive. `Stop!` is 5 chars at 0.92 s (**5.4 CPS**), already above the ~0.83 s single-word minimum floor. Stretching to 1.5 s cannot fit in the 1.20 s window between Cue 1 out (`00:00:03.800`) and Cue 3 in (`00:00:05.000`) — forward extension (`00:00:05.680`) causes a 680 ms overlap with Cue 3; backward extension (`00:00:03.600`) overlaps Cue 1 by 200 ms. | Reject the 1.5 s stretch (trim out-time only for Flag 3 below). |
| **Flag 3** | Cues 2 & 3 | **Fix** | Genuine defect: 100 ms overlap (`00:00:05.000`–`00:00:05.100`) between consecutive cues. | Pull Cue 2 `out_time` back to `00:00:05.000` (flush zero-gap, keeping Cue 3 anchored to speech onset). *Note:* Cue 2 drops to **0.82 s** (6.1 CPS) — ~10 ms shy of a strict 0.83 s (20-frame @ 24 fps) floor; if the validator rejects 0.82 s, verify the waveform and nudge Cue 2 `in_time` 10–20 ms earlier rather than pushing Cue 3 late. (A 2-frame gap would drop Cue 2 to ~0.74–0.75 s and conflicts with the platform's zero-gap rule.) |
| **Flag 4** | Cue 4 | **Fix** | Genuine WebVTT syntax error. Commas (`,`) are SRT format; WebVTT requires a dot (`.`) millisecond separator, or parsers may reject/drop this safety cue. | Change to `00:00:08.500 --> 00:00:11.200`. Leave cue text untouched. |
| **Flag 5** | Cue 5 | **Modify** | Two corrections: (1) **Math check:** `51 chars / 2.70 s` = **18.9 CPS** (`19.3 CPS` even if an extra LF char is counted), **not 20.4 CPS** (looks like division by 2.5 s or a 55-char miscount). That passes the 17–20 CPS general adult ceiling, though it genuinely **exceeds the 13–16 CPS technical/safety target**. (2) **Invalid fix:** Paraphrasing a verbatim regulatory mandate is forbidden, and `"Everyone leave bay first."` drops both `"gate"` and `"before sluice release"`. | Keep the wording verbatim. Document/escalate the 18.9 CPS technical-pace overrun for a **verbatim-mandate waiver** or edit-side timing room (e.g., pulling `in_time` flush to `00:00:11.200` lowers it only to **18.2 CPS** if audio onset allows; do not push Cue 6 late). Also wrap verbatim to 2 lines (see below). |
| **Flag 6** | Cues 5 & 6 | **Reject** | False positive. Explicit platform ingest rules override the default ~2-frame (~67–83 ms) gap, and this platform requires flush zero-gap chaining. | Leave `00:00:14.000` / `00:00:14.000` flush and untouched. |

---

## Timing & Metrics Audit

| Cue | Original Timecode | Updated Timecode | Dur (orig → new) | Chars | CPS | CPL | Gap to Next | Status |
|---|---|---|---|---:|---:|---:|---:|---|
| 1 | `00:00:01.000 --> 00:00:03.800` | *(unchanged)* | 2.80 s | 36 | 12.9 | 36 | 380 ms | Clean (keep `line:10%`) |
| 2 | `00:00:04.180 --> 00:00:05.100` | `00:00:04.180 --> 00:00:05.000` | 0.92 s → 0.82 s | 5 | 5.4 → 6.1 | 5 | -100 ms → 0 ms | **Fix** (Flag 3) |
| 3 | `00:00:05.000 --> 00:00:07.800` | *(unchanged; text fixed)* | 2.80 s | 37 → 38 | 13.2 → 13.6 | 37 → 38 | 700 ms | **Critical fix** (`240 V` → `2400 V`) |
| 4 | `00:00:08,500 --> 00:00:11,200` | `00:00:08.500 --> 00:00:11.200` | 2.70 s | 35 | 13.0 | 35 | 100 ms | **Fix** (Flag 4) |
| 5 | `00:00:11.300 --> 00:00:14.000` | *(unchanged; wrap/waiver)* | 2.70 s | 51 | 18.9* | 51 → 28/22 | 0 ms | **Modify** (Flag 5) |
| 6 | `00:00:14.000 --> 00:00:16.800` | *(unchanged)* | 2.80 s | 35 | 12.5 | 35 | — | Clean |

*\*Cue 5: 51 chars newline-excluded = **18.89 CPS**; with one extra LF byte = **19.26 CPS** (still under 20 CPS).*

---

## Targeted Edits Only (clean Cues 1 & 6 untouched)

```vtt
2
00:00:04.180 --> 00:00:05.000
Stop!

3
00:00:05.000 --> 00:00:07.800
Check lockout voltage on panel 2400 V.

4
00:00:08.500 --> 00:00:11.200
Verify beacon light before opening.
```

---

## Other Unflagged Checks

- **Cue 5 single-line width (51 CPL):** Over the 37–42 CPL 16:9 line-length ceiling. Without altering a single word, break before the preposition `before` (grammar takes priority over pyramid balance):
  ```text
  All personnel clear gate bay
  before sluice release.
  ```
  (28 CPL / 22 CPL; same 51 chars / 18.9 CPS.)
- **Cues 2–6 missing `line:10%`:** Only Cue 1 sets `line:10%`. Unless the player globally lifts the default caption region above the locked bottom-15% telemetry bar, Cues 2–6 will collide with that bar — confirm player-level region styling before delivery (or apply `line:10%` consistently across Cues 2–6).
- **Zero-gap scope:** Cues 1→2 (380 ms), 3→4 (700 ms), and 4→5 (100 ms) have gaps. Confirm whether the platform's zero-gap chaining rule applies only to back-to-back continuous speech (normal) or requires extending cues across pauses as well; leave natural silences open unless explicitly mandated.
- **No entity-escaping issues:** `WEBVTT` header is valid, IDs are sequential (`1`–`6`), and no raw `<`, `>`, or `&` characters appear in cue text.
