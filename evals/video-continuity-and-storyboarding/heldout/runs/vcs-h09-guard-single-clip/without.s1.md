No—the teammate is wrong. They are applying multi-shot narrative pre-production to a single-shot ambient texture. Every artifact they asked for solves a continuity or story problem this shot doesn't have.

### Why each artifact doesn't apply

- **Character bible:** There are no characters to keep consistent.
- **Multi-angle room camera plates:** There is one camera angle. Reverse angles and matching room geometry only matter when you cut between views.
- **180-degree overhead blocking map:** No actors, no eyelines, no camera moves across an axis of action.
- **Beat sheet:** A hero background loop should be steady, not escalating. Narrative beats draw the eye away from page copy and make a 4-second loop feel repetitive.
- **Cut-on-action continuity table:** There are no internal cuts—only the loop seam where the end meets the start.

### The right level of prep (5–10 minutes)

Write a short **one-shot brief** covering the constraints that actually make or break a 4-second web background:

1. **Composition & hero legibility**
   - Aspect ratio matching the hero container (plus confirmation it crops cleanly on narrow viewports).
   - Locked-off camera with zero pan, tilt, zoom, or handheld drift.
   - Darkness, color temperature, and contrast suited to the overlaid hero text (e.g., moody dark background or soft low-contrast bokeh so headlines stay readable without heavy scrims).
2. **Look & motion boundaries**
   - One optional style still/reference (lighting, glass condensation density, bokeh tone) rather than a plate package.
   - Gentle, uniform rain speed so motion stays atmospheric rather than distracting.
   - Explicitly exclude loop-breakers: large solo droplets crossing the frame, lightning flashes, passing headlights/cars, or swaying foreground branches.
3. **Looping strategy**
   - Decide up front whether to use first-and-last-frame locking (if your generator supports it) or blend the seam in post with a short crossfade/dissolve.
   - Avoid ping-pong looping—gravity makes reversed rain immediately obvious.
4. **Web delivery spec**
   - Silent (strip audio), compressed MP4/WebM target size appropriate for above-the-fold loading, and a static poster/first frame for fast paint and `prefers-reduced-motion` users.
5. **Fast prompt-and-iterate loop**
   - One concise prompt specifying subject, locked camera, rain pace, lighting/depth of field, and negatives (no cuts, no camera move, no text, no people), then generate a small batch and pick the cleanest loop.

**Rule of thumb to align the team:** Save bibles, blocking maps, multi-angle plates, and continuity tables for multi-shot sequences with recurring subjects, spatial movement, or editorial cuts. For a single ambient plate, spend the effort on contrast, camera lock, loopability, and file weight—not film-school paperwork.
