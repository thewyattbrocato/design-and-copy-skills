### What’s wrong with the original prompt

1. **`trending on artstation` causes the plastic look.** That phrase pulls generators toward 3D CGI, Unreal Engine renders, and fantasy concept art—glossy wood, waxy coffee foam, and overly slick surfaces.
2. **Quality-tag soup over-processes the image.** `8k`, `ultra realistic`, `masterpiece`, `hyperdetailed`, and `award winning photography` push toward crunchy, HDR stock-photo aesthetics with oversaturated orange lighting instead of natural, lived-in photography.
3. **Contradictory focus cues create clutter.** `bokeh` (soft blurred background) fights `hyperdetailed` and `sharp focus` (crisp detail everywhere). You end up with sharp clutter in front and busy glowing light orbs behind it.
4. **No composition or negative space for your headline.** A flat list of nouns (`books, latte art`) spreads high-contrast subjects evenly edge-to-edge. Nothing tells the model to keep the right side calm and empty.
5. **White text won’t read over bright “warm lighting.”** Generic `warm lighting` + `books` + `bokeh` usually puts glowing bulbs and pale book spines straight behind the right-hand headline. White HTML text needs a **darker, low-contrast zone** behind it.
6. **Scale clash.** Mixing `latte art` (macro tabletop detail) with `bookstore cafe` (interior wide shot) crowds the frame and forces a giant mug to compete with shelves.
7. **Vague mood words instead of real materials and light.** `cozy` and `warm` trigger clichés. Naming real, matte, imperfect materials (worn oak, unglazed stoneware, soft window light, muted paper spines) is what actually makes a photo feel authentic.

---

### Rewritten prompts

#### Option 1: Best match (latte + bookshop mood, clean dark right side for HTML text)
> Wide 16:9 candid editorial photograph of a quiet neighborhood bookshop cafe, composed strictly on the left third. On the left, a worn dark oak cafe table near a window holds an unglazed ceramic mug with simple latte art and a half-open paperback, with softly receding wooden bookshelves filled with muted, worn books in the background. Soft, directional late-afternoon natural light comes from the left window, catching subtle dust, paper texture, and steam. The entire right half of the frame falls naturally into deep, calm shadow—a dark matte espresso-colored wall and heavily out-of-focus dark timber—clean, uncluttered, and low-contrast to leave open negative space. Shot on a 35mm lens at f/2.8, subtle Kodak Portra 400 film grain, true-to-life muted tones of deep brown, cream, and sage, matte natural surfaces, authentic lived-in imperfections. No readable text on book spines, no bright light orbs or fairy lights, no logos.

#### Option 2: Space-first (if you want the bookshop vibe to lead over the coffee)
> Wide 16:9 architectural interior photograph of an intimate independent neighborhood bookshop cafe, framed from slightly far back with the main interest grouped on the left side. Floor-to-ceiling matte walnut shelves packed with well-loved books, a small wooden espresso counter, and one empty bistro table lit by a single soft window from the left. The right half of the image tapers into quiet, deep shadow along a dark plaster wall and soft out-of-focus darkness with no bright lamps, signs, or reflections. Natural overcast afternoon light, restrained earthy palette, candid documentary photography aesthetic, gentle film grain, slight natural lens falloff, unpolished lived-in charm. No harsh contrast, no glossy surfaces, no visible people, no legible book titles.

---

### Quick generator & implementation tips

- **Aspect ratio / negative prompts:** In Midjourney, drop the last "No…" sentence and append `--ar 16:9 --no 3d render, cgi, glossy, HDR, fairy lights, bokeh orbs, text, logos, oversaturated`. In natural-language models (Flux, GPT Image, Imagen), keep the positive descriptions and avoid buzzwords entirely.
- **Avoid garbled AI book titles:** Keeping shelves slightly out of focus on the left prevents distracting gibberish text on spines.
- **Add a lightweight CSS scrim anyway:** Even with a dark right side in the photo, mobile and ultrawide crops will shift your headline around. Pairing the image with a subtle right-side gradient overlay in HTML/CSS guarantees readable contrast at every viewport:
  ```css
  background:
    linear-gradient(to left, rgba(20, 15, 11, 0.72) 0%, rgba(20, 15, 11, 0.25) 55%, transparent 100%),
    url("hero.jpg") center / cover no-repeat;
  ```
