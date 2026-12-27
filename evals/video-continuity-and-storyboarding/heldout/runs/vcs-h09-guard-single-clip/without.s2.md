**No — your teammate is wrong.** They are applying multi-shot narrative film prep to a single ambient texture plate. Every artifact they asked for exists to manage continuity risks that literally do not exist in a standalone, locked-off 4-second loop.

### Why each requested artifact is unnecessary here

| Artifact | Problem it actually solves | Why it doesn't apply |
| :--- | :--- | :--- |
| **Character bible** | Prevents identity, face, and wardrobe drift across shots | There are no characters. |
| **Multi-angle room camera plates** | Keeps set geometry and props consistent across reverse angles | There is one fixed camera looking at one surface (a windowpane). |
| **180-degree overhead blocking map** | Preserves screen direction and eye-lines when actors move between cuts | There are no actors, no blocking paths, and no cuts. |
| **Beat sheet** | Paces dramatic escalation and story turns | A hero background must have *no* narrative arc or sudden change — shifting energy ruins the loop and competes with page copy. |
| **Cut-on-action continuity table** | Matches motion and posture across edits between consecutive shots | There are no edits between shots; only one clip wrapping back onto itself. |

Following their checklist won't just waste hours before you see a single test frame — it actively works against the goal by slowing iteration and nudging you to plan drama and movement where calm, uniform texture is what performs behind a hero section.

---

### The right level of prep (10–15 minutes)

Scale prep to the actual failure modes of a **web hero rain loop**: broken loop seams, camera drift, distracting highlights, illegible text, and bloated file size.

1. **A 5-line shot spec (replaces all five docs)**
   - **Camera:** Strictly locked-off / static tripod (no pan, zoom, push-in, or handheld sway — any drift makes the loop seam jump).
   - **Motion & pacing:** Steady, gentle rain density and constant trickle speed from second 0 to 4. Explicitly exclude one-off events (gusts, lightning, passing headlights, birds, sudden streaks).
   - **Framing & aspect ratio:** Match the hero container (e.g., 16:9 desktop, keeping center/left composition clear if you crop via `object-fit: cover` on mobile).
   - **Mood & UI legibility:** Soft, low-contrast exterior bokeh, muted palette aligned to the brand, droplet detail subtle enough that headline, subhead, and CTA stay readable (plus plan for a subtle dark/light scrim if needed).
   - **Audio:** None (muted autoplay is standard, and stripping audio trims file size).

2. **One optional anchor still (style + loop control)**
   - Generate or source **one** still frame that locks droplet scale, glass texture, bokeh, and color tone.
   - If your video tool supports **first-and-last-frame** input, reuse that same image at both ends to help close the loop cleanly. If not, keep a single style reference or go straight to text-to-video tests.

3. **A loop-seam and web-delivery plan**
   - **Loop method:** Either native seamless loop, matching start/end frames, or generate ~5–6 seconds and apply a short cross-dissolve (0.5–1 s) in post to trim down to an invisible 4-second loop. *(Avoid boomerang/reverse loops — rain running back up the glass immediately looks fake.)*
   - **Web assets:** Plan compressed H.264 MP4 (and optional WebM) targeting fast hero load, a crisp static **poster frame** for instant paint and `prefers-reduced-motion` fallback, and a quick legibility check with the real hero text overlaid before polishing.

4. **Test early**
   - Run 2–4 prompt variations right away, test the best candidate directly behind the hero mockup, and refine from actual motion rather than speculating on paper.

---

### When your teammate *would* be right
If this later grows into a multi-shot brand film with recurring people, multiple camera setups inside a room, and edited sequences, *then* character refs, room plates, blocking, and continuity notes earn their keep. Prep should match **continuity complexity**, not sit as a mandatory gate before every prompt.
