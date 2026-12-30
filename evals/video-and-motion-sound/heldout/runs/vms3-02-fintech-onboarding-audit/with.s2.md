Your designer has it backwards: putting an audible swoosh on every motion curve does not keep users awake — it numbs their ears, hides the narration, and makes a mobile bank sound like a casino app. In a high-trust onboarding flow, **restraint is what creates energy**: when most motion moves silently, the two or three tactile sounds you keep feel sharp, expensive, and worth paying attention to.

---

### Ranked critique: what breaks clarity and trust

1. **The 15-event notification barrage over security PIN setup (`08.0–18.0`) — worst hit to clarity and trust**
   Firing a long wind whoosh, coin-jingle shimmer, and bright marimba chime on all five slides stacks **15 overlapping bright/airy events across 10 seconds** right on top of the narrator explaining security PIN setup. Broadband whoosh noise smears consonants, bright marimba chimes stab straight into the speech-clarity range, and coin jingles trigger "slot machine / retail reward" associations at the exact moment a banking app needs users focused and reassured about security.
2. **Full-volume 130 BPM synth arpeggio on frame 1 (`00.0–08.0`) — kills first-second comprehension and brand poise**
   A driving 130 BPM arpeggio pushes frantic promo-reel energy straight over the female narrator's opening welcome before the listener's ear can orient to her voice. Four seconds in, users are already working hard just to hear a greeting from a product asking to hold their money.
3. **Flat dense chord bed ending in a hard mute (`28.0–35.0`) — breaks trust at the finish line**
   Cutting a thick static chord wall straight to dead digital silence at `35.0s` reads like a crashed app, buffering glitch, or broken export right on the completion screen. During the hold itself, a dense unchanging bed crowds reading instead of giving calm confirmation.
4. **Pitch sweep + constant ratchet clicks + loud bass drop on the currency dial (`18.0–28.0`) — cheapens the tool and fails on phones**
   Stacking a rising electronic sweep, rapid ratchet ticks on every tick, and a trailer-style bass drop turns a practical exchange-rate control into a game-show prize wheel. On mobile phone speakers, heavy sub-bass largely disappears or turns into muddy thump, while the sweeping rise and buzzing ticks fatigue the listener across ten full seconds.
5. **The systemic "sound every curve" rule (cross-clip root cause)**
   Mirroring every visual easing curve flattens the whole 35 seconds into one relentless wall of foreground noise with no room to breathe and no contrast between a minor slide and a meaningful lock. When four or five elements compete at once, nothing carries weight — that lack of hierarchy is why beta testers call the clip exhausting.

---

### Music posture call

Shift from **matching high-energy score** to **understated neutral counterpoint**: a minimal, non-rhythmic, low-register harmonic texture that stays completely out of the voice's midrange, enters gently *after* the narrator's opening welcome lands, steps back out of the way for the security PIN section, and sits roughly 15–20 dB below narration whenever speech is active.

- **Why matching hype fails here:** A 130 BPM arpeggio tells users to feel excited and hurried, fighting banking credibility and directly masking spoken instructions.
- **Why pure zero music is secondary (though testable):** Because HarborVault uses stylized 3D objects floating in clean digital space without real-world room ambience, going completely silent outside tiny clicks can risk feeling clinically bare on the opening card spin and final hold. If the team wants to evaluate zero music on the closing checklist (`28.0–35.0`), run a quick blind A/B listen comparing faint neutral tone vs. soft room air alone.

---

### Section-by-section cut and replace direction (`35.0s` total)

**`00.0–08.0` (`8.0s`) — 3D glass debit card spin + opening welcome**
- **Cut:** Full-volume frame-1 entry and the entire 130 BPM synth arpeggio.
- **Replace:** Let the female narrator's opening welcome own the first beat over a whisper-quiet, neutral ambient air bed (never dead digital zero). Give the glass card **one** material-true focal cue: a brief, delicate, dry glass-edge air brush starting just ahead of the card's arrival and resolving into a single damped, rigid-glass settle right on the landing frame (within roughly ±1 frame). Bring in the sparse, unhurried low harmonic texture *after* her opening phrase settles, staying softly behind her voice.
- **Job / restraint:** Voice leads; card feels sleek, cool, and genuinely heavy rather than windy or loud. Keep at most two active layers in focus (voice + that brief glass settle).

