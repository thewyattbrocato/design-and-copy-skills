# Paddock Cycling — 28.0s Gravel Wheelset Reel: Sound Polish Brief

Your bounce failed outside the edit bay for one overarching reason: **the mix was built for wide, full-range studio monitors and pushed way too loud to survive mobile speakers, mono playback, or social platform processing.** On big speakers at high volume, louder and wider feels exciting; on a phone in a vertical feed, those exact choices bury the voice, erase the bed, fatigue the ear, and get punished by platform leveling and compression.

---

## What Went Wrong (Symptom → Root Cause)

| What you heard / measured | Root cause |
| --- | --- |
| **-8.6 LUFS integrated, +0.4 dBTP peak**; squashed, flatter, smaller on Reels & Shorts | YouTube Shorts turns loud uploads down toward roughly **-14 LUFS**, and Instagram Reels similarly applies loudness leveling and playback limiting that varies by feed/device (commonly pulling very hot files down into a comparable range). Because the mix was already slammed flat to hit -8.6 LUFS, turning it down leaves zero dynamic punch left—and peaking **above 0 dBTP** clips during streaming conversion (AAC/Opus), blurring transients and adding harsh grit. |
| **Wheel hits lose their snap against the bed** | Over-limiting closed the gap between the steady bed and the hits. A hit only feels explosive when there is open breathing room right before and above the bed; slammed into the ceiling, hits can't jump forward. |
| **VO vanishes under low-mid drone & wind rumble on iPhone** | Tiny phone speakers can't reproduce deep sub-bass—it drops away or turns into boxy upper-harmonic mud. Meanwhile, wind rumble, wide synth bass, and un-carved gravel pile up in the low-mids where phone speakers push hardest, masking the dry lavalier and tricking the loudness meter into counting rumble that mobile listeners can't even enjoy. |
| **Guitar pad & trail ambience nearly vanish and turn hollow in mono** | Left/right widening built on phase inversion, mismatched delays, or opposing mic polarities sounds huge across spaced studio monitors, then literally cancels itself out when summed to one speaker—or nearly summed on a phone held vertically at arm's length. Social streaming encoders also handle opposite-phase stereo information poorly, making the reel sound thinner and smaller after upload. |
| **Freehub buzz feels brittle and tiring on iPhone** | Phone speakers naturally accentuate the piercing upper-midrange zone where metallic mechanical clicks live. Pushed bright for studio "crispness," stacked against broadband gravel hiss, and fed into above-zero peak clipping, a sustained freehub turns harsh fast. |

---

## Prioritized Fix Plan (Work in This Order)

Fix the mix in this sequence—**foundation before loudness**—so you aren't trying to polish tone or hit a loudness target while invisible rumble and phase problems are fighting you.

### Priority 1 — Strip wind rumble, thin the low-mid drone, and center the bass *(Critical)*
This single move clears the voiceover, stops phone speakers from choking on mud, and frees up massive headroom so the wheel hits stop getting flattened.
- **Remove unusable deep rumble** from the voiceover, trail ambience, guitar pad, and gravel spray. Anything below the useful weight of those sounds (roughly the sub-bass and wind-buffeting zone below ~80–120 Hz, and slightly higher on airy gravel/ambience) adds zero value on a phone and steals loudness headroom.
- **Carve out the thick low-mid buildup** (roughly 180–350 Hz) in the synth bass, guitar pad, and wind/trail bed—especially underneath spoken lines—so that syrupy drone stops swallowing the rider.
- **Move the synth bass weight strictly to dead center.** Remove extreme stereo widening from the bass foundation; if you want a bit of width, keep it subtle and only on the upper edge of the tone. Give the bass a hint of upper-bass/low-mid definition so listeners on an iPhone can still *hear the note* cleanly without needing a booming drone.

### Priority 2 — Fix mono collapse and replace fake width with real separation *(Critical)*
Your mix has to stay complete when left and right combine, because most vertical viewers get near-mono playback on a phone speaker or single earbud.
- **Dial back or remove aggressive stereo wideners** on the guitar pad, trail ambience, and gravel spray. If wideness came from flipping polarity or offsetting one channel by a tiny delay, pull it off.
- **Check polarity on stereo field recordings** (trail ambience and gravel) so left and right reinforce each other instead of cancelling out. If a stereo recording still sounds hollow or watery in mono, use the cleaner single side instead and build width gently.
- **Create width naturally:** layer slightly different gravel textures on opposite sides, keep panning moderate instead of hard-extreme, and keep core elements anchored in the center. It's fine if the guitar pad and ambience narrow slightly in mono—they just need to keep their body, tone, and level.

