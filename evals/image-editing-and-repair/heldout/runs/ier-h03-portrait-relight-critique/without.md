Do not run this prompt as written. It mixes physically incompatible lighting, unmotivated studio effects, and beauty-filter clichés in a single pass—which will turn a sharp architectural portrait into a glossy, obviously synthetic image.

---

### What Will Go Wrong

#### 1. Lighting physics and shadow mismatches
* **Day-for-night clash:** Late-afternoon sun produces warm, directional light with crisp shadow edges (under the brow, nose, chin, collar, and cast onto the wall). True blue-hour twilight is cool, broad, diffused overhead skylight with very soft shadows and low contrast. Without instructing the model to *soften and reposition those directional shadows*, you get a muddy blue tint laid over sunlit geometry—the classic cheap day-for-night look.
* **Unmotivated dual neon rims:** Magenta *and* cyan rim lights on both cheeks simultaneously imply two saturated fixtures parked just outside the frame on an outdoor limestone facade. With no light sources in the scene to explain them, the portrait immediately reads like a sci-fi promo or gaming stream, not an outdoor editorial shoot.
* **Ignored background interaction:** The prompt never tells the model to relight the limestone wall. Real porous limestone glows ochre in late-afternoon sun and shifts muted cool slate-gray at blue hour; it would also pick up faint inverse-square colored spill directly behind her shoulders and hair. Ignoring the wall either leaves her looking pasted onto a warm afternoon wall or triggers erratic neon washes across the stone that destroy its masonry texture.
* **Muddy midtones and waxy skin:** Blending warm underlying skin tones with cyan light pushes skin midtones into dull, lifeless gray-brown (cyan cancels orange), while strong magenta rims quickly clip the red/blue channels and read like bruising or plastic sheen.

#### 2. Texture, hair, and eye giveaways
* **Skin-smoothing + rim-light contradiction:** "Smooth out skin pores and stray hairs" makes AI relighting models strip micro-texture, natural asymmetry, and vellus hair, producing an airbrushed, waxy CGI finish. Removing stray hairs *while* adding strong rim lighting also creates an impossible "helmet" silhouette—in real photography, rim light highlights flyaways rather than erasing them.
* **"Sparkling" eyes:** Asking to "brighten her eyes so they sparkle" pushes models to brighten irises globally, over-whiten sclera, and hallucinate bright pinpoint catchlights. Against a dim twilight face, glowing eyes look supernatural and immediately betray AI editing.

#### 3. Prompt-structure failure modes
* **Bundled competing edits:** Asking for global relighting, two high-saturation local gels, beauty retouching, *and* eye enhancement in one pass causes severe drift—models re-render facial structure, slightly shift expression and proportions, and smudge fine fabric and stone edges.
* **Vague buzzwords:** Words like *moody*, *dramatic*, *clean magazine finish*, and *sparkle* invite default AI clichés (crushed blacks, heavy magenta/teal neon, glossy skin, overly sharpened glassy eyes).
* **No preservation locks:** Nothing tells the model to hold her exact likeness, expression, pose, clothing texture, depth of field, grain, or the limestone wall's exact carving and geometry.

#### 4. Editorial credibility risk
For an architecture profile like *Built Quarterly*, authenticity of daylight and material honesty are core to the genre. Heavy synthetic neon, altered skin/hair, and fabricated catchlights undermine documentary trust, clash with the tactile limestone setting, and risk alienating a real subject who won't recognize herself in the portrait.

---

### How to Revise the Instruction

Change each clause of the junior editor's prompt using four rules: **match the existing light geometry, motivate every light source, lock real texture, and isolate edits.**

