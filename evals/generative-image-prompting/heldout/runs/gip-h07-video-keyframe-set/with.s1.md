*Assumption: photorealistic editorial photography for the stills; swap the placeholder potter appearance, wall/shelf materials, and glaze finish below to match your real shoot.*

### Prompt architecture (to keep all three shots in one shoot)

1. **Split your reusable text into three blocks—and drop unused ones.**
   - **World anchor (25–40 words):** studio materials, key light direction and color temperature, palette, and film look. Copy it **verbatim** into all three shots (keeping the key light on the same side preserves shoot continuity).
   - **Character anchor:** wardrobe, hair, and hand details. Copy it **verbatim** into Shots 1 and 2, and **omit it completely from Shot 3** so the generator never squeezes the potter or stray hands back into the shelf close-up.
   - **Hero-bowl form:** lock the exact vessel proportions across all three shots, changing only its physical state (wet raw clay in Shots 1–2 → fired glazed finish in Shot 3).
2. **Generate Shot 1 first and bind it as a reference.** Pass approved Shot 1 as `Image 1` into Shot 2, and approved Shot 1 + Shot 2 as `Image 1` and `Image 2` into Shot 3. Start Shots 2 and 3 with an explicit role-binding and preservation statement so lighting, color temperature, and bowl profile stay fixed while only camera distance changes.
3. **Order every prompt front to back with positive visual states.** Sequence: (1) shot size and camera angle → (2) subject and crisp static state → (3) setting/background → (4) verbatim world anchor → (5) lens and aperture. Replace quality buzzwords (`8k`, `cinematic`, `photorealistic`) with optical/material cues, and replace `"no"` / `"don't"` / `"without"` with observable conditions (`unadorned`, `open`, `alone`). If you lock brand colors, attach each hex code directly to its named object (e.g., `"matte slate glaze in #5A6B6E"`) rather than listing hex codes at the end.
4. **Keep Shot 1 video-ready and caption-safe.** Describe a **frozen starting pose**, never camera-move verbs (`"push-in"`, `"dolly"`, `"spinning"`). Leave generous headroom and side margins for the later zoom, shift the potter above vertical center, and reserve the entire bottom fifth as a quiet, low-contrast zone free of props or highlights.

---

### Tool settings (keep outside prompt prose)

| Setting | Shots 1–3 |
| --- | --- |
| Aspect ratio | `16:9` (matches the final reel so I2V avoids cropping or warping) |
| Reference inputs | Shot 1: none · Shot 2: Shot 1 as `Image 1` · Shot 3: Shot 1 as `Image 1`, Shot 2 as `Image 2` |
| Negative-prompt field *(only if your tool has one)* | `text, captions, logos, watermarks, motion blur` *(add `hands, person` on Shot 3 if needed)* |
| Export | PNG (or high-resolution lossless still) matching your I2V input resolution |

---

### Reusable verbatim blocks *(customize to match your real shoot)*

- **World anchor (33 words — copy verbatim into Shots 1, 2, and 3):**
  > Small ceramic studio with matte warm limewash walls, worn oak shelving, soft diffused north window light from the left at 5200K daylight, muted earth-and-cream palette, natural editorial photography with subtle 35mm film grain.
- **Character anchor (copy verbatim into Shots 1 and 2; omit from Shot 3):**
  > A woman potter in her mid-30s with dark hair loosely tied back, wearing a slate-gray heavy canvas apron over a rolled-sleeve cream linen shirt, clay-dusted forearms and fingers
- **Hero-bowl form (shared geometry across all 3):**
  > a wide, low-profile handmade stoneware bowl with a gently curved belly and rounded thick rim

---

### Structured still prompts

**Shot 1 — Wide establishing (I2V anchor + bottom-fifth caption zone)**
> Wide establishing shot, eye-level slightly three-quarter angle, framing the whole workstation with generous headroom and side margins. A woman potter in her mid-30s with dark hair loosely tied back, wearing a slate-gray heavy canvas apron over a rolled-sleeve cream linen shirt, clay-dusted forearms and fingers, sits poised on a low wooden stool behind a ceramic wheel in the upper-middle right of the frame, forearms angled inward with her hands gently cradling a wide, low-profile handmade stoneware bowl with a gently curved belly and rounded thick rim in wet raw buff clay on the dark wheel head. The rest of the quiet work area recedes softly behind her, and the entire bottom fifth of the frame is open, evenly shadowed smooth concrete floor, unadorned and quiet from edge to edge. Small ceramic studio with matte warm limewash walls, worn oak shelving, soft diffused north window light from the left at 5200K daylight, muted earth-and-cream palette, natural editorial photography with subtle 35mm film grain. Shot on a 24mm lens at f/5.6 for crisp environmental depth.

**Shot 2 — Medium shot (hands shaping the bowl)**
> Reference Image 1 (approved Shot 1) to preserve the studio wall tone, north window light direction, 5200K color balance, potter's slate-gray apron, cream rolled sleeves, and clay-dusted hands; change only the camera position to a closer angle. Medium shot angled downward at 35 degrees, keeping comfortable margin around both hands and the wheel rim. A woman potter in her mid-30s with dark hair loosely tied back, wearing a slate-gray heavy canvas apron over a rolled-sleeve cream linen shirt, clay-dusted forearms and fingers, leans gently forward with both hands evenly cupped around a wide, low-profile handmade stoneware bowl with a gently curved belly and rounded thick rim in wet raw buff clay centered on the dark wheel head, fine wet slip glistening along crisp concentric throwing rings. The softly blurred edge of the splash pan and apron fill the surrounding background. Small ceramic studio with matte warm limewash walls, worn oak shelving, soft diffused north window light from the left at 5200K daylight, muted earth-and-cream palette, natural editorial photography with subtle 35mm film grain. Shot on a 50mm lens at f/4 for tactile clay texture and gentle falloff.

**Shot 3 — Detail shot (finished glazed bowl on wooden shelf)**
> Reference Image 1 (approved Shot 1) to preserve the studio wall surface, oak shelf grain, north window light direction, 5200K color balance, and muted palette, and reference Image 2 (approved Shot 2) to match the bowl's exact width, curve, and rounded thick rim; change only to a tight detail framing of the finished piece resting alone on the shelf. Close-up detail shot just above rim level, placed slightly right of center with calm negative space on the left. A wide, low-profile handmade stoneware bowl with a gently curved belly and rounded thick rim, now fired and finished in a satin speckled off-white glaze with an unglazed dark clay foot ring, rests alone on a thick worn oak shelf. Smooth, softly blurred limewash wall fills the background behind the vessel. Small ceramic studio with matte warm limewash walls, worn oak shelving, soft diffused north window light from the left at 5200K daylight, muted earth-and-cream palette, natural editorial photography with subtle 35mm film grain. Shot on an 85mm lens at f/2.8 for soft background compression and crisp glaze texture.

---

- **Verify Shot 1 before animating:** Preview it with your real caption bar along the bottom fifth *and* a simulated 10–15% zoom-in crop to confirm headroom holds and the bottom band stays calm and readable through the end of the push-in.
- **Keep motion prompts separate:** Save camera push-in speed, subtle hand movement, and clip pacing strictly for your image-to-video prompt afterward—keep the still anchor prompts describing static, crisp visual states only.
