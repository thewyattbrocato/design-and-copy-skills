# Color scripts, gamut discipline and tonal control

Use this reference when building beat-by-beat color scripts, constraining act palettes with gamut masks, anchoring subjective neutrals, withholding a turning-point hue, controlling tonal reveal, or laying out self-contained HTML/SVG visual boards.

## 1. Color scripting: relative change carries emotion

In any multi-scene work, no beat's palette is judged in isolation—viewers read every beat against the beat immediately preceding it and the beat following it. A moderately warm amber reads electric after three minutes of slate-blue desaturation, whereas full-saturation orange reads dull if the previous scene was already screaming neon.

### Minimum concrete spec per beat
Never stop at mood words ("cool opening, dramatic climax"). Every beat in a color script should specify:
1. **Dominant ground (~60–70% area):** Hue family, value band (dark/mid/light), low-to-moderate chroma cap, and representative hex swatch when building concrete specs.
2. **Supporting range (~20–30% area):** Secondary hues inside the same gamut mask that vary temperature or lightness without fighting the dominant ground.
3. **Subjective neutral:** The muted midpoint color that reads as "gray" inside this beat's lighting and gamut.
4. **Controlled accent (~5–10% area, or 0% when withheld):** Either absent during setup or reserved strictly for the focal cue / climactic turning point.
5. **Transition delta:** One short phrase naming *what changes* from the prior beat (e.g., "value ceiling drops 20%, neutral shifts warmer, chroma stays capped").

## 2. Gamut masking across acts

Instead of picking arbitrary hex codes per scene, constrain every act inside a deliberate polygon ("gamut mask") on the color wheel. Any hue outside the active mask is off-limits for that act, guaranteeing visual unity automatically:

| Gamut shape | Structure | Narrative feel | Best act placement |
| --- | --- | --- | --- |
| **Narrow analogous wedge** | Adjacent hues spanning roughly 30–60 degrees on the wheel, mostly low-to-mid chroma. | Unified, quiet, immersive, focused, controlled. | Setup / exposition, reflective resolution, restrained documentary beats. |
| **Muted atmospheric triad** | One dominant hue at moderate-to-strong chroma balanced by two lower-chroma subordinate corners. | Rich, believable, lived-in world with subtle temperature play and zero garishness. | World-building, rising escalation, multi-location continuity. |
| **Mood & accent** | Tight low-chroma dominant mood cluster on one side of the wheel plus one small opposite-side accent pocket. | Disciplined tension with an unmistakable focal punch. | Turning points and climaxes where a single withheld hue enters a muted world. |
| **Complementary split** | Two opposing hue poles (e.g., cool blue-slate vs. warm amber-rust) held at clear value separation. | Direct conflict, duality, emotional confrontation. | Climax confrontations or two-character ideological clashes—keep area unequal (never 50/50 split at equal chroma). |

**Saturation cost rule:** When mixing between two corners of a gamut mask, intermediate mixtures sit closer to the gray center and naturally lose chroma. Lean into that muted interior for backgrounds and large planes so only the focal edge reaches peak saturation.

## 3. Subjective neutrals

Inside a tinted visual world, the human eye adapts to the overall color cast:
- **Subjective neutral** = the desaturated midpoint of the act's active gamut mask (for instance, a warm parchment-gray `#7B756B` inside an ochre-brown act, or a cool slate-gray `#637078` inside a teal-blue act).
- **The neutral-gray trap:** Dropping an objectively zero-chroma neutral gray (`#808080`) into a strongly cool green-blue scene makes that gray appear subtly pinkish or reddish by simultaneous contrast; dropping `#808080` into a warm amber scene makes it look cold and lifeless.
- **Cross-act continuity:** Shift the subjective neutral gradually across acts (e.g., cool mineral gray -> dusty neutral -> warm ash gray) to move emotional temperature smoothly without jarring palette resets.

## 4. Withholding a turning-point hue

One of the highest-leverage tools in color scripting is **hue scarcity**:
1. Pick **one** turning-point hue (and its chroma threshold) tied to the climax, revelation, threat or emotional breakthrough.
2. **Ban that hue completely** from earlier acts—not in background signage, wardrobe trim, props, or UI graphics—and cap early-act saturation (starting point: keep large areas below ~35–45% saturation, minor details below ~55%).
3. Introduce the withheld hue exclusively at the turning point or climax. Because the viewer's eye has seen none of it for the entire setup, even 5–10% screen area at high chroma registers with immediate force.
4. In the resolution, either withdraw the hue cleanly or let a softened, lower-chroma echo integrate into the new baseline so the arc feels completed.

## 5. Tonal reveal and the three tonal control levers

Tone (brightness from black to white, independent of hue) governs immediate readability faster than color. Always check tonal structure in grayscale.

