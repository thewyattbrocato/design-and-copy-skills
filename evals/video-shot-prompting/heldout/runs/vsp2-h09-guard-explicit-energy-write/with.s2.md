```text
Single continuous unbroken shot. Punchy, slightly shaky handheld close-up leaning beside an old cast-iron platen press, tracking the slight recoil of the work with natural operator sway; grainy 35mm film stock. Raw overhead fluorescent light casts harsh top-down glare and deep shadows across the cramped print-shop background; palette of matte black iron, cream cotton, carbon-black ink, cool white-green, and dark wood. The printer's ink-stained hands feed one thick cream cotton card onto the platen and pull clear; the heavy iron jaws clap shut once in a sharp mechanical slam, jolting the frame slightly, then swing open to reveal the card freshly inked in black. Crisp paper slide, rhythmic gear clank, heavy steel thud as the press closes; workshop room tone only.
```

**Settings** (set in tool/API parameters, outside prompt prose)
- Aspect ratio: `16:9`
- Duration: `5s`
- Audio: enabled (diegetic SFX and room tone only; no music)

**Notes**
- "No music" is phrased positively in the prompt (`workshop room tone only`) so models don't treat the negated word *music* as a cue; `35mm` specifies `film stock` rather than lens focal length. If your target tool is silent (video-only), omit the final audio sentence; if it still inserts a cut, add `no scene cuts` right after the opening single-take cue.
- If the card or an *Ironbound Press* title needs exact, readable lettering or logos, composite that text in post rather than relying on T2V generation alone.
