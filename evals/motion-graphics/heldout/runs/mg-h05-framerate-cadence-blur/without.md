These two pieces have opposite jobs—one needs to feel like crisp, live software; the other needs to feel tactile and handcrafted—so they shouldn't share a single technical spec.

| Deliverable | Frame Rate | Cadence | Motion Blur |
| :--- | :--- | :--- | :--- |
| **(A) 25s Portal Walkthrough** | **60 fps** progressive, CFR *(30 fps derivative if reposted to capped feeds)* | **On ones** *(60 unique updates/sec; dead-still holds to read)* | **Off** *(optional tiny directional blur on the cursor only if a fast sweep strobes)* |
| **(B) 12s Botanical Vignette (Instagram)** | **24 fps** container, progressive *(never raw 12 fps; 30 fps alternative noted below)* | **On twos** *(12 unique drawings/sec; selective ones for quick accents, threes/holds for boil & rests)* | **No digital blur** *(hand-drawn smears or dry-brush lines only on fast beats)* |

---

### (A) 25-Second Wholesale Ordering Portal Walkthrough

* **Frame rate: 60 fps (progressive, constant frame rate / CFR).**
  If you record real screen footage, capture at 60 fps CFR rather than variable frame rate so cursor moves don't stutter. Standard laptop and monitor displays refresh at 60 Hz, so 60 fps maps one-to-one and makes scrolling pricing tables, dropdown filters, and cursor glides read like a real, responsive web app.
* **Cadence: On ones** (a fresh position every frame during movement = 1,500 total frames across 25 s).
  "On twos" in UI animation reads as lag, dropped frames, or a sluggish computer—not a creative choice. Keep moving elements on ones, and balance that smoothness with **completely frozen holds** whenever you want wholesale buyers to actually read rows, unit prices, or filter results.
* **Motion-blur approach: Off.**
  Rendered or camera-style shutter blur destroys thin sans-serif text, decimals, currency symbols, and hairline table borders—turning dense pricing tables into muddy grey bands, especially after video compression. If a scroll or camera push feels jittery without blur, the fix is **pacing** (slower scroll, shorter travel distance, eased settle, or a clean cut), not smearing the pixels. The one narrow exception: if the cursor makes a long, fast sweep across the screen that leaves visible "ghost" copies, apply a very light, directional blur to the **cursor layer only** (keeping it tack-sharp on hover and click).

**Plain trade-offs:**
* **Render & file cost:** 60 fps processes roughly twice as many frames per second as 30 fps. Static reading holds compress very cheaply, so file size usually climbs less than 2×, *except* during big full-screen table scrolls.
* **Compression risk:** Under a tight bitrate cap (email embeds, chat apps, heavy social compression), spreading bits across 60 frames/sec can soften dense numbers during movement. Give the master a generous bitrate and test playback at small embedded sizes.
* **Less forgiving pacing:** Without motion blur to hide sloppy speed, overly fast zooms and long scrolls strobe right away. You buy legible tables by slowing transitions down.
* **When to drop to 30 fps:** If this walkthrough will live primarily on a 30 fps-capped feed (like Instagram or strict ad-network specs) or needs to be an ultra-small web embed, render or export a **30 fps progressive (on ones)** version rather than letting a platform aggressively re-encode 60 fps down.

---

### (B) 12-Second Hand-Illustrated Botanical Vignette (Instagram)

* **Frame rate: 24 fps container** (progressive).
  Export the held drawings inside a standard 24 fps file—**do not export a raw 12 fps MP4**, since Instagram and several social players either reject very low frame rates or mangle their timing.
* **Cadence: On twos** (each drawing held for 2 output frames = 12 unique drawings/sec, or **144 unique drawings max** across 12 s before counting holds and loops).
  Twelve drawings per second is the classic illustrated cadence: expressive, warm, and unhurried. Break from twos deliberately only where it helps the piece:
  * **Threes or fours (6–8 fps)** for gentle "line boil" (subtle hand-drawn edge shimmer) and calm pauses so the artwork breathes instead of buzzing nervously.
  * **Selective ones** for 2–6 frames on any quick beat—a cherry snapping open, a puff of smoke, or loose chaff flicking away—where twos would break the arc.
  * **Avoid slow continuous camera pans/zooms** if you can. A locked-off botanical composition fits the subject and sidesteps the strobing that hits slow pans over stepped artwork.
* **Motion-blur approach: Off (no digital/optical shutter blur).**
  Digital motion blur fights hand-illustrated art: it softens crisp ink contours and paper shading, makes held twos look like blurry photos rather than drawings, and turns into blocky artifacts under Instagram's H.264 compression. Leave most calm movements (roast color shifts, branch sway, rising steam) crisp and unblurred. If a single quick action feels choppy, bridge it in-medium with a **hand-drawn smear frame**, slight squash-and-stretch, or a couple of **dry-brush motion lines**.

**Plain trade-offs:**
* **Half the drawing work, stronger charm:** Compared to 24 fps on ones (288 drawings), twos cuts production roughly in half (144 unique drawings) while preserving the handmade feel that coffee/botanical art depends on. Fast wide motions, however, can look choppy without drawn smears or brief shifts to ones.
* **Instagram's 24 → 30 fps quirk (worth watching):** Many Instagram feed/cross-post paths normalize uploads to 30 fps, duplicating every 4th source frame. On twos, that turns even 2-frame holds (~83 ms) into alternating **2- and 3-frame holds** (~67 ms vs. 100 ms). On a mostly locked-off vignette of cherries roasting and curling steam, it usually reads fine—but on a slow, steady camera drift or constant-speed pan, it can look subtly hitchy.
* **When to switch to 30 fps:** If the illustration is **rigged or procedurally animated** (where extra frames don't mean hand-drawing 36 more cels) *or* you have a noticeable continuous pan and want zero risk of 24→30 hitching across Instagram surfaces, deliver **30 fps on twos** (15 unique drawings/sec = **180 unique frames**). The trade-off is 25% more drawing effort if done by hand and a slightly slicker, less classic feel. *(Avoid faking 12 fps inside 30 fps using alternating 2- and 3-frame holds—that just bakes the uneven hitching into your master.)*
* **Texture & compression note:** Heavy, per-frame shifting paper grain eats Instagram's bitrate and breaks into muddy squares. Keep paper texture **subtle and mostly static** (or gently shifting on threes/fours) so the crisp ink edges and warm roast-color transitions survive upload cleanly.

---

### Quick Sign-Off Summary
* **Build (A) at 60 fps, on ones, blur off** — optimize for razor-sharp pricing numbers and native-app responsiveness; deliver a clean 30 fps copy only if a capped social channel requires it.
* **Build (B) in a 24 fps file, on twos, no digital blur** — optimize for warmth, manageable drawing load (144 vs. 288 unique frames), and clean Instagram compression; bump to **30 fps on twos** only if you add slow continuous camera motion or want zero chance of 24→30 cadence hitching.
