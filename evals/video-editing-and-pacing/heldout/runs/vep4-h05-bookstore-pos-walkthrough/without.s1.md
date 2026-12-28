Right now, **57 of your 90 seconds (63%)** are spent on a typo, silent loading wheels, and printer dead air, while the **three easiest-to-miss screens get only 5 seconds combined (6%)**. That explains both hires' feedback directly: the recording drags through waits and races right past the actions that actually matter.

Aim to cut it to **~0:53** (37 seconds shorter, ~41% tighter) by aggressively trimming the waits, holding/annotating the rushed moments, and fixing a few small contradictions and distractions.

### Re-Pacing Plan (01:30 → 0:53)

| Original | What Happens | Edit Action | New Time | Change |
| :--- | :--- | :--- | :--- | :--- |
| `00:00–00:10` (10s) | Open Returns tab + "half" intro | Tighten slightly; **fix the "half" wording** (details below) | `00:00–00:08` (8s) | −2s |
| `00:10–00:26` (16s) | Manual ISBN typo, error popup, retype, 6s load | **Cut** the typo, red error popup, and backspace/retype; speed-ramp the 6s load to ~1–2s with a `"6s load wait trimmed"` badge | `00:08–0:13` (5s) | −11s |
| `00:26–00:28` (2s) | `'Split Tender Mode'` checkbox in small side panel | **Slow/freeze + zoom/callout** on the side panel; hold ~2s before checking and pause briefly before clicking Next, with VO naming it | `00:13–00:19` (6s) | +4s |
| `00:28–00:46` (18s) | Silent spinning wheel (loyalty balance) | **Trim / speed-ramp** to 3s with `"~18s load wait trimmed"` caption and brief VO telling staff to wait | `00:19–00:22` (3s) | −15s |
| `00:46–00:54` (8s) | Enter `$14.50` credit / `$18.00` card + explain order | **Keep at full speed**; add a light zoom/highlight on both fields so eyes keep up with the Store Credit explanation | `00:22–00:30` (8s) | 0s |
| `00:54–00:55` (1s) | Yellow `'Manager PIN required over $25'` banner, cleared silently via numpad | **Freeze-frame + zoom/callout** on the top banner; add explicit VO explaining why it popped up and what staff do | `00:30–00:37` (7s) | +6s |
| `00:55–01:18` (23s) | Dead air while printer spools + Slack toast | **Trim / speed-ramp** to 3s with `"~20s print wait trimmed"` + quick VO; **crop/blur the Slack toast** | `00:37–00:40` (3s) | −20s |
| `01:18–01:20` (2s) | Confirmation popup (`SC-409`, `DB-118`, `'Reprint Customer Copy'`) then close | **Freeze-frame + callout** before clicking Done; highlight both refund IDs and the reprint button, then show clicking Done | `00:40–00:46` (6s) | +4s |
| `01:20–01:30` (10s) | VO reminder: staple signed slip to daily batch sheet | Tighten VO over a **simple end-card checklist** instead of a closed tab | `00:46–00:53` (7s) | −3s |

---

### Fixes for What Slipped By (and Small Traps)

1. **The two almost-certain missed steps**
   - **`Split Tender Mode` (`00:26–00:28`):** Small side-panel UI clicked in ~1 second gives a first-time viewer zero chance to spot where it lives. Call out the exact panel location, highlight the box, and wait a beat before hitting Next.
   - **Manager PIN banner (`00:54–00:55`):** This fails on four counts at once: `<1s` flash, top of screen while eyes are on the amount fields, zero narration, and invisible off-screen numpad input. Explain explicitly that a **manager needs to enter their PIN** (and state the rule clearly—since neither `$14.50` nor `$18.00` is over `$25`, the banner appears triggered by the **`$32.50` combined total**; confirm that in ShelfSync before saying so).

2. **The bonus third rushed beat (`01:18–01:20`)**
   - Don't close the tab right after the confirmation popup flashes. Holding it for ~6 seconds lets staff see there are **two separate refund IDs** (`SC-409` and `DB-118`) and know where `'Reprint Customer Copy'` lives when a printer jams or a customer asks for a second slip.

3. **Keep shortened waits visible—don't make them vanish**
   - Invisible jump cuts on the 18s loyalty wheel and ~20s printer spool can cause new hires to think ShelfSync froze at the register and start clicking again or refreshing. A 2–3s sped-up clip with a `"~18s load wait trimmed"` / `"~20s print wait trimmed"` label keeps the pace snappy *and* sets the right real-world expectation.

4. **Fix the intro math mismatch (`00:00–00:10` vs. `00:46–00:54`)**
   - You say **"half"** goes to store credit and **"half"** to the debit card, then enter **`$14.50` and `$18.00`** (`$32.50` total; half would be `$16.25` each). Either re-word the intro to *"part to store credit and the rest to the debit card"* or record with an actual 50/50 split so seasonal staff don't pause wondering if they missed a rule.

5. **Decide what to do with the `'ISBN not found'` error (`00:10–00:26`)**
   - Cut the accidental typo out of the main walkthrough so the happy path stays clean. If bad/manual ISBN entry is a common snag, mention in a 1-line note or a separate 15-second clip what to do when that popup appears.

6. **Clean up notifications and input hygiene**
   - Remove the Slack toast (`00:55–01:18`)—it pulls attention at the bottom corner and risks exposing internal messages.
   - Make sure no key-entry sound or masked/unmasked feedback reveals anything about the manager PIN.

---

### Fastest Way to Execute This

- **Re-record once (usually faster than heavy editing):** Turn on Do Not Disturb / quit Slack, script those 3 explicit callouts (`Split Tender Mode`, Manager PIN, refund IDs + `Reprint Customer Copy`), pause intentionally for 2–3 seconds on each of those screens as you narrate them, and then use Loom's built-in trim tool just to shorten the loading wheel, printer spool, and any slips.
- **Edit this capture instead:** If you'd rather keep this take, export it into an editor that supports freeze-frames, zoom/callouts, and blurring (since basic in-browser trimming usually isn't enough for the Slack toast, rushed banner, and missing PIN narration) and layer a fresh voiceover track on top.

**Optional paste-in Loom description / chapters (gives staff a scannable reference at the counter):**
- `00:00` – Open Returns tab & split-refund overview
- `00:08` – Enter 13-digit ISBN (load wait trimmed)
- `00:13` – **Check `Split Tender Mode`** in the side panel, then click Next
- `00:19` – Wait for loyalty balance (~18s in real time)
- `00:22` – Enter Store Credit first, then Card Refund
- `00:30` – **Manager PIN required** over `$25` (call a manager to enter PIN)
- `00:37` – Wait for thermal receipt printer (~20s in real time)
- `00:40` – **Verify both refund IDs** (`SC-###` / `DB-###`) & `Reprint Customer Copy` before clicking Done
- `00:46` – Staple signed slip to the daily batch sheet

Before rolling it out to the whole seasonal crew, have one new hire who hasn't seen v1 watch the new cut and read the steps back to you—if they catch `Split Tender Mode`, the Manager PIN pause, and `Reprint Customer Copy` on the first pass, you're set.