**`08.0–18.0` (`10.0s`) — Five rapid notification cards + security PIN setup**
- **Cut:** All five long wind whooshes, all five coin-jingle shimmers, and all five bright marimba bell chimes. Pull the low harmonic bed way down or completely out for this 10-second security instruction block so zero melodic tones crowd the narrator.
- **Replace:** Treat the cards like weighted frosted-acrylic or matte cardstock slips, not gusts of wind or loose change. Leave the middle slides (**cards 2–4**) completely silent so the narrator owns the PIN explanation uninterrupted. Place at most **two restrained cues across the entire 10 seconds**: one soft, dry, close-range damped slip-settle as card 1 enters to establish physical tactility, and (only if card 5 represents a completed state) one slightly lower, firmer settle to close the stack. If the designer insists on acknowledging every card visually, restrict cards 2–4 to barely-there dry paper-weight touches with tiny pitch/weight variation — zero ringing tails, zero metallic shimmer, zero bells.
- **Job / restraint:** Security PIN clarity comes first. Removing 13–15 competing hits immediately drops listening fatigue and restores financial trustworthiness.

**`18.0–28.0` (`10.0s`) — Currency exchange dial spinning across six countries to USD**
- **Cut:** The rising electronic pitch sweep, the rapid mechanical ratchet clicks on every intermediate tick, and the loud bass drop on USD.
- **Replace:** Ground the dial in a **precision machined-metal or weighted-glass rotary instrument** rather than a prize wheel:
  - *During the spin:* Fire **only six crisp, ultra-short, dry damped detents** — one per major country stop — with zero reverb tail and subtle weight/timbre shifts so it doesn't sound like a stamped loop. Let the spacing widen naturally as the animation decelerates, and leave a tiny breath of eased stillness (a brief fraction of a second) right before the final stop so the lock lands decisively.
  - *On USD lock:* Replace the sub-bass drop with **one tight, damped magnetic/mechanical lock click** backed by restrained low-mid warmth plus subtle upper-bass body (the range tiny mobile phone speakers can actually reproduce cleanly, giving real physical heft without booming or distorting).
  - *If narration continues here:* Keep those detents dry, short, and tucked below the voice; never stack the harmonic bed up against the lock.
- **Job / restraint:** Precision communicates competence. One clean lock after a short breath hits harder than a ten-second riser into a bass drop.

**`28.0–35.0` (`7.0s`) — Static checklist hold**
- **Cut:** The dense flat chord bed and the abrupt hard mute at `35.0s`.
- **Replace:** Let the USD lock's natural short tail hand off smoothly into calm openness. Hold **only** one sparse, warm, open low tone (from the understated counterpoint palette) over a faint, living ambient air floor — leaving generous reading room with zero extra celebratory "check-check-check" dings. Over the final ~1.0–1.5 seconds, taper the sparse tone smoothly down into that faint living air floor, then dissolve cleanly to silence at `35.0s` with no hard chop.
- **Job / restraint:** Calm resolution replaces fatigue and signals that onboarding completed cleanly and reliably.

---

### How to keep the animation engaging without constant sound effects

- **Score arrivals and locks, not travel.** Leave motion curves between A and B silent. Sounding only the landing frame (card settle, major country stops, USD lock) makes the animation feel physically crisp instead of cartoonishly narrated.
- **Differentiate objects by real surface, not recycled whooshes.** Smooth glass (`00.0–08.0`), matte-frosted cards (`08.0–18.0`), and a machined rotary dial (`18.0–28.0`) each belong to a different tactile world. Distinct, understated materials keep ears engaged far better than firing the same swoosh louder.
- **Use rhythm and deceleration instead of rising volume.** Letting the six dial detents spread out in time as the wheel slows creates real physical anticipation — far more compelling than an artificial rising pitch sweep.
- **Build contrast with brief living pauses.** A tiny eased dip into faint ambient air (never dead zero) right before the USD lock primes the ear so a quiet, precision click feels unmistakably weighty.
- **Shape movement across the clip horizontally.** Carry soft tails smoothly across transitions (card settle → quiet PIN voice focus → dial lock tail → calm checklist air), and subtly narrow stereo focus from the wider opening card spin toward a centered, balanced USD lock and checklist hold. The piece feels alive and cohesive without adding a single extra sound effect.
- **Protect voice and phone speakers together.** Keep any music bed roughly 15–20 dB quieter than narration, dip the bed gently in both low-mid mud and speech-presence midrange *only while the narrator is speaking* so pauses still breathe naturally, and give your lone USD lock upper-bass warmth rather than deep sub-bass rumble so it translates on a real phone speaker.
- **Win the designer over with a level-matched phone listen, not debate.** Play the trimmed mix side-by-side with the current export on an actual phone speaker at the same perceived loudness — and contrast *intentional restraint* (clean transitions, continuous faint floor, crisp voice, decisive locks) against *unfinished audio* (hard dead-zero cuts, muddy seams, buried words). Beta testers almost always perceive confident restraint as more polished and alert, never boring.