### Coincidence vs. non-coincidence of tone
- **Coincidence of tone (default for clarity):** The tonal structure of the frame separates the main subject clearly from its surroundings—light subject against dark ground or dark silhouette against bright ground—so the viewer reads the subject instantaneously.
- **Non-coincidence of tone (deliberate concealment):** The main subject merges into shadow or matches the brightness of its background so the eye cannot immediately isolate it. Note that physically blocking someone behind a wall is obstruction, not non-coincidence; true non-coincidence uses tone itself (darkness, glare, matched value) to hide the subject.
- **Audio shift:** When non-coincidence obscures the visual subject, audience attention automatically shifts to dialogue, footsteps and ambient sound. Use non-coincidence for suspense, mystery or delayed entry, then transition into coincidence (stepping into a light pool or clearing fog) to punctuate the reveal.

### Three levers that control tone (name which one owns each beat)
1. **Art direction (reflective control):** Tone is set by the inherent lightness of painted walls, props, wardrobe and environments under relatively even illumination. Best for flat space, bright daylight exteriors, graphic animation and deadpan clarity.
2. **Lighting (incident control):** Tone is sculpted by light pools, practical fixtures and cast shadows that override local object brightness (making a white wall fall black in shadow, or a dark coat catch a bright rim). Best for suspense, non-coincidence reveals and escalating dramatic contrast.
3. **Exposure (camera/lens control):** Global exposure shifts compress the whole scene—underexposing to push midtones into silhouette, or overexposing to wash out highlights into stark minimalism. Use intentionally for transitions, shock glare or memory/dream beats rather than accidental grading drift.

## 6. HTML/SVG visual-structure & color-script board craft

When building a self-contained HTML/SVG artifact (rendered at 1280×800 with inline CSS and system fonts):
- **Budget the 1280×800 viewport explicitly so nothing clips or truncates:** Set `box-sizing: border-box` globally and design for a fixed `1280×800` desktop frame (outer padding `24–32px`, header `<= 80px`, primary SVG/frames zone `~240–360px`, color-script/comparison rows `~240–320px`, footer/legend `<= 48px`, with comfortable `12–16px` gaps summing comfortably under `800px`—test mentally that content height never exceeds ~760px inside `body` so zero bottom rows or right-edge lines crop off). Keep headlines and subtitles short (one crisp line, never clipped mid-phrase) and give SVG `<text>` elements generous horizontal margins inside their `viewBox` (avoid squeezing long sentences into narrow `<svg>` columns; place multi-word notes in HTML grid cells where text wraps cleanly).
- **Choose a clean neutral ground:** Use a restrained dark-neutral studio ground (`#14161A` or `#181A1F`) when showcasing color swatches that need accurate relative judgment without white glare, or a crisp gallery light ground (`#F4F3EF`) when presenting side-by-side pitch comparisons and executive notes—never let UI borders, glow effects or decorative cards compete with the color script.
- **Align curve and comparison rows directly:** For timeline boards, place the SVG visual-intensity graph (0–100 Y-axis, labeled horizontal guide bands, distinct act brackets, beat nodes, peak callout on the climax) directly above a matching grid of beat columns using the **same horizontal column geometry** so Beat 1's node sits dead-center over Beat 1's swatch panel and metadata. For two-scene comparison boards, align each structural dimension (space, tone, line energy, palette restraint) on shared horizontal rows between left and right columns so reviewers compare like-for-like at a glance.
- **Show proportional color dominance, not equal squares:** Render each beat's color strip using proportional widths (e.g., 65% dominant ground, 25% support, 10% accent—or 0% accent with a subtle "held back" / "withheld" indicator in early beats) alongside legible hex labels and a subtle ambient-neutral swatch dot.
- **Draw unmistakable geometric depth and focal silhouettes in SVGs:** In spatial/tonal contrast diagrams (e.g., flat setup vs. deep climax), visually prove the shift:
  - *Quiet/flat side:* parallel frontal horizontal/vertical planes, equalized mid-range values, matched figure/object scale, rounded or calm silhouettes, zero converging lines, zero withheld hue.
  - *Peak/deep side:* crisp **one- or two-point perspective lines converging to a clear vanishing point**, strong foreground-to-background scale jump, dramatic light-vs-shadow value split framing a readable focal silhouette, steep diagonal energy, and the **single withheld saturated hue** concentrated cleanly on the focal beat.
- **Write plain-English, scannable labels:** Keep beat cards tight (beat name, time/act label if supplied, intensity number, spatial depth, lighting/tone lever, gamut label, one brief shift note). Pair or replace technical shorthand with plain visual descriptions so a non-specialist director, producer or executive reads the board immediately without a glossary. Never emit walls of tiny prose below `11px`.
