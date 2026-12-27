# Keyframes and camera craft

Use this reference when dialing in photographic realism, framing backgrounds for web/UI overlays, or building anchor stills for downstream video.

## Photographic cues that replace buzzwords

Replace abstract quality words (`hyperrealistic`, `cinematic`, `stunning`, `8k`) with real optical and lighting variables:

- **Shot scale and angle:** Extreme close-up, medium close-up, waist-up medium shot, wide establishing shot, overhead flat-lay, low-angle look-up, eye-level three-quarter view.
- **Focal length and depth:** `24mm` for wide architectural space and perspective; `35mm–50mm` for natural editorial framing; `85mm` at `f/1.8–f/2.8` for flattering subject compression and soft background falloff; `f/8–f/11` when background detail must stay sharp.
- **Directional light:** Specify source, direction, softness, and color temperature (`"soft overcast north window light from the left"`, `"low late-afternoon sun raking from behind-right, catching dust motes"`, `"diffused overhead studio softbox"`).
- **Surface and film character:** Name tactile materials (`"oiled walnut"`, `"unbleached linen"`, `"matte stoneware"`) and subtle analog texture (`"subtle natural 35mm film grain"`) rather than `"ultra detailed"`.

## Hero banners and overlay-safe framing

When a still image sits behind HTML headlines, captions, or UI cards:

1. **Match the container ratio in settings.** Set `16:9` for desktop hero banners, tall vertical (`9 by 16`) for phone stories, `4:5` or `1:1` for social cards in tool config, not prose.
2. **Place the subject off-center.** Push the main subject to the opposite third and reserve a calm, low-contrast zone where text will sit (`"leaving quiet, softly out-of-focus warm plaster wall across the right third"`).
3. **Keep the overlay zone clean and test it.** Explicitly describe `"blank unadorned wall free of any signage, posters, or bright specular highlights"` in the text-overlay region (and put `text, logos, watermarks` in the negative-prompt field only if your generator supports one). Before shipping, preview the image with your real headline or caption box overlaid to confirm contrast and clearance.

## Video-ready anchor keyframes

When generating stills that will feed an image-to-video (I2V) generator or multi-shot sequence:

- **Match the downstream video aspect ratio.** Generate every anchor frame at the exact target video ratio (widescreen `16:9` or tall vertical `9 by 16`) so video models do not crop or warp edges.
- **Leave headroom, push-in margin, and caption clearance.** Avoid tight crops at frame borders; leave extra margin around the subject if a downstream dolly/push-in will tighten the frame, leave clear space in the direction a subject will turn or pour, and keep the caption band quiet and free of focal detail even after slight zoom.
- **Split the verbatim anchor into world vs. cast/prop blocks.** Write one 25–40 word **world anchor** (setting layout, light direction and color temperature, palette, and lens/film look) and copy it verbatim into *every* shot in the sequence. Write a separate **character and hero-prop anchor** (exact wardrobe, hair, tools, and vessel/material details) and copy it verbatim into every shot where the character or hero prop appears—omitting the person cleanly from prop-only detail frames so the generator does not squeeze them back in. Pass the approved establishing still as a reference image for subsequent angles.
- **Describe visual state, not video movement.** Write the crisp starting pose and physical moment (`"mid-pour with steam rising gently"`), never video camera verbs (`"camera dollies in"`, `"slow pan left"`), which confuse still generators.
