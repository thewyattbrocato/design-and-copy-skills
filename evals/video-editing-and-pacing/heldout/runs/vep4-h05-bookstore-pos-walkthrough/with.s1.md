Your recording has the classic screen-tutorial bottleneck: **unfiltered dead waits paired with flashed proof**. About **53 seconds** (~59% of the 01:30 runtime) goes to a typo/load wait, a silent spinner, and receipt printing, while three moments staff actually need flash past in **5 seconds combined**—most likely why the two rushed steps (**Split Tender Mode** and the **Manager PIN banner**) slipped by completely, with the **confirmation popup** also too brief to read.

Trimming the dead waits and extending those three holds cuts the video to **~0:48** (plus ~0.5–1 s for clean head/tail breath), keeping holds varied between **4 and 10 seconds** to match how much reading each screen requires.

### Re-paced cut plan (Target: ~0:48)

| Source IN–OUT | Dur | Output Timeline | Block / action | Audio & visual note |
| :--- | ---: | :--- | :--- | :--- |
| `00:00–00:10` | 10 s | `00:00–00:10` | Opens Returns tab; explains split between store credit and debit card. | Keep as recorded. Optional **L-cut** (outgoing audio carries ~1 s past the picture cut) into the ISBN field only if the final words finish cleanly without clipping. |
| `00:10–00:26` *(clean moment only)* | ~4 s | `00:10–00:14` | Completed 13-digit ISBN entered and book record loaded. | Cut the dropped-digit typo, red `'ISBN not found'` popup, backspace, and 6 s load wait. Hold long enough to show the full ISBN format and loaded record. |
| `00:26–00:28` *(+3 s freeze)* | 5 s | `00:14–00:19` | Checks `'Split Tender Mode'` in the small side panel, then clicks Next. | Freeze the checked state ~3 s before clicking Next. Add a static highlight/box on the side panel; `[record fresh pickup line: point out the Split Tender Mode checkbox and why to check it before clicking Next]` or keep room tone + an on-screen label. |
| `00:46–00:54` | 8 s | `00:19–00:27` | Enters `$14.50` Store Credit and `$18.00` Card Refund; explains why Store Credit goes first. | Straight cut in from the loaded state (no audio overlap—`00:28–00:46` is silent, so no spoken lead handle exists). Leave ~0.3–0.6 s of breathing space after the rule lands before the banner flashes. |
| `00:54–00:55` *(+5 s freeze)* | 6 s | `00:27–00:33` | Yellow `'Manager PIN required over $25'` banner flashes at top of screen before numpad PIN clears it. | Freeze the banner ~5 s before clearing so the rule is readable. Highlight the top banner to guide the eye up from the refund fields; `[record fresh pickup line: note when the >$25 Manager PIN prompt triggers and to call a manager over]`. Confirm no PIN digits are visible or audible. |
| `01:18–01:20` *(+5 s freeze)* | 7 s | `00:33–00:40` | Confirmation popup showing `SC-409`, `DB-118`, and `'Reprint Customer Copy'`. | Freeze ~5 s before clicking Done so staff can scan all three items. Hold room tone for the first ~5 s, then start the `01:20–01:30` voiceover **2 s early at `00:38`** (**J-cut**: incoming audio enters before the picture cuts). |
| `01:20–01:30` *(tail 8 s after J-cut)* | 8 s | `00:40–00:48` | Remainder of the voiceover reminder to staple the signed slip to the daily batch sheet. | Show clicking Done / closing the tab, then hold `[needs end card: "Staple signed slip to daily batch sheet"]` so staff aren't staring at an empty tab while the last 8 s play. |

**Runtime check:** `10 + 4 + 5 + 8 + 6 + 7 + 8 = 48 s` (down from **90 s**: −55 s cut/overlapped, +13 s of added freeze-frames; leave ~0.5–1 s for a clean closing tail → **~48–49 s**). All 10 s of the `01:20–01:30` voiceover still play in full (2 s over the held popup + 8 s over the closing frame).

### Cut / dropped

| Source IN–OUT | Dur | Why it leaves |
| :--- | ---: | :--- |
| Within `00:10–00:26` | ~12 s | Accidental typo, red `'ISBN not found'` error detour, backspace, and 6 s load wait slow down the happy path. (Keep error-handling notes in a separate tip if needed.) |
| `00:28–00:46` | 18 s | Silent spinning wheel while loyalty balance loads; pure dead mechanical time. |
| `00:55–01:18` | 23 s | Dead air while the receipt printer spools, plus a distracting Slack toast in the bottom corner. Double-check boundary frames and blur/crop the corner if any trace of the toast remains. |
| `01:20–01:22` *(picture only)* | 2 s | Audio is kept and shifted earlier over the held confirmation popup (J-cut above), tightening the exit without losing a word. |

### Pacing, framing, and audio notes

- **Guide the eye without flashy motion.** Two moments force the viewer to hunt across the screen: moving from the main pane into the small side panel (`'Split Tender Mode'`), and jumping from the mid-screen dollar fields up to the top-edge `'Manager PIN'` banner. Use a plain static highlight box and freeze-frame—skip bounce-zooms, whip-pans, and whoosh effects. Only punch in if your shift is deliberate (**~20–30% or more**) *and* the source recording has resolution headroom (for example, 4K/1440p exported at 1080p); a tiny 5–15% bump looks accidental, and zooming a 1080p recording softens the UI text.
- **Avoid 0 ms auto-silence deletion.** Keep natural spacing (~0.15–0.25 s between clauses, ~0.3–0.6 s after key rules like Store Credit order, ~0.6–1.0 s at major turns) instead of letting a silence-cutter clip word tails and breaths.
- **Smooth the audio seams.** Where you cut dead waits or hold silent freeze-frames, lay matching quiet room tone underneath so the background doesn't drop to dead silence, and put short constant-power micro-crossfades (~20–100 ms) at splice edges to prevent clicks without carrying printer noise across the cut.

- *Assumptions / source detail:* Exact trim marks inside `00:10–00:26` depend on inspecting the clip, and no strict runtime cap was stated, so the cut optimizes for unhurried UI readability (~48–49 s).
- *Quick fact check before recording pickups:* `00:00–00:10` describes the split as "half" and "half," while `00:46–00:54` enters `$14.50` and `$18.00` (**$32.50** total, which is why the `>$25` Manager PIN banner triggers)—worth aligning if you re-record the opening line.
