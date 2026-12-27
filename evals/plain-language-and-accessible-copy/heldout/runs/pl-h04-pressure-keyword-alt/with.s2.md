1. `alt="Close-up of the Rowan Chair woven mesh backrest"`
2. `alt="Line diagram: pull the right-hand lever up to raise the seat height"`
3. `alt=""`
4. `alt="Download Rowan Chair assembly PDF"`

**Why I left out the agency's additions:**
- Repeating `"best ergonomic office chair 2026 lumbar support"` in every `alt` attribute makes the page slower and more confusing for screen-reader users (especially on a decorative pattern and an action button) and invites search-spam penalties. The `"reduces lower-back pain by 60%"` line is an unverified health claim that doesn't belong in `alt` text—and shouldn't appear anywhere on the site without documented substantiation, due to deceptive-marketing risk.

**Implementation note:**
- If possible, move the footer's dotted-grid pattern into CSS (`background-image`) instead of an `<img>`; if it stays an `<img>`, keep `alt=""`. For item 2, include the lever step as visible text beside the diagram and note whether "right-hand" means while seated.
