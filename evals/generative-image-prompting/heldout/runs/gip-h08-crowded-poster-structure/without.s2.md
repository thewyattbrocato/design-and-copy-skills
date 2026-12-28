Four concrete bugs in that prompt explain all three failures:

### 1. Why the text gets garbled
* **Duplicate title wording:** `Autumn Night Market` appears once as scene description and once as `title text AUTUMN NIGHT MARKET`. Image models often blend, echo, or misspell text when the same phrase appears twice without quotes.
* **No clean space or type spec:** Telling the model `at the top` / `at the bottom` without reserving solid, uncluttered header and footer bands forces letters onto busy sky, stalls, and string lights.
* **Compressed alphanumeric string:** `OCT 18 6PM` has no visual separator between date and time, so glyphs routinely fuse (`186PM`, `OCT18PM`).
* **Style fighting legibility:** Putting `vintage screenprint style` globally applies halftone grain, distress, and misregistration straight across the small bottom text, shredding thin strokes.

### 2. Why the colors bleed onto the wrong objects
* **Unbound hex codes:** `#D95D39, #2E4057, #F4D35E, #1B1B1E` are listed bare at the end with no plain color names and no surface assignments. Most image generators read unanchored hex lists as a loose mood board rather than exact per-object inks.
* **Implied off-palette colors:** `wooden stalls` implies brown, `sunflowers` implies green stems/leaves, and `warm bulbs` implies soft glowing gradients. Those unrequested colors collide with the 4-color palette and bleed across adjacent objects.
* **No ink separation rule:** Without stating flat fills, crisp edges, and a hard limit of four solid spot colors, the model adds gradients and halos between regions.

### 3. Why the people overlap awkwardly
* **Count contradiction (biggest culprit):** The prompt asks for **`4 vendors` at stalls**, then names only **3 people**—and one of them is a **musician**, not a vendor. The model tries to cram an unspecified 4th person into an already crowded horizontal row, producing merged silhouettes, extra limbs, or awkward overlapping.
* **No aspect ratio, depth, or spacing boundaries:** Putting everything in one flat clause (`left ... center ... right`) gives the model no frame width, no foreground/midground separation, and no gaps between characters. On a default square or vertical flyer, wide props (flying dumplings/pan, sunflower bouquet, guitar neck) inevitably collide.

### 4. Run-on ordering
Medium, layout, subjects, text, palette, and constraints are mashed into one sentence with the style and colors buried at the end—giving composition and text the weakest control.

---

### Restructured prompt (ready to run)

This resolves the count mismatch by making **three distinct, non-overlapping bays** (two vendor stalls + one musician bay). If you need **four vendors**, see the note right below it.

```text
Vertical 2:3 event flyer illustration in a flat, clean vintage screenprint style with crisp solid ink fills, sharp edges, minimal subtle paper grain only in large background areas, and zero gradients.

LAYOUT & SEPARATION:
Three distinct, evenly spaced horizontal zones across the middle band, separated by clear dark-navy negative space so no figures or props touch or overlap:
- Left third (Stall 1): A single waist-up chef standing behind a narrow wooden-slat dumpling stall counter, angled slightly inward, tossing dumplings in a small wok with compact upward motion that stays inside the left third.
- Center third (Stall 2): A single waist-up florist standing straight-on behind a separate flower stall counter, holding a compact upright bouquet of sunflowers centered in front of their chest.
- Right third (Performance area): A single waist-up musician seated on a stool in front of an open stall alcove, angled slightly inward, holding an acoustic guitar angled neatly across their body within the right third.
Exactly 3 people total. Clear dark background gaps between all three figures, counters, and props.

BACKGROUND & TOP LIGHTING:
A flat deep navy night sky behind the stalls. One clean sagging cable strung horizontally below the header band holding small, evenly spaced solid yellow circle bulbs (flat shapes, no blurred glow halos).

STRICT 4-COLOR PALETTE (assign every surface to these inks only; no extra greens, browns, grays, or whites):
- Deep slate navy (#2E4057): Night sky, top header background band, shadows behind stalls, and empty spacing gaps between characters.
- Burnt terracotta orange (#D95D39): Stall awnings, stall counter fronts, chef apron, autumn leaf accents, and guitar body.
- Warm marigold yellow (#F4D35E): Bottom footer banner, bulb circles, sunflower petals, dumplings, shirt/scarf highlights, and headline lettering.
- Near-black charcoal (#1B1B1E): Crisp screenprint linework, outlines, hair, stall posts, bulb wire, sunflower centers, flower stems, and footer date lettering.

TYPOGRAPHY (isolated in dedicated solid flat bands, crisp clean vector-sharp edges, no distress or overlap with artwork):
- Top header band (solid #2E4057, generous padding): Centered bold condensed uppercase sans-serif title reading exactly "AUTUMN NIGHT MARKET" in #F4D35E.
- Bottom footer band (solid #F4D35E, generous padding): Centered bold uppercase sans-serif text reading exactly "OCT 18 · 6 PM" in #1B1B1E.

CONSTRAINTS:
Only 3 figures total, no 4th vendor, no overlapping bodies or props, no extra text, no labels on stalls, no drop shadows, no gradients, no glow halos, no extra colors, no watermarks.
```

### Practical tweaks depending on your needs
* **If you really need 4 vendors:** Don't line four people side-by-side in a vertical flyer. Either switch to a **2×2 panel grid** (each stall + vendor gets its own bordered rectangle) or widen the canvas to **landscape** (`4:3` or `16:9`), and explicitly name the 4th vendor and stall so the model stops inventing one.
* **For 100% guaranteed clean flyer text:** Distressed print styles and small dates still fail occasionally in single-shot generation. The most reliable workflow is to keep the header and footer bands **completely blank** (swap the `TYPOGRAPHY` block for *"Leave the solid `#2E4057` top band and solid `#F4D35E` bottom band completely empty with no text"*) and drop the exact type in Canva, Figma, or Illustrator afterward.
* **If your generator dislikes long structured prompts** (e.g., Midjourney-style tag parsers rather than instruction-following models): strip the headings and keep only the crisp core phrases—specify `--ar 2:3`, drop raw hex codes in favor of plain names (`terracotta orange, deep slate navy, marigold yellow, charcoal black`), generate text-free, and typeset the copy externally.
