# FernLedger — 90-Second Homepage Walkthrough Script

**Runtime:** 1:30 (90 seconds)  
**Spoken word count:** 172 words (~115 WPM overall; ~130 WPM while speaking, with ~11 seconds of deliberate visual pauses for real-app actions and reading)  
**Format:** Real web app screen recording + closed captions + self-contained accessible narration

---

## Scene-by-Scene Script

| Timecode | Real Web App Visual & Cursor Direction | Optional On-Screen Callout *(keep outside caption safe zone)* | Accessible Narration (Voiceover) |
| :--- | :--- | :--- | :--- |
| **0:00–0:15** *(15s)* | Open directly on the calm, idle FernLedger web app showing the **Inbox** tab. Hold steady (no rapid zooms). Keep a brief subtle title lower-left if desired: `FernLedger`. | `Bookkeeping for small architecture studios` | "At small architecture studios, partners spend Friday afternoons matching contractor PDF invoices to project phases in spreadsheets. FernLedger is a bookkeeping tool built for that workflow. Here is a walkthrough of the web app." |
| **0:15–0:36** *(21s)* | Move the cursor smoothly to a sample contractor PDF invoice file, drag it onto the **Inbox** tab, and release. Pause ~1–2s as it loads. Hold on the extracted fields—**vendor name**, **amount**, and **project code**—so viewers can read all three clearly. | `Drop PDF → Vendor · Amount · Project Code` | "Start on the Inbox tab. Drag a contractor PDF invoice and drop it onto the tab. Once it loads, FernLedger reads three details from the invoice and shows them on screen: the vendor name, the amount, and the project code." |
| **0:36–0:59** *(23s)* | Move focus to the **one-click match** button for the line item and select it once. Pause ~1.5s as the line item assigns to the project phase. Display a sample phase that exceeds its budget by more than 10% so the **budget overrun flag** is clearly visible with readable text (not color alone). Hold steady. | `One-click match · Flags overruns > 10%` | "Next, select the one-click match button for that line item. FernLedger assigns the line item to the right project phase. If a phase goes more than ten percent over budget, FernLedger flags the budget overrun on screen, so you see it before you export." |
| **0:59–1:15** *(16s)* | Move focus to the **Export** control and open the export view/options so both formats—**CSV** and **QuickBooks-ready journal batch**—are legible at once. Select one option (placeholder: confirm which format to click in the final recording) and pause ~1.5s on the export state. | `CSV or QuickBooks-ready journal batch` | "Finally, open export and choose your format: a clean CSV or a QuickBooks-ready journal batch. Select the option you want to export your file from the web app." |
| **1:15–1:30** *(15s)* | Return smoothly to a clean overview of the matched line item and overrun flag, then transition gently (simple fade, no flash) to a high-contrast end card showing the **FernLedger** wordmark and tagline. Hold silently for the final ~1.5–2s. | `FernLedger` + *[Insert verified homepage CTA, if used]* | "Drop a contractor PDF invoice on Inbox. Match with one click, flagging overruns above ten percent. Export CSV or a QuickBooks-ready journal batch. That is FernLedger." |

---

## Closed Captions (`captions.vtt`)

All cues are verbatim with the voiceover (using `10%` for quick visual scanning), capped at 2 lines per cue, at most 39 characters per line, and paced between 9.2 and 16.5 characters per second.

```vtt
WEBVTT

00:00.000 --> 00:05.000
At small architecture studios, partners
spend Friday afternoons

00:05.000 --> 00:09.000
matching contractor PDF invoices
to project phases in spreadsheets.

00:09.000 --> 00:12.500
FernLedger is a bookkeeping tool
built for that workflow.

00:12.500 --> 00:15.000
Here is a walkthrough of the web app.

00:15.500 --> 00:18.000
Start on the Inbox tab.

00:18.000 --> 00:22.500
Drag a contractor PDF invoice
and drop it onto the tab.

00:24.000 --> 00:29.500
Once it loads, FernLedger reads three
details from the invoice and shows them

00:29.500 --> 00:35.000
on screen: the vendor name, the amount,
and the project code.

00:36.500 --> 00:40.500
Next, select the one-click match button
for that line item.

00:40.500 --> 00:45.000
FernLedger assigns the line item
to the right project phase.

00:46.500 --> 00:50.500
If a phase goes more than 10%
over budget,

00:50.500 --> 00:54.500
FernLedger flags the budget overrun
on screen,

00:54.500 --> 00:57.500
so you see it before you export.

00:59.500 --> 01:03.500
Finally, open export
and choose your format:

01:03.500 --> 01:08.500
a clean CSV or a QuickBooks-ready
journal batch.

01:09.000 --> 01:14.000
Select the option you want to export
your file from the web app.

01:15.500 --> 01:19.000
Drop a contractor PDF invoice on Inbox.

01:19.000 --> 01:23.000
Match with one click, flagging overruns
above 10%.

01:23.000 --> 01:26.500
Export CSV or a QuickBooks-ready
journal batch.

01:26.500 --> 01:28.500
That is FernLedger.
```

*(Note: Timecodes are aligned to a calm 130 WPM read; nudge cue boundaries during final audio edit so each line matches the recorded waveform.)*

---

## Recording & Accessibility Notes

- **Self-contained narration:** Every action names the control and outcome (`Inbox tab`, `one-click match button`, `budget overrun flag`, `export`), so viewers relying on audio alone do not need to guess what “this” or “here” refers to.
- **No color-only cues:** During the 0:36–0:59 overrun beat, make sure the app’s visible text label/icon for the >10% budget overrun flag is legible—do not rely on a red highlight alone.
- **Caption safe zone & transcript:** Ship `captions.vtt` as toggleable closed captions (high contrast, bottom center) and keep UI targets and optional callout text out of the bottom ~15% of the frame. Pair the video player with a plain-text transcript on the homepage.
- **Motion & pacing:** Record at a steady viewport scale with deliberate cursor movement, visible click/focus states, and no flashing transitions or music bed loud enough to compete with narration.
- **Pronunciation:** `Fern-LED-ger`; spell out `PDF` and `CSV` as individual letters; read `QuickBooks-ready` naturally with a slight pause before `journal batch`.
- **Facts excluded / placeholders to verify before recording:**
  - Use synthetic sample data in the recorded workspace (no real client invoices or names).
  - No customer count, time-saved claim, pricing tier, free trial, AI/OCR claim, or live QuickBooks sync claim appears in the script.
  - Replace the end-card CTA placeholder only with your live, verified homepage button text (and avoid naming a plan or trial unless verified separately).
