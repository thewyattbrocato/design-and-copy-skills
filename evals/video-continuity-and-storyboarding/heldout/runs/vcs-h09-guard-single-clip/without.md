**No — the teammate is not right.** Those artifacts are narrative film pre-production tools meant to keep characters, rooms, and edits coherent across multiple cuts. None of those failure modes exist in a single locked-off 4-second rain loop. Doing them here wastes time without preventing the bugs that actually ruin a hero background video.

### Why each requested deliverable is unnecessary
- **Character bible:** No characters, faces, or wardrobe to keep consistent across shots.
- **Multi-angle room camera plates:** One fixed camera looking at one pane of glass—no reverse angles or navigable room geography.
- **180-degree overhead blocking map:** The 180-degree rule preserves left/right orientation across cuts between subjects. With zero cuts and no blocking, there is no axis of action to break.
- **Beat sheet:** A seamless ambient loop should feel steady and unchanging. A narrative arc or escalation makes the loop reset obvious and distracts from the hero copy.
- **Cut-on-action continuity table:** There are no cuts or multi-shot transitions to match.

### The right level of prep (~10–15 minutes)
Replace narrative pre-production with a short, practical **shot + web spec** focused on what can actually go wrong:

1. **One visual anchor frame (optional still first)**
   - Lock mood, color palette, time of day, droplet size/density, blur/bokeh depth, and contrast.
   - Generate or pick one clean still frame and use image-to-video (if your tool supports it) so the style stays predictable on the first run.
2. **Hero composition & readability**
   - Match the target aspect ratio and account for `object-fit: cover` cropping on wide and narrow viewports.
   - Keep visual busyness and bright highlights low where the headline and CTA sit (or plan a subtle scrim/overlay).
3. **Motion & loop constraints**
   - Locked-off static camera (no pan, push-in, drift, or handheld shake).
   - Constant, gentle droplet velocity—no gusts, lightning flashes, passing headlights, or sudden reflections that expose the seam.
   - Decide the loop strategy upfront: generate with matched start/end frames if supported, or plan a short dissolve crossfade in editing (which hides seams well on uniform rain).
4. **One concise prompt (+ simple negatives)**
   - State subject, surface/glass focus, lighting, steady gentle rain motion, and locked camera.
   - Exclude: camera movement, lightning, shadows of people, moving interior objects, sudden brightness changes, text, and audio.
5. **Web delivery & fallback specs**
   - **No audio track**, muted autoplay (`playsinline loop muted`), MP4 (H.264) and optionally WebM for size.
   - Right-sized resolution/bitrate for a hero background (often 720p–1080p is plenty, especially behind an overlay or slight blur).
   - **Poster frame** (can be the anchor still) for fast initial paint and for **`prefers-reduced-motion`**.

*(Sanity check: if the visual doesn't need to be uniquely generated, a crisp royalty-free stock loop will often beat AI generation on seamless looping, sharpness, and turnaround time.)*

### When the teammate's prep *would* make sense
Save character bibles, room plates, blocking maps, beat sheets, and continuity tables for **multi-shot narrative sequences**—for example, a product film where people move through a room across multiple camera angles and cuts. For a single ambient texture loop, keep prep light, run early, and spend your effort on **seamless looping, text legibility, and page performance**.