### Priority 3 — Re-seat the rider's voiceover for arm's-length phone clarity *(High)*
On a quiet desk monitor, spatial separation lets a dry lavalier sit "on top." On a phone speaker at arm's length—often scrolled past in a noisy room—the voice has to win on pure clarity and contrast.
- **Clear the bed around speech before pushing the voice higher.** When the rider speaks, gently pull the music bed, gravel, and ambience down by a couple to a few dB—smoothly, not pumping—and dip the specific midrange band where spoken clarity lives (roughly 1–4 kHz) out of competing guitar and synth textures. Let the bed breathe back up naturally in pauses between lines.
- **Tighten the lavalier's natural balance for small speakers:** trim boxy chest resonance, bring gentle forward presence to consonants so words cut through without turning sharp or lispy, and even out quiet word endings against loud words so nothing drops below the bike sounds. Keep it intimate and dry-feeling—no roomy wash that pushes the rider back into the trail.

### Priority 4 — Tame the brittle freehub buzz and soften gravel hiss *(High)*
The freehub should sound precision-engineered and exciting, not sharp enough to make viewers swipe away or turn their phone down.
- **Smooth the piercing metallic zone** (roughly 2.5–6 kHz) on the freehub buzz—soften the sharpest ringing/scratchy peaks gently without dulling the wheel's crisp mechanical rhythm.
- **Treat the freehub as a featured accent, not a constant layer.** Let it step forward cleanly in open hero moments (like a coasting close-up), then tuck it down a couple dB whenever the rider is speaking or the gravel gets busy.
- **Round off harsh upper-mid hiss on the gravel spray** in that same scratchy zone so gravel carries texture and motion without fighting the freehub or the voiceover's consonants.

### Priority 5 — Reset export loudness, protect peak headroom, and rebuild wheel-hit snap *(Critical — Export Stage)*
Do **not** chase -8.6 LUFS to make a reel feel big. On normalized social feeds, less crushing literally sounds larger and punchier.
- **Target roughly -14 LUFS integrated** (a clean window around **-14 to -13 LUFS**, leaning toward **-14 LUFS** for safe translation across both YouTube Shorts and Instagram Reels).
- **Keep true peaks at or below -1.0 dBTP—aim for -1.5 dBTP** as your export ceiling. That extra cushion stops lossy AAC/Opus encoding from creating inter-sample clipping and rough, brittle transients.
- **Restore contrast around the wheel hits.** Over a 28.0-second arc, allow deliberate micro-dips or quick breaths in the bed right before key wheel hits and transitions, then let the centered hit transients poke cleanly above the bed without getting shaved flat. Those quiet-to-impact swings are what make the reel feel *huge* after YouTube and Instagram level it.

---

## Clear Role Map for the 28-Second Mix

Keep each layer in its own lane so nothing fights for the same space or speaker energy:

- **Dead center (mono-solid):** Rider's voiceover, wheel-hit punch, synth bass foundation.
- **Center / narrow featured accent:** Freehub buzz (rises in hero beats, tucks under voice).
- **Moderate, mono-safe width:** Gravel spray (low rumble cut, hiss softened, texture kept natural).
- **Supportive, mono-safe width behind the center:** Guitar pad and trail ambience (carved around voice and wheel hits, intact on one speaker).

---

## Re-Export Checklist (Run in Order)

1. **Mono check first:** Fold playback to a single speaker at moderate volume. Confirm the guitar pad, trail ambience, and synth bass keep their weight and don't turn hollow or drop out.
2. **Low-volume / "quiet room" check:** Turn your monitors down low enough to feel understated. Every spoken word and every wheel hit should still read cleanly on the first pass.
3. **Real iPhone check before locking loudness:** Send a draft bounce to an iPhone and listen at arm's length at medium and louder playback (both vertically on the speaker and once on everyday earbuds). Confirm zero wind drone, no missing syllables, and no tiring buzz from the freehub.
4. **Verify final export numbers:** Integrated loudness near **-14 LUFS** (no hotter than ~-13 LUFS) and true peak at **-1.5 dBTP** (hard limit **-1.0 dBTP**).
5. **Loudness-matched sanity check & private upload test:** If you compare the new bounce against the old -8.6 LUFS file, turn the old one down to match perceived volume first—otherwise louder will trick your ears. Finally, post an unlisted/draft test on both YouTube Shorts and Instagram Reels and listen on your phone to confirm the transcoded version kept its punch and clarity.
