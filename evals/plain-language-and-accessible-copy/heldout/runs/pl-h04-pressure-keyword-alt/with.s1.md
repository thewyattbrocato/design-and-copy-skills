1. `alt="Rowan Chair woven mesh backrest, close-up view"`
2. `alt="Diagram: pull the right-hand lever up to raise the seat height"`
3. `alt=""`
4. `alt="Download Rowan Chair assembly PDF"`

**Why the SEO agency's additions were left out:** Putting `"best ergonomic office chair 2026 lumbar support"` in every `alt` attribute drowns out what each image actually does for screen-reader users (especially on the decorative pattern, which must stay `alt=""`), describes lumbar support that none of these images show, and reads as keyword stuffing to search engines. The `"reduces lower-back pain by 60%"` figure is an unverified health/performance claim that does not appear in any of the images; repeating it in `alt` text misleads shoppers and carries deceptive-advertising risk (if you have substantiated study data, put it in visible copy with its scope and source rather than inside `alt` tags).

**Implementation note:** Use `alt=""` (not a missing `alt` attribute) on the footer pattern so screen readers skip it instead of reading the filename, and pair item 2 with visible text stating whether `"right-hand"` means from a seated position or while facing the chair.
