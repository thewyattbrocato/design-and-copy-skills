Both new hires are pointing to the same pacing problem: **54 seconds of your 01:30 recording is dead mechanical time** (a mistyped ISBN retry plus two long silent waits), while **your three highest-stakes UI moments pass in 1 to 2 seconds each**. The two steps the second hire missed are almost certainly the **`'Split Tender Mode'` checkbox** (`00:26–00:28`, tucked in a small side panel and clicked in ~1 s) and the **`'Manager PIN required over $25'` warning banner** (`00:54–00:55`, top-edge flash cleared silently in <1 s)—and the **confirmation popup** (`01:18–01:20`) is nearly as rushed at 2 s.

Cut the dead waits, freeze-frame those three UI beats with varied holds matched to what staff need to read, and **leave the working spoken sections alone**. That brings the video from **01:30 down to 00:49**—cutting nearly half the runtime while giving every critical step breathing room.

### Kept & adjusted timeline (in assembly order)

| Source IN–OUT | Dur | Output Timeline | Block / action | Audio & visual note |
| --- | ---: | --- | --- | --- |
| `00:00–00:10` | 10 s | `00:00–00:10` | Returns tab opens; overview of split-tender refund | Keep as-is. Trim only any idle lead-in before you start speaking. |
| `00:10–00:26` *(final ~3 s only)* | 3 s | `00:10–00:13` | Completed 13-digit ISBN submitting → loaded book record | Keep ~1.5 s of the valid ISBN landing and cut straight to ~1.5 s of the loaded record (if you explained anything essential over the retry, pull that audio over the clean shot). |
| `00:26–00:28` *(extended)* | 5 s | `00:13–00:18` | **Missed step #1:** `'Split Tender Mode'` checkbox in side panel, then Next | Freeze-frame ~3 s on the unchecked box inside the side panel before letting the check + click play (~2 s). Use a simple static highlight box—or a deliberate 20–30%+ zoom *only* if your raw capture has higher resolution than your export (skip tiny 5–15% zooms, and avoid upscaling same-res footage or bounce-zooms). `[record fresh pickup line: name where the Split Tender Mode checkbox sits before clicking Next]` |
| `00:46–00:54` | 8 s | `00:18–00:26` | Enter `$14.50` Store Credit and `$18.00` Card Refund; explain why Store Credit goes first | Keep intact—8 s fits a UI explanation comfortably. Preserve natural breaths (don't slice to 0 ms) and leave ~0.4 s after the sentence settles before shifting to the banner. |
| `00:54–00:55` *(extended)* | 6 s | `00:26–00:32` | **Missed step #2:** Yellow `'Manager PIN required over $25'` banner, then PIN clear | Freeze-frame ~5 s on the banner before letting the clear play (~1 s). The viewer's eyes just sat on the amount fields, so this extra hold covers the jump up to the top edge. Add a static highlight box (same resolution rule as above). `[record fresh pickup line: explain the $25 Manager PIN rule]` |
| `01:18–01:20` *(extended)* | 7 s | `00:32–00:39` | Confirmation popup (`SC-409`, `DB-118`, `'Reprint Customer Copy'`), then Done and close | Freeze-frame ~6 s so staff can read both refund IDs and spot the reprint button, then let Done + tab close play (~1 s). |
| `01:20–01:30` | 10 s | `00:39–00:49` | Closing voiceover: staple the signed slip to the daily batch sheet | Keep all 10 s intact. Hold the frozen confirmation popup underneath (or use a clean static end frame) instead of cutting to whatever sits behind the closed tab. |

**Kept total: 00:49 (49 s)** — down from **01:30 (90 s)** (`-54 s` cut, `+13 s` added in freeze-frames).
- **Pacing & breath margin:** Plan ~`0.5–1.0 s` of soft trailing settle after the final word (landing at **~00:50**) instead of chopping at 0 ms. If you want an even tighter close, you can pull the `01:20–01:30` voiceover ~1 s early over the Done/tab-close beat (**J-cut**, starting at `00:38` for **~00:48** total)—just give staff at least ~5 s to read the refund IDs and button before that line begins so audio and reading don't compete.
- **Clean audio seams:** Use straight cuts rather than whooshes or flashy dissolves. If the room background drops out where you cut dead air, lay matching continuous room tone underneath with short ~20–100 ms constant-power micro-crossfades at the splice edges so there are no abrupt silent holes or clicks, and avoid running a 0 ms auto-silence tool that clips trailing consonants.

### Cut / dropped

- **`00:10–00:26` (first ~13 s)** — Dropped digit, red `'ISBN not found'` popup, backspace, and 6-second load wait. Dead mechanical error detour (keep it only if you explicitly want to teach error recovery).
- **`00:28–00:46` (18 s)** — Silent spinning wheel while the loyalty balance loads. *(Optional judgment call: keep ~1 s of the wheel if you want new hires to expect a brief real-world pause in ShelfSync, putting total runtime at `00:50` before the closing settle.)*
- **`00:55–01:18` (23 s)** — Dead air while the receipt printer spools plus a **Slack notification toast** in the bottom corner (privacy/clutter distraction).

- **Content mismatch & PIN check:** Your intro (`00:00–00:10`) says *"half"* goes to store credit and *"half"* to debit card, whereas `$14.50` / `$18.00` is a `$32.50` uneven split—worth correcting if you record fresh pickup lines (and double-check that no unmasked PIN digits flash during `00:54–00:55`).
- **Corner clutter check:** Confirm the Slack toast from `00:55–01:18` has fully disappeared by `01:18` (crop or blur the bottom corner if it lingers), and check what appears behind the browser tab once you close it at `01:20`.
