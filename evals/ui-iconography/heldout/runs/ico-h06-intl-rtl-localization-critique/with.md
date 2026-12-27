Here is a breakdown of what will break or confuse Arabic (RTL) and Japanese users in your current plan, along with concrete rules and replacements.

---

### 1. Blanket `transform: scaleX(-1)` in RTL

**What breaks:** Flipping every SVG under `dir="rtl"` corrupts universal asymmetric conventions, clockwise time, and media transport controls.

**Concrete rule:** Remove the global rule and make RTL mirroring **explicitly opt-in** using a class or data attribute applied only to directional icons:

```css
/* Only flip icons that encode reading order, navigation flow, or text alignment */
[dir="rtl"] .icon-mirror-rtl,
[dir="rtl"] svg[data-dir-mirror="true"] {
  transform: scaleX(-1);
}
```

#### Icon-by-icon classification

| Icon | Action in Arabic RTL | Why |
| :--- | :--- | :--- |
| **Back arrow** | **Mirror** | Encodes navigation/reading direction (`→` means back in RTL). |
| **Forward arrow** | **Mirror** | Encodes navigation/reading direction (`←` means forward in RTL). |
| **Reply** | **Mirror** | Encodes directional return flow along the reading axis. |
| **Indent / Outdent** | **Mirror** | Encodes text start-edge alignment (right side in RTL). |
| **Bulleted list** | **Mirror** | Bullets sit on the right (start edge) with lines extending left. |
| **Help (`?`)** | **Arabic-only flip or replace** | Arabic uses a mirrored question mark (`؟`), so `?` flips in Arabic (`:lang(ar)`), **not** in all RTL scripts (Hebrew does not flip `?`). Best fix: replace `?` with a script-neutral symbol (lifebuoy or help-book icon) so you never need script-specific forks. |
| **Checkmark (`✓`)** | **Do NOT mirror** | Universal asymmetric convention; flipping it looks broken. |
| **Clock / Schedule** | **Do NOT mirror** | Analog clocks run clockwise worldwide; never reverse clock hands or clockwise dials. |
| **Media Play (`▶`)** | **Do NOT mirror** | Media transport controls follow physical left-to-right playback convention globally. |
| **Search magnifier** | **Do NOT mirror** | Asymmetric physical object held neutrally, not a directional flow indicator. |

---

### 2. Culturally Bound Metaphors

All four metaphors rely on US/Western cultural idioms that misread or offend in Arabic-speaking and Japanese markets:

| Current Icon & Label | Why It Fails | Concrete Replacement |
| :--- | :--- | :--- |
| **US rural mailbox with raised red flag** ("Inbox") | Region-specific American roadside infrastructure; unfamiliar in Japan and Arabic-speaking regions. | **Open inbox tray** (with an optional downward arrow into the tray) or a **plain envelope**. |
| **"OK" thumb-and-index hand gesture** ("Approved") | Hand gestures do not travel across cultures: in **Japan**, this gesture specifically means **money/coins** (which collides with billing/cost in a logistics app); in several **Arabic-speaking and Middle Eastern regions**, it is **offensive/rude**. | **Plain checkmark (`✓`)** or a **checkmark inside a circular badge/seal** (never mirrored in RTL). |
| **Owl** ("Smart Route") | Animal idioms are culture-bound: in many **Arabic-speaking/Middle Eastern cultures**, owls signify **bad luck or bad omens**—poor optics for dispatch routing. In **Japan**, owls evoke folk good luck rather than route optimization, failing first-time decoding. | A functional **route/path symbol** (two waypoints connected by a clean path) paired with a **visible localized text label** ("Smart Route" is domain-specific and should not be bare-icon only). |
| **US dollar bill (`$`)** ("Cost") | Hardcodes USD in markets using JPY (`¥`), SAR, AED, etc.; embedded currency characters also break if mirrored. | **Currency-neutral receipt/invoice**, **price tag**, or **plain stacked coins without a letter** (or swap the currency symbol dynamically per active billing currency, unmirrored). |

---

### 3. Rich-Text Editor Icons (`B`, `I`, `U`)

**What breaks:**
1. **Mirrored letters in RTL:** Under your blanket `scaleX(-1)` rule, `B`, `I`, and `U` would render backwards in Arabic. Embedded letters and digits must **never** be mirrored.
2. **English-letter mnemonics:** `B`, `I`, and `U` are English abbreviations (*Bold*, *Italic*, *Underline*) that do not map to Arabic or Japanese vocabulary.
3. **Script mismatch on Italic:** Traditional Arabic and Japanese typography rarely uses Latin-style italics, making a bare `I` especially unclear.

**Concrete replacements (pick one consistent approach):**
- **Option A — Script-neutral visual cues (recommended):** Replace Latin letters with abstract typographic strokes—e.g., a **heavy/thick bar** for Bold, a **slanted bar** for Italic, and a **bar with an underline** for Underline—paired with localized tooltips and `aria-label`s. Keep `data-dir-mirror="false"`.
- **Option B — Locale-swapped glyphs:** Serve locale-appropriate formatting glyphs per language (never mirrored) following regional editor conventions (for example, localized Arabic glyphs or Japanese tooltips `太字` / `斜体` / `下線` with `太`/`斜`/`下` or standard localized toolbar conventions).

---

### Implementation Checklist

- **Enforce opt-in RTL mirroring** (`data-dir-mirror="true"` only on directional/reading-order icons; never on checkmarks, clocks, media controls, objects, or characters).
- **Keep domain-specific actions labeled:** Pair custom dispatch features like "Smart Route" with a visible localized text label (and set `aria-hidden="true"` on the accompanying SVG); reserve bare icons for near-universal controls (Back, Forward, Search, Play) with localized `aria-label` and tooltips.
- **Avoid script-specific forks where possible:** Swap `?` for a neutral help symbol and `$` for a receipt/tag/coin symbol so one SVG asset works cleanly across English, Arabic, and Japanese.
