### What's causing each issue

1. **Garbled text**
   - **Unquoted and duplicated copy:** `Autumn Night Market` appears twice—once as a scene description (`for Autumn Night Market`) and once as literal text (`title text AUTUMN NIGHT MARKET`) with no quotation marks. Image models blur semantic tokens and literal lettering, which causes dropped words, doubling, or scrambled characters.
   - **No reserved quiet zone:** You put `a string of warm bulbs overhead` in the same top area as the title, and dense stalls/ground near the bottom date. When text competes with busy detail, small characters like `OCT 18 6PM` break down first.
   - **Missing typography cues + distressed style:** `vintage screenprint style` adds grain, halftone dots, and rough edges. Without explicit lettering instructions (bold, clean, flat, high-contrast, spaced out), that texture eats through the glyphs.

2. **Colors bleeding onto the wrong objects**
   - **Unbound hex codes at the end:** Dropping `#D95D39, #2E4057, #F4D35E, #1B1B1E` as a bare list gives the model no mapping for *where* each color belongs. Most image models parse raw hex codes poorly (treating them as loose palette vibes or even printing `#`-like gibberish onto the image) and scatter the hues across the whole canvas.
   - **No light neutral in the palette:** Your four colors are dark/saturated (`burnt orange`, `deep slate navy`, `golden yellow`, `charcoal`) with no cream/off-white for paper stock, shirts, or skin. That forces the model to invent unrequested tones or flood faces and highlights with yellow/orange.
   - **Screenprint style amplifies bleed:** Vintage screenprinting is associated with ink misregistration and overprinting. Unless you explicitly ask for crisp registration and flat solid fills, colors intentionally spill across borders.

3. **Awkwardly overlapping people**
   - **Contradictory headcount:** You ask for **`4 vendors at wooden stalls`** *and then* list **a chef**, **a florist**, and **a musician**. Models read that ambiguously as 4, 6, or 7 people, squeezing extra half-figures between stalls and fusing limbs.
   - **No spacing, framing, or depth separation:** `left / center / right` sets rough horizontal order, not separation. Without a vertical aspect ratio, camera framing (e.g., waist-up), and visible gaps between bays, three limb-heavy actions (tossing dumplings, holding sunflowers, playing guitar) collide across one shared counter.
   - **Role/prop mismatch:** Putting a guitarist "at a wooden stall" cramps the guitar neck across adjacent figures unless you separate him into his own bay or open space.

---

### How to restructure the prompt

Order the prompt from **layout → exact subjects → color-to-object map → style → quoted text**, and keep raw hex codes out of the prompt text:

1. **Set aspect ratio and vertical bands** (top banner for title, middle band for illustration, bottom bar for date).
2. **Fix the headcount** (match the number to the named people—either 3 named figures or explicitly name a 4th).
3. **Define spacing and depth** (separate stalls with visible background gaps; place string lights *below* the title banner).
4. **Replace raw hex codes with plain color names assigned to specific layers** (and add warm cream/off-white paper tone if you want cleaner faces and highlights).
5. **Quote the exact text once** in reserved solid-color bands, with explicit font/contrast cues and "no other text."

---

### Rewritten prompt (drop-in)

> Vertical 2:3 vintage 4-color screenprint event poster arranged in three clean horizontal bands: a solid deep slate navy title band across the top 18%, a middle market illustration, and a solid deep slate navy footer bar across the bottom 12%.
>
> **Middle scene:** Exactly three evenly spaced wooden market stalls viewed straight-on at waist-up height, separated by wide visible gaps of solid deep slate navy sky between each stall. No overlapping figures and no extra background crowd. A single horizontal string of glowing golden yellow bulbs hangs straight across the sky *below* the top title band.
> - **Left stall:** a chef in a burnt orange apron tossing dumplings in a charcoal wok.
> - **Center stall:** a florist in a charcoal shirt holding a compact bouquet of golden yellow sunflowers inside the stall frame.
> - **Right stall:** a musician standing squarely in front of an open stall bay, wearing a golden yellow shirt and holding an acoustic guitar angled neatly inward without crossing the center stall.
>
> **Color assignment (strict flat spot-ink palette, clean unblended fills):**
> - **Deep slate navy:** night sky, sky gaps between stalls, solid top title band, solid bottom footer band.
> - **Near-black charcoal:** crisp bold ink outlines, stall shadows, wok, guitar body, hair, and structural beams.
> - **Burnt orange:** stall awnings, wooden counter fronts, chef's apron, small autumn leaf accents.
> - **Warm golden yellow:** overhead string bulbs, sunflower petals, musician's shirt, title and date lettering.
> - *(Optional for natural skin/highlights: warm off-white paper stock showing through faces and subtle highlights.)*
>
> **Typography (exact text only, crisp flat edges, no texture over letters):**
> - Centered inside the solid top navy band: `"AUTUMN NIGHT MARKET"` in bold, condensed, uppercase golden yellow sans-serif lettering on one clean line with generous padding.
> - Centered inside the solid bottom navy band: `"OCT 18 • 6 PM"` in bold, clean golden yellow sans-serif lettering with wide letter spacing.
>
> **Style:** Clean modern-vintage screenprint illustration, flat solid shapes, thick uniform charcoal outlines, sharp ink registration, minimal halftone grain restricted to shadows, balanced negative space. No other text, labels, numbers, or logos anywhere on the poster.

*(Note: I aligned the count to the **3** named people. If you genuinely need a **4th vendor**, add a fourth named role and switch to a 2×2 grid or a wider aspect ratio—four side-by-side stalls on a narrow portrait flyer will crowd badly.)*

**If your generator has a separate negative prompt field:**
> overlapping bodies, merged limbs, extra background vendors, crowd, color bleeding, ink misregistration, text behind bulbs, distressed or grungy lettering, misspelled words, duplicate title, hex codes, watermarks, signatures

---

### Practical workflow tip for real flyers

If exact brand hex codes (`#D95D39`, `#2E4057`, `#F4D35E`, `#1B1B1E`) and guaranteed crisp text matter, generate the **illustration only** with empty solid navy bands at the top and bottom (removing the typography instructions), then add `"AUTUMN NIGHT MARKET"` and `"OCT 18 • 6 PM"` plus exact color swatches/adjustments in a layout tool (Figma, Canva, Illustrator, etc.). That eliminates garbled lettering and gives you exact print-ready hex colors on the first try.
