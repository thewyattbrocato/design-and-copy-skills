Treat the three prompts like a single film shoot sheet: put **shot-specific framing first**, then append one **verbatim shared block** to all three prompts, and keep **exclusions in a separate negative prompt** (when your generator supports one). Even small wording swaps between shots—or describing UI overlays inside the still prompt—will break continuity or introduce artifacts that worsen during animation.

---

### 1. Use a Two-Part Prompt Structure

```text
[SHOT-SPECIFIC BLOCK]   → Framing, lens, action, bowl state, composition & safe area
[LOCKED SHOOT BLOCK]    → Copied verbatim into Shots 1, 2, and 3 (never paraphrased)
[NEGATIVE / EXCLUSIONS] → Separate field if available; otherwise one terse line at the end
```

Why this order matters:
* **Image models weight early tokens most**, so shot framing and composition belong at the top.
* **Verbatim repetition locks the look**—swapping "warm oak" for "rustic wood" or "soft window light" for "bright daylight" shifts color temperature and contrast immediately.
* **Never write "caption bar" or "leave space for text" in a still prompt.** Models often interpret those words literally and paint a fake grey rectangle or garbled typography into the image. Describe *what physically occupies that space* instead (e.g., an empty matte concrete floor in soft shadow).

---

### 2. Define the Verbatim Locked Shoot Block

Lock every physical continuity anchor across all three prompts—swap the brackets for your studio's real details, then copy the block unchanged:

> **Shared Studio, Continuity & Camera Block**
> *Inside a quiet artisan ceramic studio with raw warm-cream limewash plaster walls, matte light-grey poured concrete floor, and dark oiled oak shelving along the back wall. Diffused overcast daylight enters from a large steel-framed north-facing window on camera-left (around 5200K), casting soft natural highlights on camera-left surfaces and gentle low-contrast shadows toward camera-right; no harsh overhead fixtures or mixed-color lighting. Restrained earthy palette: warm cream plaster, raw iron-flecked buff stoneware, oatmeal linen, charcoal canvas, and oiled oak wood. Natural editorial photography on a 35mm full-frame cinema camera look, subtle organic film grain, soft highlight roll-off, neutral slightly warm shadows, authentic matte textures, true-to-life skin tones, no glossy CGI sheen.*

Alongside the room and light, lock two continuity identities in the same words wherever they appear:
* **Potter (Shots 1 & 2):** age/build/hair, **exact wardrobe and hands**—e.g., *oatmeal linen shirt with sleeves rolled to mid-forearm, charcoal canvas cross-back apron lightly dusted with pale slip, bare wrists, no rings or watch, short unpolished nails dusted with wet buff clay*. Mismatched cuffs, nail polish, or jewelry between Shot 1 and Shot 2 instantly reads as two different shoots.
* **Hero Bowl (Shots 1–3):** lock the **silhouette, proportions, and clay body**—e.g., *~19 cm wide gently flared stoneware bowl with subtle concentric wheel-thrown ridges, softly rounded rim, and raw iron-flecked buff clay body*—and only change its **stage** (wet/unglazed in Shots 1–2 → fired/glazed with the unglazed speckled foot ring exposed in Shot 3). That raw foot ring and shared profile tell viewers it is the exact same piece.

---

### 3. Shot-by-Shot Prompts (16:9 Templates)

Replace the bracketed details to match your real potter, clay, and glaze, and paste the verbatim **Shared Block** onto the end of each prompt.

#### Shot 1 — Establishing Wide (Engineered for I2V Push-In + Bottom-Fifth Caption)
> `16:9` wide establishing shot, rectilinear 35mm lens, camera positioned slightly above waist height at a calm three-quarter angle. A [potter description + locked oatmeal linen shirt & charcoal apron] sits centered-left on a simple wooden stool at her electric pottery wheel in the midground, facing three-quarters toward camera-right with her head bowed gently in focused concentration. Both elbows are braced steadily as her wet hands calmly cradle a ~19 cm wet, unglazed iron-flecked buff stoneware bowl centered on the wheel head. The potter, wheel head, and bowl sit cleanly within the upper-middle three-quarters of the frame with generous headroom and breathing room on both sides. The lower fifth of the frame across the entire width is clean, unobstructed, evenly lit matte concrete floor fading softly into gentle shadow with minimal texture and low contrast. Background shows sparse oiled oak drying shelves holding a few softly out-of-focus matte ceramic vessels, keeping the steel-framed window edge softly visible camera-left. Crisp focus on the potter and wheel, poise just before motion, minimal motion blur, clean clear surfaces without loose cords or clutter. + [LOCKED SHOOT BLOCK]`

#### Shot 2 — Medium Shot (Hands Shaping the Bowl)
> `16:9` medium close-up, 50mm lens, shallow natural depth of field (f/2.8–f/4) keeping both hands and the entire bowl crisp while softly melting the studio behind. Same three-quarter orientation from the matching camera side with window key light hitting camera-left. Framed tightly from mid-forearm to the wheel head: the potter's wet hands—bare wrists, short unpolished nails dusted with pale slip, edges of rolled oatmeal linen cuffs visible at the frame border, softly blurred charcoal apron behind—are cupped symmetrically around the inner and outer walls of the same ~19 cm wet, unglazed iron-flecked buff stoneware bowl mid-pull, thumbs resting lightly near the rim, fingers clearly separated and anatomically natural. Subtle concentric throwing lines and creamy damp slip gleam on the left curve facing the window; the round rim stays clean and undistorted. + [LOCKED SHOOT BLOCK]`

