### Why the uniform 3.0-second rule fails

There are two separate problems—one mathematical, one editorial:

1. **It physically breaks your edit rules (4.0s short).**  
   Four clips don't have 3.0 seconds of usable footage:
   - **C03** (max 2.0s) — short by 1.0s
   - **C04** (max 1.5s) — short by 1.5s
   - **C06** (max 2.5s) — short by 0.5s
   - **C08** (max 2.0s) — short by 1.0s  

   Capping every clip at 3.0s without extra footage, slow motion, or freeze frames only yields **26.0s**—leaving a **4.0-second gap**. You have **36.0s** total in the bin, so the real editing problem is trimming **6.0s** strategically from the clips that actually have slack.

2. **It cuts against what each shot needs to say.**
   - **Flat rhythm feels mechanical.** Identical 3.0s holds create a slideshow metronome instead of a story with momentum, breath, and payoff.
   - **Micro-actions drag or vanish in the wrong places.** Single-beat sensory moments (pruner snip, dewdrops, twine tie) land best as quick tactile cuts (1.0–2.0s). Multi-beat moments get starved at 3.0s—especially **C07** (spiral-arranging three botanicals) and **C10** (smile → pick up bouquet → drop cash in the honor box, which is only 1.0s per beat if capped at 3.0s).
   - **Weak opening pace.** A full 3.0s wide landscape before any human or action enters risks early drop-off on Reels. Trimming **C01** to 2.5s keeps the morning mood inside the scroll-decision window while freeing up time for the middle craft and ending payoff.

---

### Recommended 30.0-second pacing map (chronological C01–C10)

All 10 clips are used once in story order, strictly within each clip's usable length, with no slow motion, freeze frames, or added footage. Total raw bin: **36.0s** → total trimmed: **6.0s** → final runtime: **30.0s exact**.

| Shot | Timecode | Duration | Max | Trim | Beat & edit rationale |
|---|---|---:|---:|---:|---|
| **C01** | `00:00.0–00:02.5` | **2.5s** | 5.0s | −2.5s | **Hook / atmosphere:** Establishes sunrise mist, rows, and gate inside the first 3 seconds without stalling before movement begins. |
| **C02** | `00:02.5–00:05.5` | **3.0s** | 4.5s | −1.5s | **Human entry:** Introduces Lena and forward motion into the field; trims extra walking steps to keep momentum building. |
| **C03** | `00:05.5–00:07.0` | **1.5s** | 2.0s | −0.5s | **Harvest punch 1:** Cut right before the pruners close and out on the clean snip of the coral dahlia. |
| **C04** | `00:07.0–00:08.0` | **1.0s** | 1.5s | −0.5s | **Harvest punch 2 (fastest cut):** Bright sensory accent on peak petal shake and falling dewdrops into the bucket. |
| **C05** | `00:08.0–00:11.5` | **3.5s** | 4.0s | −0.5s | **Transition breath:** Pulls back after the quick harvest burst to show two full buckets heading to the packing shed. |
| **C06** | `00:11.5–00:13.5` | **2.0s** | 2.5s | −0.5s | **Prep snap:** Crisp bench work—leaf strip and stem trim—tightens the pace right before the centerpiece. |
| **C07** | `00:13.5–00:18.5` | **5.0s** | 5.0s | 0.0s | **Craft centerpiece:** Unhurried hold so viewers can enjoy the eucalyptus, cosmos, and dahlias spiraling together. |
| **C08** | `00:18.5–00:20.5` | **2.0s** | 2.0s | 0.0s | **Finishing button:** Tactile twine knot closes the workshop chapter cleanly. |
| **C09** | `00:20.5–00:24.5` | **4.0s** | 4.0s | 0.0s | **Stand reveal:** Full beat to show finished bouquets landing in the roadside stand crates. |
| **C10** | `00:24.5–00:30.0` | **5.5s** | 5.5s | 0.0s | **Emotional payoff (longest hold):** Gives all three beats—smile, bouquet pickup, and cash into the honor box—room to breathe (~1.8s each). |
| **Total** | **`00:00.0–00:30.0`** | **30.0s** | **36.0s** | **−6.0s** | **Exact match, zero violations.** |

---

### Rhythm at a glance (each `█` = 0.5s)

```text
Setup (5.5s)        C01 █████   (2.5s)
                    C02 ██████  (3.0s)
Harvest burst (2.5s)C03 ███     (1.5s)
                    C04 ██      (1.0s)  <- fastest sensory beat
Carry & prep (5.5s) C05 ███████ (3.5s)  <- exhale / transition
                    C06 ████    (2.0s)
Craft hero (7.0s)   C07 ██████████ (5.0s) <- mid-Reel hold
                    C08 ████    (2.0s)
Stand & payoff (9.5s)C09 ████████   (4.0s)
                    C10 ███████████ (5.5s) <- warm close / loop point
```

**Three quick notes for your timeline:**
- **Use hard cuts only.** C07–C10 use 100% of their usable length (`0.0s` of handle spare), so cross-dissolves would either pull unusable frames or shorten the Reel below 30.0s.
- **No frame rounding drift.** Every duration lands on a `0.5s` increment, which equals exact whole frames at both 24 fps (12f steps) and 30 fps (15f steps).
- **Audio & looping tip:** Let natural diegetic sounds carry the fast cuts (snip on C03, water/petal shake on C04, twine pull on C08, cash drop/lid clink on C10). Ending straight on the honor box makes a clean visual loop back to the misty sunrise gate on C01.
