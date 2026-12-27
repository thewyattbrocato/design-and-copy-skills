Here is a review of Tidewater Logistics’ iconography localization plan, ordered by severity, with concrete rules and replacements for Arabic (RTL) and Japanese.

---

### 1. Blanket `transform: scaleX(-1)` in RTL (Critical)

**What breaks:** Flipping every SVG under `dir="rtl"` breaks universal conventions, clockwise time, media playback, physical objects, and any icon containing letters or currency symbols.

**Concrete rule:** Make RTL mirroring **strictly opt-in** using a dedicated class or attribute (e.g., `.icon-mirror-rtl` or `data-dir-mirror="true"`), applied **only** to icons that encode reading order, directional flow, or text alignment. Japanese (`ja`) uses LTR in standard web UIs, so none of these flip in Japanese.

```css
/* Opt-in directional mirroring only */
[dir="rtl"] .icon-mirror-rtl {
  transform: scaleX(-1);
}

/* Script-specific mirroring for Arabic question mark only (not Hebrew) */
:lang(ar) .icon-mirror-ar {
  transform: scaleX(-1);
}
```

#### Icon-by-icon split for your set

| Icon | Arabic RTL Rule | Why |
| :--- | :--- | :--- |
| **Back arrow** | **Mirror** | Encodes navigation/reading direction (points right in RTL). |
| **Forward arrow** | **Mirror** | Encodes navigation/reading direction (points left in RTL). |
| **Reply** | **Mirror** | Encodes directional message flow back to sender/thread. |
| **Indent / Outdent** | **Mirror** | Encodes paragraph alignment relative to the reading margin. |
| **Bulleted list** | **Mirror** | Bullets align to the right margin with text lines extending left. |
| **Help (`?`)** | **Mirror in Arabic only** *(or replace)* | Arabic uses a mirrored question mark (`؟`). If you ever add Hebrew (also RTL, where `?` does **not** flip), scope this to `:lang(ar)` or replace `?` with a neutral **lifebuoy**, **book**, or **info** icon. |
| **Checkmark (`✓`)** | **Do NOT mirror** | Asymmetric universal convention; flipping it looks broken or wrong. |
| **Clock / Schedule** | **Do NOT mirror** | Analog clocks run clockwise everywhere in the world. |
| **Media Play (`▶`)** | **Do NOT mirror** | Playback controls follow global left-to-right transport conventions; flipping Play makes it look like Rewind/Previous. |
| **Search magnifier** | **Do NOT mirror** | Asymmetric physical object with no reading-order semantics. |

---

### 2. Culturally Bound Metaphors (High Impact)

All four core metaphors create misunderstanding, semantic clashes, or negative associations in Arabic and Japanese:

| Current Metaphor | Concept | What Breaks | Concrete Replacement |
| :--- | :--- | :--- | :--- |
| **“OK” hand gesture** (thumb & index circle) | Approved | **Severe clash in both locales:** In Japan, this gesture means **money/coins** (*okane*)—confusing in a dispatch app that also tracks costs. In parts of the Arabic-speaking world, it can be interpreted as rude or associated with the evil eye. | Plain **checkmark** (`✓`, unflipped in RTL) or a **checkmark inside a circle/badge**, paired with localized status text. |
| **Owl** | Smart Route | **Negative cultural association + poor decoding:** “Wise owl” is a Western idiom. In Arabic-speaking cultures, owls are traditionally associated with **bad luck or bad omens**. In Japan, an owl does not communicate “route optimization” on first sight. | A functional routing symbol (e.g., **path connecting two pins with a sparkle/node** or **branching route arrows**) **paired with a visible localized text label**, since “Smart Route” is a domain-specific action. |
| **US rural mailbox with raised red flag** | Inbox | **Region-specific infrastructure:** Rural dome mailboxes and outgoing-mail flags are unfamiliar in Japan and Arabic-speaking regions, making the metaphor opaque. | A plain **open inbox tray** (with an optional downward arrow) or a simple **envelope**. |
| **US dollar bill (`$`)** | Cost | **Wrong currency + RTL bug:** Hardcoding `$` implies USD pricing in JPY (`¥`) and Arabic-region currencies (SAR, AED, EGP, etc.)—and your blanket RTL rule would mirror the `$` backwards. | A currency-neutral **price tag**, **receipt**, or **unmarked stacked coins** (no embedded letter/currency symbol). Only show a currency glyph if dynamically swapped per locale/account currency. |

---

### 3. English-Letter Editor Icons (`B`, `I`, `U`)

**What breaks:**
1. **RTL mirroring bug:** Under a global `scaleX(-1)`, `B`, `I`, and `U` render backwards in Arabic. Embedded letters and numbers must **never** be mirrored.
2. **Language mismatch:** `B`, `I`, and `U` are English initialisms (**B**old, **I**talic, **U**nderline) that do not map to Arabic or Japanese words.
3. **Script typography differences:** Neither Arabic (connected cursive script) nor Japanese uses slanted italics the way Latin scripts do, so an Italic control is less natural and easy to misinterpret without clear labeling.

**Concrete rules & replacements:**
- **Never mirror** formatting letter icons in RTL (exclude them from `.icon-mirror-rtl`).
- **Choose one localization strategy:**
  - **Abstract visual cues (most script-neutral):** Use non-letter typographic bars (a **thick bar** for Bold, a **slanted bar** for Italic, a **bar with an underline** for Underline).
  - **Localized glyphs (where users expect native editor conventions):** Swap glyphs per locale (e.g., Arabic editors often use `ع` for Bold, `م` for Italic, `ت` underlined for Underline), or—if keeping `B`/`I`/`U` to match global suites like Office/Google Docs in Japan—keep them strictly **unflipped** in RTL.
- **Always attach localized `aria-label`s and fast tooltips** (e.g., Arabic/Japanese names for Bold, Italic, Underline) so users never rely on the glyph alone.