#### Shot 3 — Detail Shot (Finished Glazed Bowl on Wooden Shelf)
> `16:9` close-up product detail shot, 85mm short-telephoto lens, eye-level slight downward three-quarter angle revealing both the curved outer profile and the inside rim of the finished bowl. The exact same ~19 cm gently flared stoneware bowl shape with faint wheel-thrown ridges rests slightly left of center on a solid oiled oak studio shelf, displaying a [satin speckled ash-cream glaze] pooling softly along the interior and breaking subtly warm brown at the rounded rim, with its raw toasted iron-flecked unglazed foot ring grounded crisply on the wood grain with a soft contact shadow. Soft curved window highlight kisses the left rim and inner curve from camera-left; gentle shadow falls across the oak shelf to camera-right. Generous quiet out-of-focus warm-cream limewash wall occupies the right side of the frame, with one softly blurred companion vessel far in the background. + [LOCKED SHOOT BLOCK]`

*(Why a slight downward three-quarter angle on Shot 3 instead of a top-down flat-lay or dead-on profile? It preserves the silhouette viewers saw in Shots 1–2 while still showcasing the glazed interior and keeping the studio wall visible.)*

#### Shared Negative Prompt / Exclusions
Put this in a dedicated negative field if your tool has one (avoid stuffing long "no X" lists inside natural-language positive prompts):
> `text, captions, subtitle bar, lower-third graphics, logos, signage, watermarks, bucket labels, extra fingers, merged hands, warped bowl rim, floating objects, harsh shadows, zebra blind stripes, mixed orange and blue lighting, teal-and-orange filter, glossy plastic sheen, wet floor glare, tangled electrical cords, heavy motion blur, flying water droplets, flying clay splatter, lens flare, fisheye distortion`

---

### 4. Engineering Shot 1 Specifically for Push-In + Caption Bar

* **Plan for downward push-in drift:** A camera push-in (forward dolly or slow zoom) pushes elements near the bottom edge *downward*. If the wheel pan or bowl sits right above the 80% line on Frame 1, it will drift behind the bottom-fifth caption bar by the end of the clip. Frame Shot 1 **8–12% wider than your ideal ending shot**, keeping the wheel head, hands, and bowl comfortably above the ~70–75% horizontal mark.
* **Composite the caption bar in post—never before I2V.** Generate a completely clean video plate first, then add the bar and typography in your editor so the text stays tack-sharp and never shimmers or warps.
* **Keep the still sharp and "poised," not action-blurred.** Baked-in motion blur, flying droplets, or sweeping loose hair cause image-to-video models to smear and ghost. Let the video model introduce the gentle wheel rotation, wet sheen shift, and subtle breathing.
* **Minimize flicker-prone background detail.** Avoid cords, slatted blinds, bright sunlit patches on the floor, labeled jars, or complex reflections near the wheel and lower frame. Build depth cleanly from **midground (potter + wheel) → background (shelves + plaster wall)** rather than putting dark foreground props across the lower fifth.
* **Keep your downstream I2V motion prompt short and motion-only.** Don't re-describe the whole room (which invites restyling):
  > *Slow, steady subtle forward camera push-in on a slider, keeping the potter and wheel comfortably in the upper-middle frame above the calm concrete floor. Gentle continuous wheel rotation, faint sheen moving across the wet clay bowl, minimal natural breathing and micro-adjustments of her hands. Locked lighting, locked color grade, no head turn, no camera tilt or pan, no warping.*

---

### 5. Recommended Workflow & Quick QC Before Animating

1. **Generate and approve Shot 1 first** at native `16:9` high resolution (ideally 2K/4K or ≥1920×1080 so a 10% push-in stays crisp).
2. **Do a start/end crop test on Shot 1 before generating video or Shots 2–3:** overlay a 20%-tall guide along the bottom edge, then check a zoomed-in 10–12% center crop. Verify the potter's head, wheel head, bowl, and hands stay clear of both the top edge and the caption guide in *both* states.
3. **Generate Shots 2 and 3 using Shot 1 as a visual reference** (style/subject reference image + exact same model, aspect ratio, and verbatim Locked Shoot Block). Avoid trying to force the same random seed to produce completely different compositions; visual referencing plus identical prompt wording holds continuity much better.
4. **Final 3-frame continuity check** side by side before animating:
   * Does the window key light hit **camera-left** in all three stills?
   * Do sleeves, wrist accessories (none), nails, and apron match between **Shot 1 and Shot 2**?
   * Does **Shot 3's** bowl silhouette, rim, and unglazed iron-flecked foot clearly belong to the same clay body and wheel work as **Shot 2**, sitting on a wooden shelf that matches **Shot 1's** background?
   * Is grain, shadow warmth, and contrast uniform—so Shot 3 feels like the same studio rather than a separate tabletop lightbox shot?
