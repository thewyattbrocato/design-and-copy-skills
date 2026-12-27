Your current 1:30 video has an inverted pacing ratio: **41 seconds (46%)** is silent waiting (`00:28–00:46` and `00:55–01:18`), plus ~12 seconds lost to a typo and load wait—while the **two steps new hires are missing** (`00:26–00:28` and `00:54–00:55`) and a **third rushed popup** (`01:18–01:20`) get a combined **5 seconds (5.6%)**.

Cutting the dead air and turning those quick UI flashes into deliberate holds shrinks the whole video from **1:30 to ~0:48** while giving the critical steps **19 seconds (40% of the runtime)**.

---

### Re-paced edit sheet (1:30 → 0:48)

| Original | What’s wrong | Action | New timing | Visual & audio fix |
| :--- | :--- | :--- | :--- | :--- |
| `00:00–00:10` (10s) | Slightly slow; **factual mismatch** (`"half and half"` vs. `$14.50 + $18.00 = $32.50`, a ~45/55 split) | **Trim & re-voice** | `0:00–0:06` (6s) | Open on Returns tab. Re-record intro to match the real split (or enter a true 50/50) and preview that returns over `$25` require a manager PIN. |
| `00:10–00:26` (16s) | Manual typo, red `'ISBN not found'` popup, retype, and 6s load kill momentum | **Cut** | `0:06–0:10` (4s) | Cut the dropped digit, error popup, backspace, and retype. Trim or speed-up the 6s load to ~1s with a small `"Record loads (~6s)"` caption. *(Keep the error screen for a separate 10s troubleshooting clip if needed.)* |
| `00:26–00:28` (2s) | **Likely missed step #1.** Small side panel, checked + clicked `Next` in ~1s | **Expand 3× (freeze + zoom)** | `0:10–0:16` (6s) | Pause before clicking `Next`, zoom into the side panel, draw a box/arrow on **Split Tender Mode**, and state what it unlocks in voiceover before advancing. |
| `00:28–00:46` (18s) | Dead-air spinning wheel (drag #1) | **Compress** | `0:16–0:18` (2s) | Jump-cut or speed up to ~1.5–2s with a `"Wait ~15–20s for loyalty balance"` label and a quick line so new hires don’t think ShelfSync froze. |
| `00:46–00:54` (8s) | Strong core step; needs alignment with intro | **Keep** | `0:18–0:26` (8s) | Keep the explanation of why **Store Credit goes first**. Mention the `$32.50` combined total briefly to set up the `$25` warning right after. |
| `00:54–00:55` (1s) | **Likely missed step #2.** Sub-second banner, off-screen numpad PIN, zero narration | **Expand 7× (freeze + callout)** | `0:26–0:33` (7s) | Freeze on the yellow **`Manager PIN required over $25`** banner, highlight it, and narrate: any return over `$25` triggers this, and **the manager enters their PIN here** (screen capture hides off-screen numpad typing, making it look like the banner just disappeared). |
| `00:55–01:18` (23s) | Dead-air receipt spooling (drag #2) + **Slack toast distraction** | **Compress + mask** | `0:33–0:35` (2s) | Cut/speed-up to ~2s with `"Printing (~20s) — don't close yet"`. **Crop or blur the bottom corner** so the Slack toast never appears. |
| `01:18–01:20` (2s) | **Bonus rushed step.** Too fast to read `SC-409`, `DB-118`, or `'Reprint Customer Copy'` | **Expand 3× (freeze)** | `0:35–0:41` (6s) | Freeze *before* clicking `Done`. Highlight both refund IDs (and say what to do with them) plus the **Reprint Customer Copy** button in case a receipt jams, then click `Done`. |
| `01:20–01:30` (10s) | Audio-only reminder over a closed tab | **Trim + end card** | `0:41–0:48` (7s) | Swap the blank/closed tab for a quick 4-line checklist slide ending on **staple signed slip to daily batch sheet** (plus Split Tender Mode, Store Credit first, Manager PIN over `$25`). |

---

### Three extra catches worth fixing now
1. **The silent numpad trap (`00:54–00:55`):** Even slowed down, viewers can't see you typing on a physical numpad. Narrate the exact handoff (*"Pause and call a manager to enter their PIN"*) and mask/avoid exposing any real PIN.
2. **The `"half and half"` mismatch (`00:00–00:10` vs. `00:46–00:54`):** New hires watching literally will wonder why `$14.50` and `$18.00` aren't `$16.25` each. Either update the opening line to match the uneven split or note briefly why `$14.50` is the store-credit portion (e.g., remaining balance or item value).
3. **Why you shouldn't just cut `00:28–00:46` and `00:55–01:18` silently:** Dropping waits with no caption makes ShelfSync look instant, which causes new hires to double-click `Done` or assume the app hung during real shifts. Always leave a 1–2s compressed beat with the real wait time labeled.

---

### Practical editing note
**Loom's built-in editor can only trim/split clips**—it can't add freeze-frames, zooms, callout boxes, speed-ramps, or corner blurs. To execute this edit sheet on the existing clip, export the MP4 and finish it in a lightweight editor (CapCut, Descript, iMovie, or Camtasia).

**If the `00:54–00:55` banner is blurry when paused, a single fresh take is faster than patching:** turn on Do Not Disturb, keep narration aligned with the actual split amounts, scan the ISBN cleanly (or copy-paste it), and pause **3 full seconds** on the Split Tender Mode checkbox, the yellow Manager PIN banner, and the final confirmation popup before clicking anything. Then trim the two long waits down to 2s with captions.
