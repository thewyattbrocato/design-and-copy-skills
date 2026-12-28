Assumed neutral studio defaults (limewash walls, left-side overcast window light, charcoal apron, cream linen sleeves, speckled buff stoneware with a satin off-white glaze)—swap those physical details to match your actual studio and piece, without adding invented text or logos.

### 1. Structure with split verbatim anchor blocks

Keep every prompt in priority order—**(1) shot size and camera angle, (2) subject and static material state, (3) setting, (4) directional light, (5) lens/film character, (6) palette**—using two reusable blocks pasted word-for-word:

- **World anchor (38 words — paste verbatim into Shots 1, 2, and 3):**
  > Quiet ceramic studio with warm off-white limewash plaster walls and raw oak shelving, illuminated by soft diffused overcast daylight from a tall left-side window, natural 5200K color balance, muted earth-and-stone palette, and subtle fine 35mm editorial film grain.
- **Potter anchor (paste verbatim into Shots 1 and 2; omit completely from Shot 3):**
  > A woman potter in her 30s with dark hair tied back in a loose low bun, wearing a faded charcoal canvas apron over a rolled-sleeve cream linen shirt, clay-dusted forearms
- **Hero vessel continuity:** Reuse `"low, wide-rimmed speckled buff stoneware bowl"` across all three shots, shifting only its physical state from wet thrown clay on the wheel (Shots 1–2) to kiln-fired satin glaze on the shelf (Shot 3). Omitting the potter entirely from Shot 3 keeps the generator from squeezing hands or a torso back into the detail frame.

### 2. Separate tool settings and workflow order

Set these in generator/API parameters rather than inside scene prose:
- **Aspect ratio:** `16:9` across all three stills (matches the downstream video ratio so I2V does not crop or warp edges).
- **Output format:** High-resolution PNG (or lossless still).
- **Negative-prompt field (only if your engine provides one):** `text, logos, watermarks, captions`. Keep `"no"`, `"don't"`, and `"without"` out of the main prompts.
- **Generation sequence:** Approve **Shot 1** first, then attach it as **Image 1** reference when generating **Shots 2 and 3** with an explicit preservation contract.

### 3. Shot-by-shot anchor prompts

**Shot 1 — Establishing wide (video anchor, push-in margin, caption clearance)**
> Wide establishing shot at eye level, positioned several paces back from the wheel. A woman potter in her 30s with dark hair tied back in a loose low bun, wearing a faded charcoal canvas apron over a rolled-sleeve cream linen shirt, clay-dusted forearms, sits centered in the upper two-thirds at a pottery wheel, both wet hands resting poised around the rim of a low, wide-rimmed bowl of wet speckled buff stoneware clay on a damp aluminum wheel head. The lower quarter of the frame shows only plain, matte, evenly shadowed warm gray concrete floor with soft falloff, leaving generous plaster headroom above her head and open breathing room along both sides of the wheel. Quiet ceramic studio with warm off-white limewash plaster walls and raw oak shelving, illuminated by soft diffused overcast daylight from a tall left-side window, natural 5200K color balance, muted earth-and-stone palette, and subtle fine 35mm editorial film grain. Captured on a 24mm lens at f/5.6, crisp focus from the damp wheel head to the rear shelves.

*(Note: Shot 1 describes a crisp, static starting pose—no camera-motion verbs like `"slow push-in"` or `"dolly"`—which belong only in the later image-to-video prompt. Reserving the calm lower **quarter** gives extra margin so the bottom-fifth caption stays over clean floor as the push-in zooms.)*

**Shot 2 — Medium shot of hands shaping the bowl (pass approved Shot 1 as `Image 1`)**
> Use Image 1 (the approved Shot 1 wide still) as the continuity reference: keep the potter's wardrobe, hands, speckled stoneware clay, studio wall and oak shelf finishes, left-side overcast window light, 5200K color balance, and film look unchanged while moving only the camera closer to a medium three-quarter view of the wheel. Medium three-quarter shot angled slightly downward toward the wheel. A woman potter in her 30s with dark hair tied back in a loose low bun, wearing a faded charcoal canvas apron over a rolled-sleeve cream linen shirt, clay-dusted forearms, leans in with both slip-coated hands cradling the curved outer wall and rim of a low, wide-rimmed bowl of wet speckled buff stoneware clay centered on the damp aluminum wheel head. Softly blurred raw wood bats rest on a side rack behind her. Quiet ceramic studio with warm off-white limewash plaster walls and raw oak shelving, illuminated by soft diffused overcast daylight from a tall left-side window, natural 5200K color balance, muted earth-and-stone palette, and subtle fine 35mm editorial film grain. Captured on a 50mm lens at f/2.8, sharp focus on her fingertips and wet thrown clay ridges with gentle background falloff.

**Shot 3 — Detail of finished glazed bowl (pass approved Shot 1 as `Image 1`, omit potter anchor)**
> Use Image 1 (the approved Shot 1 wide still) as the continuity reference: keep the studio wall tone, raw oak shelf finish, left-side overcast window light, 5200K color balance, muted palette, film look, and the bowl's wide-rimmed silhouette and proportions unchanged while moving to a close still-life detail of the finished glazed bowl alone on the shelf. Eye-level close-up detail framed slightly off-center along a raw oak shelf plank. A low, wide-rimmed speckled buff stoneware bowl, kiln-fired and finished in a satin off-white glaze with subtle iron flecks showing through and a trimmed raw clay foot ring, rests on the weathered oak grain with a soft grounded contact shadow beneath its base. Behind it, warm plaster falls gently out of focus. Quiet ceramic studio with warm off-white limewash plaster walls and raw oak shelving, illuminated by soft diffused overcast daylight from a tall left-side window, natural 5200K color balance, muted earth-and-stone palette, and subtle fine 35mm editorial film grain. Captured on an 85mm lens at f/2.8, sharp texture on the satin glaze rim and oak grain with soft background separation.

### Verification notes

1. Overlay your actual bottom-fifth caption bar on Shot 1 at both frame 1 and the simulated zoomed-in end crop before animating to confirm legibility, headroom, and side margins after the push-in.
2. If Shot 2 pulls out too wide to fit the potter's head, trim only `"dark hair tied back in a loose low bun, "` in that shot while keeping sleeves, apron, forearms, and the world anchor verbatim; if you need an exact glaze hex color in Shot 3, bind it directly to the glaze (`"a satin glaze in #EAE4D8"`), never as a loose hex list at the end.
