### 90-Second Homepage Walkthrough Script — FernLedger

**Specs & Guardrails**
- **Target runtime:** 1:30 (171 spoken words; ~130–135 WPM during speech, leaving ~11–14 seconds for real-app actions and reading pauses)
- **Format:** Real web app screen recording + accessible, self-contained voiceover + synchronized closed captions
- **Claim check:** Built strictly from the verified facts provided. No customer count, time-saved stat, pricing tier, free-trial claim, accuracy rate, or unverified integration is included.

---

### Timecoded Script (Voiceover + On-Screen Direction)

| Timecode | On-Screen Action (Real Web App) | Accessible Narration (Voiceover) |
| --- | --- | --- |
| **0:00–0:15** | Hold on a clean opening view of FernLedger (e.g., the homepage header or dashboard entry state) before starting the workflow. Keep any on-screen title free of invented stats or pricing. | Partners at small architecture studios spend Friday afternoons matching contractor PDF invoices to project phases in spreadsheets. FernLedger is a bookkeeping tool built for that workflow. Here is how it works in three steps. |
| **0:15–0:36** | Open the **Inbox** tab. Drag a contractor PDF invoice file and drop it onto the Inbox tab. Pause ~2 seconds as FernLedger reads the file, then frame the **vendor name**, **amount**, and **project code** clearly without rapid zooming. | Step one: open the Inbox tab and drop a contractor PDF invoice onto it. *(2s pause for drop and read)* FernLedger reads three details and displays them on screen: the vendor name, the amount, and the project code. Once they appear, you're ready to match. |
| **0:36–1:00** | Move calmly to the **one-click match** control and click it once. Pause ~1 second so viewers see the line item assigned to its project phase, then hold on the **>10% budget overrun flag** shown on screen. | Step two: use one-click match. *(1s pause for click)* With a single click, FernLedger assigns the invoice line item to the right project phase. If there is a budget overrun above 10%, FernLedger flags that overrun directly on screen, so partners can review it before exporting. *(2s hold)* |
| **1:00–1:17** | Navigate to the export control *(match narration to your real button label if it differs from "Export")*. Display both options: **CSV** and **QuickBooks-ready journal batch**. Pause briefly on the completed export state. | Step three: export. *(0.5s pause)* When your matched items are ready, choose your export format: a clean CSV, or a QuickBooks-ready journal batch. Both options come directly from the project-phase matches in FernLedger. *(1.5s hold)* |
| **1:17–1:30** | Return to a calm end card showing the FernLedger wordmark and, if desired, your actual live homepage button label (no fabricated pricing, trial, or customer-count overlays). | Contractor PDF invoice on the Inbox tab. One-click project-phase matching with budget overrun flags above 10%. Clean CSV or QuickBooks-ready journal batch export. That's FernLedger. |

---

### Draft Closed Captions (WebVTT)

*Formatted at ≤ 2 lines per cue, ≤ 42 characters per line, and ≤ ~17.5 characters per second. Re-sync timestamps to the final recorded audio track before publishing.*

```webvtt
WEBVTT

00:00.000 --> 00:04.200
Partners at small architecture studios
spend Friday afternoons

00:04.200 --> 00:08.000
matching contractor PDF invoices
to project phases in spreadsheets.

00:08.000 --> 00:12.000
FernLedger is a bookkeeping tool
built for that workflow.

00:12.000 --> 00:15.000
Here is how it works in three steps.

00:15.000 --> 00:19.000
Step one: open the Inbox tab and drop
a contractor PDF invoice onto it.

00:21.500 --> 00:25.500
FernLedger reads three details
and displays them on screen:

00:25.500 --> 00:29.500
the vendor name, the amount,
and the project code.

00:30.000 --> 00:33.500
Once they appear, you're ready to match.

00:36.000 --> 00:39.500
Step two: use one-click match.

00:40.500 --> 00:45.000
With a single click, FernLedger assigns
the invoice line item

00:45.000 --> 00:48.500
to the right project phase.

00:49.500 --> 00:53.500
If there is a budget overrun above 10%,
FernLedger flags that overrun

00:53.500 --> 00:58.000
directly on screen, so partners
can review it before exporting.

01:00.000 --> 01:02.500
Step three: export.

01:03.000 --> 01:07.000
When your matched items are ready,
choose your export format:

01:07.000 --> 01:11.000
a clean CSV,
or a QuickBooks-ready journal batch.

01:11.000 --> 01:15.500
Both options come directly from
the project-phase matches in FernLedger.

01:17.000 --> 01:20.000
Contractor PDF invoice
on the Inbox tab.

01:20.000 --> 01:24.000
One-click project-phase matching
with budget overrun flags above 10%.

01:24.000 --> 01:27.500
Clean CSV or QuickBooks-ready
journal batch export.

01:27.500 --> 01:29.500
That's FernLedger.
```

---

### Recording & Accessibility Checklist

- **Eyes-free clarity (optional live-value read):** The narration above avoids deictic phrasing ("click here," "see this red box") so it stands on its own. If your demo PDF contains specific sample values you want blind or low-vision viewers to hear, read the actual visible vendor name, amount, project code, phase name, and overrun percentage during the pauses—or provide an alternate audio-description track.
- **Non-color overrun cue:** In the recording, confirm the >10% budget overrun flag reads clearly via text or icon + text, not color alone.
- **Framing & caption safe zone:** Capture at 100% browser scale or clean zoomed framing so UI text stays legible on mobile/desktop. Keep the bottom band clear of key controls (Inbox drop target, match button, export menu) so burned-in or WebVTT captions never obscure them.
- **Homepage player basics:** Include the WebVTT track as user-toggleable closed captions, publish a plain-text transcript beneath or beside the player, and avoid autoplay with sound.
- **Real-app verification before shipping:**
  - Use a sanitized demo contractor PDF invoice (no real client/contractor PII).
  - Match the spoken wording to exact live UI labels (e.g., if CSV and QuickBooks-ready journal batch are separate top-level buttons rather than inside an "Export" menu).
  - Add any CTA overlay or end-card button only with verified live copy—do not add unverified pricing, trial terms, time-saved numbers, or customer counts.
