### FernLedger Homepage Walkthrough Script

- **Runtime:** 90 seconds (`0:00–1:30`)
- **Spoken word count:** 147 words (~135 WPM during active speech, with intentional pauses for drag-and-drop, state changes, and reading)
- **Format:** Real web app screen recording, accessible self-contained narration, closed captions, and a plain-text transcript below the homepage player
- **Voice note:** Calm, direct, conversational. Spell out **P-D-F** and **C-S-V** cleanly; keep background music very low or omit it entirely for speech clarity.

---

### Shot-by-Shot Script

| Time | On-Screen Direction (Real Web App) | Narration (Accessible) |
| :--- | :--- | :--- |
| **0:00–0:14**<br>*(14s)* | Start on a clean title frame or the FernLedger home view (`FernLedger — Bookkeeping for small architecture studios`). Optionally show a brief, clearly labeled *illustrative example* spreadsheet for 3–4 seconds, then transition calmly (no rapid zoom or flash) to the live FernLedger workspace. Pause briefly on the workspace before moving. | In small architecture studios, partners often spend Friday afternoons matching contractor PDF invoices to project phases in spreadsheets. Here is how FernLedger handles that workflow. |
| **0:14–0:32**<br>*(18s)* | Show the **Inbox** tab clearly highlighted. Move the cursor steadily to a sample contractor PDF invoice file and drag-and-drop it onto the Inbox tab. Pause **2–3 seconds** as FernLedger reads the file. Hold on the extracted fields so viewers can read the vendor name, amount, and project code. Keep sample values clearly non-confidential (fictional demo studio data). | Open the Inbox tab and drop in a contractor PDF invoice. FernLedger reads the vendor name, the amount, and the project code, displaying each detail on screen. |
| **0:32–0:56**<br>*(24s)* | Zoom subtly if needed so line-item text is crisp. Move the cursor to the **one-click match** control and click it once. Pause **2 seconds** to show the line item assigned to its project phase. Then bring a phase with a sample budget overrun above 10% into clear view and hold **3–4 seconds**. Confirm the flag displays visible **text and/or an icon**, not color alone. | Next, use one-click match. FernLedger assigns the line item to the right project phase. If that phase has a budget overrun above ten percent, FernLedger flags the overrun on screen so you see the exact phase that needs attention. |
| **0:56–1:14**<br>*(18s)* | Navigate smoothly to the export control. Show both available options clearly on screen: **CSV** and **QuickBooks-ready journal batch**. Pause **3–4 seconds** so both labels stay readable without rushing. Trigger one sample export only if the UI confirmation is clean and free of private file paths. | When matching is done, choose your export format. FernLedger exports a clean CSV or a QuickBooks-ready journal batch. Both come directly from the invoices you just matched. |
| **1:14–1:30**<br>*(16s)* | Transition calmly to a clean end screen with the FernLedger wordmark and a neutral prompt (e.g., `Explore FernLedger below` — swap in your verified CTA only). Hold quietly for the final **~1.5 seconds**. | Drop a PDF on the Inbox tab, use one-click match with budget overrun flags above ten percent, and export a clean CSV or QuickBooks-ready journal batch. Learn more below. |

---

### Draft Closed Captions (WebVTT)

*(Formatted at ≤ 38 characters per line, ≤ 2 lines per cue, and ≤ 16 characters per second. Uses `10%` for fast visual scanning while matching spoken narration verbatim. Re-sync timestamps to the final recorded audio track.)*

```vtt
WEBVTT

00:00:00.500 --> 00:00:04.800
In small architecture studios,
partners often spend Friday afternoons

00:00:04.800 --> 00:00:09.000
matching contractor PDF invoices
to project phases in spreadsheets.

00:00:09.500 --> 00:00:12.800
Here is how FernLedger
handles that workflow.

00:00:14.200 --> 00:00:18.000
Open the Inbox tab and drop in
a contractor PDF invoice.

00:00:20.500 --> 00:00:25.000
FernLedger reads the vendor name,
the amount, and the project code,

00:00:25.000 --> 00:00:28.000
displaying each detail on screen.

00:00:32.200 --> 00:00:35.000
Next, use one-click match.

00:00:35.200 --> 00:00:39.200
FernLedger assigns the line item
to the right project phase.

00:00:41.500 --> 00:00:45.800
If that phase has a budget
overrun above 10%,

00:00:45.800 --> 00:00:49.000
FernLedger flags the overrun on screen

00:00:49.000 --> 00:00:52.800
so you see the exact phase
that needs attention.

00:00:56.200 --> 00:00:59.500
When matching is done,
choose your export format.

00:00:59.800 --> 00:01:04.200
FernLedger exports a clean CSV
or a QuickBooks-ready journal batch.

00:01:04.600 --> 00:01:08.500
Both come directly from
the invoices you just matched.

00:01:14.200 --> 00:01:17.000
Drop a PDF on the Inbox tab,

00:01:17.000 --> 00:01:21.500
use one-click match
with budget overrun flags above 10%,

00:01:21.500 --> 00:01:25.800
and export a clean CSV
or QuickBooks-ready journal batch.

00:01:26.200 --> 00:01:28.500
Learn more below.
```

---

### Accessibility & Pre-Publish Checklist

- **Self-contained narration:** Every action and UI element is named in speech (`Inbox tab`, `vendor name`, `amount`, `project code`, `one-click match`, `budget overrun above ten percent`, `clean CSV`, `QuickBooks-ready journal batch`). No "click here," "this number," or color-only cues.
- **Caption safe zone:** Keep active UI controls, extracted fields, and the overrun flag above the bottom 15–20% of the recording frame so captions never obscure them.
- **Visual readability:** Record at a high zoom scale with clear contrast and a steady cursor. Verify that the budget overrun flag above 10% shows a text label or icon alongside color so it remains clear for color-blind and low-vision viewers.
- **Homepage player setup:** Disable autoplay with sound, provide keyboard-accessible controls (play/pause, volume, captions toggle), serve the `.vtt` file as selectable closed captions, and include the verbatim narration text as a collapsible or visible transcript below the video.
- **Sample data & copy check:** Seed the demo account with fictional invoice data (no real client PII). Before publishing, verify that exact on-screen UI labels match the script, and confirm any replacement for the closing `Learn more below` prompt does not assume an unverified pricing tier, free trial, or booking flow.
- **Facts guardrail check:** Zero customer counts, time-saved claims (no "seconds," "minutes," or "hours saved"), pricing tiers, trial offers, testimonials, or unverified integrations (e.g., direct QuickBooks API sync) appear anywhere in the script or captions.
