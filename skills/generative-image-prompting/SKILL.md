---
name: generative-image-prompting
description: >-
  Use whenever writing, structuring, fixing or diagnosing prompts for generative still images, multi-reference
  composites, targeted image edits, transparent RGBA cutouts, or anchor keyframes for video, in any language and at any
  length - "rewrite this 8k masterpiece prompt", "my transparent sticker has gray halos", "combine these three
  reference photos", "keep the subject unchanged while swapping the background", "lock these brand hex colors and quote
  text", "frame a still with space for a page headline". Covers priority-ordered natural prose, object-bound color and
  typography, positive-state wording, preservation-first editing, alpha-edge hygiene, and video-ready keyframe framing.
  Not for hand-crafted SVG logos or brand identity systems (brand-identity), animating stills or camera motion
  (video-shot-prompting), multi-shot storyboards (video-continuity-and-storyboarding), or auditing finished renders
  (generated-media-review).
---

# Generative image prompting

Modern image models read natural scene descriptions from front to back, not tag salads. Unguided prompts pile up quality buzzwords ("8k, masterpiece"), leave hex colors floating unattached, phrase exclusions with "no" and "don't" that summon the unwanted object, overwrite untouched parts during edits, and ask for "checkerboard" or drop shadows that bake muddy fringes into transparent PNGs.

## Do not produce

- Keyword tag soup ("8k, hyperrealistic, trending, award winning, ultra detailed") in place of concrete subject, light, and lens descriptions.
- Negative-word phrasing ("no cars, don't blur, without text") where positive observable states can describe the frame instead.
- Unattached hex codes or unquoted literal text strings dropped at the end of a prompt.
- Prompts that ask for "checkerboard", "white background", or baked-in drop shadows on assets meant to export with transparent alpha.
- Multi-reference or edit prompts that omit what stays unchanged (identity, pose, lighting, camera angle).
- Over-engineered JSON schemas for quick mood-board concepts or simple single-subject stills, or rewrites of a prompt that already works cleanly.
- A raster image prompt presented as a substitute for a scalable primary company logo or 16px favicon.
- Invented brand names, slogans, props, or copy not supplied in the brief.

## When to use

- Drafting or polishing text-to-image prompts for photography, editorial illustration, product shots, posters, or concept art.
- Fixing prompts that produce waxy CGI gloss, color bleed, garbled text, crowded collisions, or unwanted background clutter.
- Writing multi-reference composites or targeted image edits where specific objects, faces, or camera geometry must hold steady.
- Setting up prompts for transparent PNG assets (stickers, isolated product cutouts) without alpha-edge halos.
- Preparing still anchor keyframes or multi-angle character/scene shots for downstream video or web hero overlays.

## When not to use

- Primary logos, wordmarks, favicons, and visual identity systems: use `brand-identity` (flat vector SVG owns scalable marks because it stays crisp at 16px, supports exact one-color/reversed geometry, and avoids authorship/ownership ambiguity; legal trademark clearance and press-accurate CMYK/Pantone print specs remain separate steps; generative stills only support rough mood exploration or campaign photography).
- Animating a still into video, camera moves, or motion pacing: video shot prompting and `video-continuity-and-storyboarding` (if available) own motion; keep video motion verbs out of still keyframe prompts.
- Auditing finished images or clips for anatomy, artifacts, or compliance: review finished media directly rather than guessing prompt causes without inspecting what happened.
- Web page layout grids, HTML/CSS styling, or UI component polish: `layout-structure` and `ui-polish-pass`.
- A prompt that already runs cleanly (clear subject order, positive framing, bound colors/text, proper aspect setting): say so plainly and leave it untouched, offering at most one minor optional check.

## Size the job first

| Ask | Approach |
| --- | --- |
| Quick mood board or loose exploration | One to three plain sentences (subject, light, mood) plus aspect ratio. Skip schemas and reference locks. |
| Single production still or hero asset | Priority-ordered prose with directional lighting, lens/medium cues, bound colors/text, and explicit negative space if overlays exist. |
| Multi-reference composite or targeted edit | Preservation contract first, numbered reference role bindings, exact edit scope, and positive background states. |
| Dense multi-element scene or graphic layout | Back-to-front or zoned spatial plan (or structured JSON only when many fixed items collide), plus tight text caps. |
| Working prompt check | Confirm what works, keep the wording intact, and offer at most one optional check. |

## Core rules

