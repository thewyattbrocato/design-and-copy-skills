Treat the three prompts as a **modular template**: lock a shared visual spine verbatim across all three, change only the shot-specific camera/action/state block, and keep video motion and caption graphics out of the still prompts.

---

### 1. Recommended Prompt Architecture (4 Blocks)

Use this exact order for every still, copying Blocks 1, 2, and 4 **word-for-word** (paraphrasing causes style and color drift between shots):

1. **Camera, light, and color lock (identical):** `16:9` widescreen, level horizon, camera/film look (skip buzzwords like *"8K hyperrealistic"*—use real photographic cues), one fixed key-light direction and quality (e.g., soft overcast daylight from a tall window on **camera-left**), white balance (~5200K–5600K), and a tight 3–4 color studio palette.
2. **Studio, wardrobe, and hero-bowl lock (identical or state-linked):** Same wall texture, shelf wood species, wheel finish, potter appearance/sleeves/apron, hand rules (e.g., bare hands, short nails, clay-dusted forearms), and the **same bowl silhouette** (e.g., wide gently flared rim, rounded belly, low trimmed foot ring).
3. **Shot-specific block (varies):** Focal length, camera height/angle, screen direction, foreground/midground/background depth, subject action or object state, and framing margins.
4. **Exclusions / negative prompt (identical + shot tweaks):** No text, no captions, no bars/letterboxing, no logos, no UI overlays, no motion blur, no water splashes or flying droplets, no heavy high-frequency patterns (checks, wire grids, cluttered tools), no distorted or overlapping fingers.

> **Reference workflow matters as much as wording:** Generate **Shot 1 first** and approve it as your master frame. Feed Shot 1 as a style/environment/subject reference when generating Shots 2 and 3. If the finished bowl in Shot 3 is a real SKU you sell, anchor Shot 3 directly on a real product photo and relight/composite it to match Shot 1’s wood shelf and camera-left light rather than letting the model invent the glaze.

---

### 2. Shot-by-Shot Rules (Continuity + I2V Readiness)

| Aspect | Shot 1: Establishing Wide (I2V) | Shot 2: Hands Shaping Medium | Shot 3: Finished Bowl Detail |
| :--- | :--- | :--- | :--- |
| **Focal length & stop** | ~28–35mm, moderate DOF (f/4–f/5.6) so background shelves stay readable for parallax | ~50mm, natural moderate DOF (f/2.8–f/4) | ~85mm tight product detail (f/2.8–f/4), not extreme macro |
| **Angle & screen direction** | Slight 3/4 diagonal wide (not flat against a wall) so a push-in produces real depth parallax; potter right-of-center facing camera-left toward the window | Slight high 3/4 angle looking down at wheel head; forearms entering from **camera-right** to match Shot 1’s 180° axis | Eye-level or gentle 10–15° downward angle on the same wall shelf; light still entering from **camera-left** |
| **Depth & motion safety** | Clean foreground/midground/background layering; **no large blurred blobs across the center**; generous headroom and side margin for a 5–10% push-in | Crisp hands and wet clay rim (zero motion blur); **5 distinct fingers per hand**, separated cleanly against the dark splash pan or apron | Contact shadow flush beneath unglazed foot ring; calm negative space; optional softly blurred companion piece far back |
| **Object state** | Raw wet stoneware bowl centered on the wheel; stable mid-throw posture | Same raw wet buff-grey clay, crisp throwing ribs, light wet sheen | Same silhouette **fired & glazed** (slightly shrunk proportion, subtle rib rings under glaze, raw toasted foot) |
| **Bottom-fifth safe zone** | **Keep the lower 20% visually quiet, even, and uncluttered** (shadowed floor, muted lower wheel table) — hands, wheel rim, and bowl all sit clearly above it | Keep wrists/bottom margin calm so transitions and optional captions stay unobstructed | Keep the wood shelf edge low or clean enough for consistent end-frame balance |

---

### 3. Concrete Worked Structure

Replace bracketed `[placeholders]` with your studio/product specifics and lock Blocks 1, 2, and 4 across all three generations:

```text
[BLOCK 1 — LOCKED LOOK & LIGHT]
Natural editorial 16:9 horizontal cinema still, level horizon, shot on 35mm full-frame
with organic subtle grain, true-to-life exposure, calm earthy contrast, lifted neutral
shadows. Soft diffused overcast morning daylight from a tall studio window on camera-left
at ~5400K, gentle natural falloff, consistent soft shadows falling to camera-right.
Muted palette: warm limewash plaster walls, raw honeyed oak wood, wet speckled buff-grey
stoneware clay, charcoal-slate linen. Crisp frozen shutter, no motion blur.

[BLOCK 2 — LOCKED WORLD & SUBJECT]
Small artisanal ceramic studio with textured matte limewash walls, thick raw oak wall
shelves holding sparse greenware bowls, minimalist matte dark-grey electric pottery wheel.
Female potter in her [age range], hair tied back in a low bun, rolled-up oatmeal linen
shirt sleeves, charcoal linen apron, bare hands with short trimmed nails and light
clay dust on forearms (no rings, watch, or bracelets). Signature stoneware bowl silhouette:
gently flared wide rim, soft rounded belly, low trimmed foot ring.
```

Then append **one** shot block per image:

* **Shot 1 (Establishing Wide — static still for I2V):**
  > `35mm lens, f/4.5, slightly elevated three-quarter wide establishing shot showing real room depth. Potter sits right-of-center facing camera-left toward the window, hands resting steadily on the centered wet raw stoneware bowl on the wheel. Sunlit window on camera-left; oak shelving in soft readable depth on the background wall; subtle edge of a wooden stool far left for parallax, clear of center. Head, hands, wheel rim, and bowl all framed comfortably inside the upper and middle 75% with breathing room on top and sides. Bottom fifth (lower 20%) of the frame is open, shadowed, visually quiet matte concrete floor and lower wheel cabinet with no hero objects, clutter, or bright highlights.`

* **Shot 2 (Medium Hands):**
  > `50mm lens, f/3.2, medium close-up from a gentle high three-quarter angle over the wheel head. Same potter’s clay-dusted bare hands and rolled oatmeal linen sleeves entering from camera-right, symmetrically cradling and shaping the wet speckled buff-grey stoneware bowl silhouette on the centered wheel head. Fine horizontal throwing rings, thin water sheen catching camera-left window light, dark matte splash pan cleanly separating fingers and bowl rim. Crisp focus on fingertips and rim, no smeared clay or flying slip droplets.`

* **Shot 3 (Finished Glazed Bowl Detail):**
  > `85mm lens, f/3.5, intimate product detail framing the finished, kiln-fired version of the exact same stoneware bowl silhouette—wide gently flared rim, rounded belly, low trimmed foot ring—resting on the same raw honeyed oak studio shelf against the matte warm limewash wall. Finished in [glaze finish/color, e.g., satin warm-sand ash glaze with subtle iron speckles and faint throwing ribs beneath], unglazed toasted buff raw clay foot seated flush with a crisp soft contact shadow. Soft camera-left window light creates smooth specular roll-off along the curve; one plain neutral vessel faintly out of focus far right for studio continuity. Calm open margin along the bottom fifth.`

* **Block 4 — Exclusions (all three):**
  > `No text, captions, watermarks, logos, graphic bars, letterboxing, split-screen, UI overlays, motion blur, water splashes, flying clay, harsh flash, orange-teal grading, high-frequency patterned fabrics, wire grids, crowded clutter, extra or merged fingers, warped rims, floating objects.`

---

### 4. Shot 1 Downstream Video & Caption-Bar Checklist

* **Do *not* ask the still model for the caption bar or push-in.** Prompts like *"leave space for a caption bar"* or *"slow push-in"* frequently trigger fake dark boxes, gibberish text, or smeared motion blur. Describe a **quiet bottom 20% floor/surface** in the still prompt; add the translucent/solid caption bar and typography in your editor.
* **Test the bottom-fifth mask *before* animating.** Drop a temporary 20% bottom bar over Shot 1 and check both at `100%` scale (start frame) and `110%` center-zoom (simulated push-in end frame). If the wheel rim, bowl, or hands touch or approach the bar, reframe slightly higher before spending I2V credits.
* **Put camera motion in the separate I2V prompt—and keep it single-axis:**
  > `Subtle slow straight forward camera push-in (5–8% over the clip), locked horizon, zero pan or orbit. Static tripod-stabilized feel. Potter remains calm and steady with subtle natural breathing and gentle pressure; wheel spins slowly and smoothly beneath her hands. Preserve exact hands, bowl silhouette, window light, and uncluttered bottom fifth. No warping, flicker, morphing, or splash artifacts.`
* **Avoid I2V flicker traps:** Fine plaid/striped linen, pegboards, brick/tile seams, dense tool racks, and wheel brand stickers tend to shimmer during push-ins. Stick to matte plaster, broad wood grain, and solid fabrics behind the subject.
* **Unify in post:** Apply one shared subtle color-balance pass and matched film grain across Shot 1 (video), Shot 2, and Shot 3 so skin warmth, clay tone, and shadow density lock together seamlessly across the cuts.