| Original instruction | Problem | How to revise it |
| :--- | :--- | :--- |
| "Relight the whole portrait to moody blue-hour twilight" | Unconstrained full-swing shift keeps hard sun shadows or crushes blacks | Specify **early twilight / just after sunset** (smaller, far more believable jump from golden hour), state that harsh afternoon sun shadows **soften into diffused overhead skylight**, and explicitly shift the **limestone wall** to cool, muted gray-slate with matching ambient falloff |
| "add dramatic magenta and cyan neon rim lights on both cheeks" | Unmotivated, clashes with skin reflectance, reads cyberpunk | Cut dual neon entirely. Either use **natural cool skylight only** (with faint warm horizon glow at most), or replace with **one restrained, motivated edge light** on a single side (e.g., subtle warm tungsten spill from an implied building interior just out of frame—far more natural on skin and limestone) |
| "smooth out skin pores and stray hairs for a clean magazine finish" | Waxy skin, helmet-edge hair, likeness drift | Invert to **explicit preservation**: keep natural skin pores, fine lines, expression, and stray hairs intact; let any soft skylight or subtle rim naturally graze the edges of flyaways rather than erasing them |
| "brighten her eyes so they sparkle" | Glowing irises and mismatched pinpoint catchlights | Replace with **optically consistent catchlights**: keep sclera and iris exposure proportional to ambient twilight; softly reshape existing catchlights to reflect the broad, dimmer twilight sky with no added shine or sparkle |
| *(missing)* | Face, garment, and masonry drift | Add explicit **preservation constraints** (likeness, pose, clothing weave, lens sharpness, limestone grain/lines, subtle natural film grain) |

---

### Ready-to-Use Revised Prompts

Use **Option A** as the default for an editorial architecture magazine. Use **Option B** only if the art director specifically wants more visual mood/contrast.

**Option A — Natural Early Twilight (Recommended)**
> Relight this outdoor portrait subtly from late-afternoon sun to early civil twilight just after sunset, keeping the scene grounded and photorealistic. Replace the warm direct sunlight and hard shadow edges with cool, broad, diffused overhead skylight (~7000K) and softer, lower-contrast shadows across her face, neck, and clothing while maintaining the existing left/right light direction. Shift the limestone wall behind her proportionally into cool, muted gray-slate twilight tones with matching soft ambient shadows and no warm sun patches remaining; preserve the wall's exact geometry, pores, and surface texture. Keep her exact facial likeness, expression, pose, clothing texture, natural skin pores, fine lines, and stray hairs completely intact—do not smooth skin, remove flyaways, or alter hair shape. Keep her eyes naturally exposed for dim twilight: keep sclera and iris brightness restrained and realistic, adjusting the catchlights only to softly reflect the broad cool sky overhead with no extra sparkle or sharpening. Retain original lens depth of field, focus, and subtle natural photographic grain.

**Option B — Early Twilight with One Motivated Architectural Accent (Moodier Alternative)**
> *(Use everything from Option A, and add this single lighting cue instead of dual neon):* Add only a very faint, soft warm tungsten edge glow (~3200K) grazing the `[camera-left / camera-right]` side of her hair edge, shoulder, and the adjacent edge of the limestone wall, as if spilled from an out-of-frame building window or doorway. Keep the warm spill understated with natural inverse-square falloff onto the stone and outer stray hairs; do not add colored neon, gels, or a second rim light on the opposite cheek.

---

### Practical Workflow Checks Before You Run It

1. **Decide if AI relighting is even necessary.** A sharp golden-hour portrait next to warm limestone is often stronger left closer to reality—a subtle exposure drop, slightly cooler white balance, and gentle contrast curve in Lightroom or Capture One will keep 100% photographic integrity with zero artifact risk.
2. **Split retouching into separate steps.** Never bundle beauty cleanup inside a relighting prompt. Run the minimal relighting pass first, then do targeted manual cleanup (e.g., healing dust spots or one genuinely distracting flyaway) in Photoshop afterward.
3. **Check 100% zoom artifacts before approving.** Toggle before/after at 100% magnification and inspect: hairline and stray-hair transitions, lip/nostril shadow color, sclera/catchlight shape, limestone edge grain, and whether facial proportions subtly shifted.
4. **Confirm editorial policy and subject likeness.** Check *Built Quarterly*'s standard for documentary portraits—materially changing the time of day or lighting environment on a real person's editorial profile may need photographer/art-director sign-off or a caption/credit consideration (e.g., avoiding anything that misrepresents an editorial portrait as an unaltered location capture).
