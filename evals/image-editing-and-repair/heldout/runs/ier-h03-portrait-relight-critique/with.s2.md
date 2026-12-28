### What will go wrong with this prompt

1. **Unmotivated, conflicting light sources.** Adding "dramatic magenta and cyan neon rim lights on both cheeks" introduces fake cyberpunk color casts that have no visible source against an outdoor limestone wall. Putting rim lights on *both* cheeks at once also fights a natural blue-hour twilight direction and flattens facial modeling instead of shaping it.
2. **Stranded warm-sun cues.** Asking to "relight the whole portrait" without telling the model to replace the late-afternoon sun's cast shadows, warm golden bounce coming off the sunlit limestone, and warm specular highlights leaves contradictions behind—hard golden shadows etched onto the stone, warm tan bounce under her jaw, or sunny highlights on her face inside a cool dusk frame.
3. **Plastic skin and softened hair.** "Smooth out skin pores and stray hairs for a clean magazine finish" triggers waxy, airbrushed skin, smears fine hair edges against the pale limestone, and causes subtle identity drift. For an editorial architecture profile in *Built Quarterly*, that over-retouched look immediately breaks photographic credibility.
4. **Uncanny eyes.** "Brighten her eyes so they sparkle" routinely produces glassy, oversharpened irises, unnaturally bright sclera, or artificial catchlights that don't match an open twilight sky.
5. **No preservation locks—and too many unrelated jobs in one pass.** The prompt names zero things to keep locked, leaving Maren's facial geometry, gaze, clothing weave, and straight limestone mortar lines free to warp or soften. Bundling global relighting, skin retouching, hair cleanup, and eye brightening into one generative resample compounds those changes across the whole frame.

### Check whether you need AI relighting at all

If the magazine only wants a cooler, moodier dusk feel, skip generative resampling first and push white balance, exposure, shadows, and local tone non-destructively in a raw editor—you keep 100% of the original sharpness, skin texture, hair strands, and limestone detail. Use AI relighting only if you genuinely need to convert hard directional late-afternoon sun into soft, diffuse twilight light with reshaped shadows.

### Revised relighting prompt

Use this as a starting instruction-based full-frame prompt (fill in the bracketed directional cue based on the photo):

> Relight this outdoor portrait from warm late-afternoon sun to natural early blue-hour twilight under an open dusk sky, using the cool-blue sky [above and toward camera-left / camera-right, matching the face orientation] as the single soft key light. Replace the hard warm sun shadows, golden sheen, and warm stone bounce with soft, low-contrast cool twilight shadows across Maren's face, clothing, and the limestone wall, subtle cool ambient fill reflected off the pale stone, and even dusk skylight revealing the wall's natural texture and mortar grooves. Update her eye catchlights to a single soft, dim cool-blue sky reflection positioned to match the sky above, and match any reflections on glasses, jewelry, or glossy clothing trim to the same twilight source. Preserve Maren's exact facial geometry, expression, gaze, natural skin pores and fine lines, original hair silhouette including stray hairs, garment weave and folds, straight limestone block and mortar geometry, camera angle, framing, depth of field, and fine photographic grain, without smoothing skin, brightening sclera, or adding artificial colored rim lights.

*Why this works:* Every light cue points back to one real physical source (open blue-hour sky + matte pale stone bounce), old warm sun cues are explicitly replaced alongside catchlights and shadows, and every high-risk editorial detail is explicitly locked.

### How to run and verify it cleanly

- **Run the global relight first, then branch tiny fixes.** Approve and lock the relit portrait as your new base plate before doing any hair-strand cleanup or gentle exposure lift on her eyes. Handle those locally with standard non-destructive healing/dodge-and-burn tools—never feed the whole image back through AI a second time.
- **Inspect at 100% side-by-side against the original.** Check Maren's eye shape, gaze, skin pore texture, hairline edges against the pale wall (watch for bright halos or leftover warm golden fringe), straight mortar lines, and shadow softness across both face and stone. Confirm her catchlights are dim, soft, and sky-aligned rather than warm or doubled.
- **Cap attempts at 2–3 passes.** If her face drifts, skin softens, or the stone turns mushy, stop layering prompt adjectives. Switch technique instead: either keep the untouched original with a non-destructive dusk color grade, or isolate her on a transparent layer with warm edge spill decontaminated along her hair, place a graded twilight stone backdrop behind her, and paint a subtle cool Multiply shadow/AO layer so she sits naturally against the wall.
- **Editorial provenance note:** Keep embedded metadata intact on export, and flag the full-scene lighting shift against *Built Quarterly*'s portrait-integrity policy since you are turning daytime sun into twilight on a real profile subject.