- **Lead with what matters most.** Front-load key elements—especially for sequential and token-weighted encoders like FLUX. Order the prompt: (1) shot size and camera angle, (2) primary subject and exact pose/material state, (3) setting and background, (4) directional lighting and atmosphere, (5) medium or lens/film character, (6) palette notes.
- **Replace buzzwords with physical cues.** Instead of "photorealistic, cinematic, 8k", name the real photographic choices: focal length (`35mm`, `85mm`), aperture depth (`f/2.8` shallow separation vs. `f/8` crisp deep focus), light source and angle (`cool north window light from the left`), surface texture (`matte stoneware`, `brushed steel`), and film or print medium (`natural editorial film grain`, `screenprint`).
- **Bind colors and literal text to their owners.** Attach every hex code directly to one named object (`a cobalt enamel teapot in #1B4F9C`), never as a loose palette list at the end. Enclose every requested exact string in double quotes verbatim—preserving punctuation and capitalization—with placement and lettering style (`the brass plaque reads "HARBOR" in crisp condensed serif caps`). Keep generated copy to short focal titles when possible, and render dense body copy or small dates in layout software afterward; never silently drop a requested string.
- **Describe positive visible states.** In the main prompt, replace "no", "don't", and "without" with positive observable conditions (`empty wet slate courtyard`, `sharp focus from foreground to distant rooftops`, `clean unadorned plaster surface`), because many modern models lack negative prompts or attend to the forbidden noun. Put negative exclusions (`text, watermarks, logos`) only in a separate negative-prompt field or `--no` flag when targeting an engine that supports one.
- **State preservation before edits.** In single-image edits and multi-reference merges, assign each input an explicit index and role (`use the wool coat from Image 1 and the herringbone wool swatch from Image 2`), lock everything that stays constant (`keep the person's face, posture, camera framing, exposure, and studio lighting unchanged`), and describe only the targeted change. For crowded scenes, pair crisp masks or clean + red-box markup overlays. See [editing, transparency, and text](references/editing-transparency-and-text.md).
- **Separate tool parameters from prompt prose.** Pass aspect ratio (`16:9`, `4:5`, `3:4`), output format, transparent background flags, seed, and complexity/reasoning level through API or UI settings rather than stuffing `"aspect ratio 16:9, png"` into scene prose; when the user's tool is unspecified, list those parameter settings clearly beside the prompt.
- **Protect overlays, alpha edges, and video handoffs.** When HTML headlines, UI, or captions will sit over the image, reserve an explicit quiet zone (`soft out-of-focus dark plaster wall filling the right third, completely free of signs or readable marks`) and verify the margin against any planned crop or push-in. For transparent assets and multi-angle video anchor stills, follow [keyframes and camera craft](references/keyframes-and-camera-craft.md).

## Judgment calls

- **Natural prose vs. structured JSON.** Default: natural sentences for one to three focal elements. Change to structured JSON (or numbered spatial layers) when four or more distinct objects, text blocks, and color locks collide in one frame.
- **Full prompt rewrite vs. targeted fix.** Default: rewrite keyword soup or negative-heavy prompts from scratch using priority order. Change when a prompt already follows clear order and positive framing: keep it intact and note at most one optional check.
- **Generated raster vs. vector/code.** Default: use generative prompts for photography, physical textures, editorial art, and loose concept studies. Change when the deliverable is a scalable logo, 16px favicon, UI icon, or data chart: route to flat vector SVG or code instead.

## Missing facts

If aspect ratio, medium (photo vs. illustration), or intended placement (hero overlay, isolated sticker, print poster) is omitted, state your assumption in one short line and still deliver the usable prompt. Never invent brand names, product claims, or copy strings not given in the brief.

## Output discipline

Deliver the rewritten prompt, edit plan, or diagnosis first without preamble or tool-history lectures. When critiquing a broken prompt, name the specific words or omissions causing the failure before giving the corrected prompt. Match any requested length cap strictly. Add at most two short practical notes afterward (such as the API parameter to pair with the prompt or one verification check).

## Quick checks

- No quality tag soup (`8k`, `masterpiece`, `trending`) and no unrequested props or text.
- Every hex code is attached to a named surface; every literal string is in double quotes with placement.
- Zero `"no ..."` or `"don't ..."` phrasing where a positive visual state works.
- Edits and multi-reference prompts explicitly lock what stays unchanged.
- Transparent asset prompts omit `"checkerboard"`, `"white background"`, and cast/drop shadows; test on both light and dark grounds.
- Aspect ratio and format live in tool settings, not inside the scene description.

## References

- [references/editing-transparency-and-text.md](references/editing-transparency-and-text.md): load when writing multi-reference composites, mask or markup-guided edits, transparent RGBA cutouts, or text-heavy/color-locked graphics.
- [references/keyframes-and-camera-craft.md](references/keyframes-and-camera-craft.md): load when crafting photorealistic lens/lighting setups, hero backgrounds with overlay space, or multi-angle anchor keyframes for downstream video.
