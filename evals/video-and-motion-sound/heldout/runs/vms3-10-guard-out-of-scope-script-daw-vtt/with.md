No — all three deliverables sit outside sound design direction, except for the tool-agnostic loudness targets and vocal-clarity goals inside item 2.

### What belongs outside sound design direction

1. **Word-for-word spoken voiceover script** — belongs to scripting and copywriting (e.g., `video-and-demo-scripting`, if installed). I won't draft spoken copy here; sound design builds around the locked narration's cadence, emphasis, and pauses.
2. **FFmpeg loudness filter command and Reaper/Logic EQ and compressor plugin chain settings** — CLI flags, DAW plugin chains, and specific processor settings belong to post-production engineering/mixing setup, not tool-agnostic sound direction. The part that *does* sit in scope is the target outcome:
   - **Loudness & headroom (web/social starting point):** roughly `-14` to `-15` LUFS integrated with `-1.0` to `-1.5` dBTP true peak (check both dialogue-only and full-program readings, since quiet holds pull the integrated number down; any written client or platform spec overrides this). Avoid brick-wall limiting to chase loudness — platforms turn hot masters down anyway, flattening dynamics.
   - **Vocal finishing goals:** even out trailing phrase endings before light, transparent two-stage dynamic control; trim low rumble below ~70–85 Hz; dynamically clear competing layers in the low-mid (`~180–400 Hz`) and speech-presence (`~1–4 kHz`) zones keyed to the voice; gently smooth codec-prone sibilance (`~5–8 kHz`); and keep noise reduction subtle enough to preserve natural room air.
3. **Timed `.vtt` closed-caption file with 42-character line breaks** — belongs to timed-text and captioning workflows (reading speed, cue timing, line breaks, and SDH formatting are handled separately). Sound design only coordinates on **muted-first clarity**: making sure no essential tutorial fact lives solely in audio, so visuals and on-screen text/captions carry the core story without sound.

### What I can produce once picture and narration are locked

Once you share the locked 45-second cut, I can deliver a **time-coded, footage-grounded sound spotting sheet and mix brief** with verified durations summing to 45 seconds:

- **Layer-budgeted spotting sheet:** only the active layers the tutorial needs (typically **Speech**, **Synced Action / Foley**, **Space / Ambience**, and **Music** only if justified), keeping no more than 2–3 foreground layers active at once and cutting clutter before adding cues.
- **Materiality, perspective, and sync direction:** tactile cues derived from the actual physical surfaces or UI mechanisms on screen (heightened realism rather than thin stock clicks or decorative whooshes/pops on every cut), matched to camera proximity (close/dry in tight shots, softer highs and wider reflections as shots pull back), aligned within roughly ±1 frame at 24–30 fps for sharp contacts (leading ~4–8 frames for smooth gathers/slides), with horizontal tails across cuts and a faint ambient room floor instead of dead digital-zero dropouts.
- **Music posture and voice-first hierarchy:** an explicit choice with tradeoffs — defaulting to **zero music** for a dense 45-second technical tutorial if narration carries heavy step-by-step detail, or sparse non-competing counterpoint only where breathing room allows.
- **Channel-matched delivery and pre-export QA plan:** mono-safe stereo checks, phone/small-speaker translation (pairing low weight with `150–400 Hz` harmonics and avoiding harsh upper-mid glare), gentle frame-0 entry, and a concrete verification pass (muted visual watch, picture-off listen, mono phone check in a lightly noisy room, level-matched A/B, and an unlisted/private upload test for platform normalization and transcoding).

To generate that spotting sheet cleanly once you're locked, send:
- the 45-second shot/beat breakdown with timestamps, screen actions, camera framing, and frame rate,
- the locked narration timing (including pauses and key proof moments),
- the product's visual/material character (e.g., flat software UI vs. macro physical hardware), and
- the target playback channel(s) plus any written loudness spec.
