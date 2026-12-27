**No—your teammate is over-building for the job.** Full multi-shot continuity scaffolding exists because generative video models have no memory between separate calls. A single standalone 4-second looping clip has no separate calls to reconcile and no edits to match, so those five artifacts would add prep overhead without preventing any real failure mode.

### Why each requested deliverable doesn't apply

- **Character bible:** There is no recurring person, outfit, or identity to keep consistent across shots.
- **Multi-angle room camera plates:** There is one fixed view of a windowpane—no other room angles to align across calls or sessions.
- **180-degree overhead blocking map:** There are no subjects moving through space, no eyelines, and no cuts that could flip screen direction.
- **Beat sheet:** A gentle rain texture is one continuous ambient state, not a sequence of story beats.
- **Cut-on-action continuity table:** There are zero cuts. The only boundary that matters is frame `end -> start` inside the loop itself.

### The right level of prep (a few lines, not a production bible)

Lock only the details that actually affect a 4-second hero background:

1. **Aspect ratio and crop:** Match the hero container (plus keep key texture away from edges if responsive CSS crops it on narrower screens).
2. **Palette and lighting cue:** One short line tying the mood, light color, and background blur to the site's visual palette (use real hex/tone anchors if the site already has them).
3. **Quiet overlay space and contrast:** Keep brightness even and contrast low behind the hero headline and CTA—no harsh reflections, bright glares, or busy droplets where text sits.
4. **Seamless loop strategy (the only real continuity problem here):**
   - Lock the camera and keep rain density/speed steady—avoid one-off events like lightning flashes, sudden gusts, passing headlights, or a single dramatic droplet crossing the frame.
   - Match the start and end states (using the same frame as start/end keyframes, or overlapping a short crossfade in your video editor). **Do not** reverse/ping-pong the clip to loop it—rain running upward breaks immediately.
5. **One low-cost test clip before finalizing:** Rain/liquid motion can occasionally morph or lose steady gravity, especially when bridging identical start/end keyframes. Run a single draft test first to check loop seam quality and text readability. If two attempts show the same drift or unnatural motion, simplify (softer focus, lighter uniform drizzle, or an editor crossfade loop) instead of blind re-rolling.

**Quick notes before running the test:** Confirm the hero container's target aspect ratio/text-safe area, and generate muted/no audio since it's a hero background. (And skip heavyweight docs unless the project later expands into two or more connected clips sharing a room, subject, or sequence.)
