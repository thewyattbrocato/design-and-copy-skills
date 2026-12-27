Right now, the pacing is inverted: **47 seconds** are lost to dead air and an accidental typo (`00:10–00:26`, `00:28–00:46`, `00:55–01:18`), while the two steps most likely missed—**Split Tender Mode** (`00:26–00:28`) and the **Manager PIN banner** (`00:54–00:55`)—plus a third at-risk confirmation screen (`01:18–01:20`) flash by in **5 seconds total**.

Cutting/compressing the waits and pausing on those three UI states brings the video from **01:30 down to ~00:55** while giving the critical steps **21 seconds** (over 4× longer).

### Re-paced Timeline (01:30 → ~00:55)

| Original | Dur | New Range | Dur | Edit Action | What to Show / Say |
|---|---:|---|---:|---|---|
| `00:00–00:10` Open Returns tab | 10s | `00:00–00:08` | 8s | **Tighten & fix wording** | Open Returns tab and state the actual split (**$14.50** store credit / **$18.00** debit = **$32.50** total), not “half and half.” Preview that a split return over $25 needs a Manager PIN. |
| `00:10–00:26` Manual ISBN, error, 6s load | 16s | `00:08–00:14` | 6s | **Cut typo + compress load** | Remove the dropped digit, red `ISBN not found` popup, and retype. Keep clean ISBN entry (or mention barcode scanning if available) and trim/speed up the 6s load to ~1.5s with a `Loading… (~6s real time)` caption. |
| `00:26–00:28` `Split Tender Mode` + Next | 2s | `00:14–00:21` | 7s | **Hold, zoom & narrate** *(missed step #1)* | Freeze/zoom on the small side panel with a callout box around **`Split Tender Mode`**. Explain what it enables, check it, pause ~1s so the checked state registers, then click Next. |
| `00:28–00:46` Silent loyalty spinner | 18s | `00:21–00:23` | 2s | **Compress with cue** | Jump cut / speed up with an on-screen label (`Loyalty balance loading — ~18s real time`) and a quick line telling staff to wait it out rather than refreshing. |
| `00:46–00:54` Amounts + credit-first rule | 8s | `00:23–00:32` | 9s | **Keep & clarify** | Enter **$14.50** Store Credit and **$18.00** Card Refund. Keep your explanation of why Store Credit goes first, and briefly pause so the **$32.50** total is readable. |
| `00:54–00:55` Yellow Manager PIN banner | 1s | `00:32–00:40` | 8s | **Hold, highlight & narrate** *(missed step #2)* | Freeze/highlight the top banner (`Manager PIN required over $25`). Point out the eyes need to look up, clarify the rule (total return is $32.50, so it triggers even though the card portion is $18.00), and tell seasonal staff what to do (e.g., pause and call a manager/lead). Don’t expose the actual PIN. |
| `00:55–01:18` Printer dead air + Slack toast | 23s | `00:40–00:42` | 2s | **Compress + crop/blur Slack** | Cut the dead air down to a brief `Receipt printing (~20s)` transition with one line telling staff to wait for the printer. Blur or crop out the Slack toast. |
| `01:18–01:20` Confirmation popup + Done | 2s | `00:42–00:48` | 6s | **Hold & call out** *(at-risk step #3)* | Hold before clicking **Done**. Highlight both refund IDs (**`SC-409`** and **`DB-118`**) and **`Reprint Customer Copy`**. Clarify whether staff should record the IDs before closing and warn not to hit **Done** until the customer has their copy. |
| `01:20–01:30` Staple slip voiceover | 10s | `00:48–00:55` | 7s | **Tighten + end card** | Replace bare voiceover with a crisp closing text card (or quick photo overlay) summarizing: *Signed slip (+ refund IDs if needed) → stapled to daily batch sheet.* |

### Four Extra Fixes to Make While Re-pacing
1. **Fix the intro math mismatch (`00:00–00:10` vs. `00:46–00:54`):** Saying “half store credit, half debit” contradicts **$14.50 / $18.00**. Detail-oriented new hires may assume ShelfSync auto-splits 50/50—say what actually determines each amount.
2. **Don’t erase real-world wait times entirely:** Keep **1.5–2 seconds** with a timestamp label (`~18s real time`, `~20s printing`) for the loyalty spinner and printer spool. Completely hiding waits causes new staff to think ShelfSync froze on their first live customer return.
3. **Keep the happy path clean:** Unless mistyping 13-digit ISBNs is a frequent issue for seasonal hires, keep the `ISBN not found` error out of the main flow and drop a one-line troubleshooting note below the Loom instead.
4. **Remove the Slack toast & protect the PIN:** Turn on Do Not Disturb (or crop/blur the bottom corner) so internal notifications don’t distract hires or expose messages, and verify no PIN digits are visible or audible.

### Re-record vs. Edit
- **Fastest, cleanest option — re-record one take:** The finished walkthrough is under a minute. Quit Slack/turn on Do Not Disturb, deliberately pause 3–5 seconds on the side panel checkbox, top Manager PIN banner, and confirmation popup while narrating, and trim only the two real-time waits in Loom afterward.
- **If you salvage the existing recording:** Loom’s built-in trim tool can cut the typo and dead air, **but** adding freeze-frames, zooms/callout boxes, wait-time labels, and a blur over the Slack toast requires exporting the MP4 into an editor (e.g., Screen Studio, Descript, CapCut, or iMovie/Camtasia).

Putting a 4-bullet checklist in the Loom description (`Split Tender Mode` → `Store Credit first` → `Manager PIN if total > $25` → `Note SC/DB IDs + staple signed slip to batch sheet`) gives seasonal staff something to glance at right at the register too.
