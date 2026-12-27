# Editing, transparency, and text

Use this reference for targeted edits, multi-reference composites, transparent PNG cutouts, and dense text or color-locked layouts.

## Multi-reference role binding

Models accept multiple input images, but they drift when roles are implied instead of declared.

1. **Index every reference explicitly.** Name each image and assign one job: `"Place the cobalt ceramic mug from Image 1 onto the weathered oak bench from Image 2, using the overcast daylight mood of Image 3."`
2. **State the preservation contract.** List what stays fixed from the primary base image before or alongside the edit: subject identity, facial features, pose, object geometry, camera perspective, lighting softness/exposure, and shadow direction. When transferring a material from a close-up swatch, clarify that only the texture/pattern transfers—matched to the target room's scale and perspective.
3. **Keep scope tight.** Prefer one or two coherent changes per turn rather than rewriting the whole scene; use multi-turn follow-ups for minor lighting or color tweaks once geometry is locked.

## Masks and markup disambiguation

- **Crisp binary masks:** Check your tool's mask polarity before exporting: some APIs (such as OpenAI's edit endpoint) use the alpha channel (transparent = edit, opaque = preserve), while others (such as Nano Banana hard masks) use pixel brightness (white = edit, black = preserve). Keep mask boundaries crisp without soft semi-transparent feathers unless intentional blending is needed.
- **Markup overlays for crowded scenes:** When a scene has several similar objects, pair the clean original photo with a copy (or transparent overlay) marking the target object with a bold colored outline or arrow, and reference both explicitly (`"Replace only the item circled in red in the markup overlay with..."`).
- **Reasoning/complexity tier:** Lower planning tiers suit fast, localized swaps (recoloring a jacket, changing a sign); higher planning tiers help dense multi-object layouts and complex spatial splits.

## Transparent RGBA cutouts without halos

Transparent assets fail most often because the prompt fights the alpha channel:

- **Omit background-grid words.** Never write `"checkerboard"`, `"transparent grid"`, `"white background"`, or `"gray backdrop"`. Mentioning them causes the generator to paint literal squares or pale edge glow into semi-transparent border pixels.
- **Omit cast and drop shadows.** Shadows rely on semi-transparent dark or gray pixels that look muddy or haloed on dark UI surfaces. Add shadows afterward in CSS, SVG, or layout software.
- **Describe clean cutout edges.** State `"isolated subject with crisp, clean solid edges, zero background elements, zero cast shadow"` and enable transparency via the tool's parameter (`background: transparent` / `PNG` or `WebP` RGBA output).
- **Verify on opposite grounds.** Always inspect exported transparent PNGs over both a light surface and a dark navy/charcoal surface before shipping; semi-transparent edge fringes invisible on cream show up immediately on dark backgrounds.

## Dense text, color locks, and structured layouts

- **Object-bound hex colors:** Always pair each hex code with one physical material and item (`"an anodized slate housing in #334155 with a warm cream dial in #F5F1E8"`). Never append a bare list of hex codes at the end of a prompt.
- **Quoted exact strings:** Wrap literal copy in double quotes (`"OPEN"`) and specify placement, relative size, and lettering character (`"centered at the top in bold condensed sans-serif cream letters"`).
- **Text density ceiling:** Limit generated lettering to one short headline or label (1–5 words). If a poster or flyer requires dates, schedules, or fine print, generate the clean artwork with an empty header/footer zone and typeset small copy in design software.
- **Back-to-front or zoned ordering:** For 4+ focal elements, lay out planes sequentially (`Background: ... Midground: ... Foreground left: ... Foreground right: ...`) or use a compact JSON object separating `scene`, `zones`, `typography`, and `color_palette` so elements do not collide.
