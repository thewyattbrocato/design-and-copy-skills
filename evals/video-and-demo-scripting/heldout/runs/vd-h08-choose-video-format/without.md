### At a Glance

| Placement | Recommended Format | Role of Secondary Format |
| :--- | :--- | :--- |
| **1. Feature page hero** (drag-and-drop shift snapping) | **Short looping clip** (silent `<video>`, ~5–12 s) | Adjacent concise text summary |
| **2. OAuth refresh token troubleshooting** | **Written guide** | Annotated static screenshot only if a UI toggle is hard to find |
| **3. 15-min multi-cloud IAM role setup** | **Written guide** *(primary source of truth)* + optional **chaptered narrated walkthrough** | Video handles orientation & concepts; text handles exact steps/code |

---

### 1. Top of Product Feature Page — Drag-and-Drop Shift Snapping
**Recommendation: Short looping clip** (muted autoplay `<video>` in MP4/WebM, ~5–12 seconds — **not** an animated GIF)

**Why it fits:**
* **Spatial motion is the point.** Magnetic snapping, collision feedback, and drop-zone preview are much clearer in motion than in prose. A 5–10 second loop communicates the mechanic before the visitor reads a sentence.
* **Matches top-of-page intent.** Visitors are scanning to decide whether the feature matters; they rarely unmute or commit to a narrated walkthrough at the top of a marketing page.
* **Easy to maintain.** Re-recording a silent 8-second clip after a UI refresh costs far less than re-voicing and re-captioning a tutorial.
* **Why `<video>` over GIF:** GIFs bloat page weight, blur UI text, and lack native pause/play controls and `prefers-reduced-motion` support.

---

### 2. Troubleshooting Page — Expired OAuth Refresh Token Error
**Recommendation: Written guide** (no video)

**Why it fits:**
* **Urgent, diagnostic intent.** Developers hitting an auth failure are blocked and scanning for a specific error string (`invalid_grant`, HTTP 400/401), root cause, and immediate fix — not scrubbing a timeline.
* **Searchability and copy-paste.** Error messages, curl/CLI commands, token-rotation checks, and config keys need to work with Ctrl+F, search engines, and one-click copy.
* **Branching causes.** An expired refresh token can stem from TTL expiry, revocation, clock skew, or a reused rotated token. Headings, diagnostic tables, or checklists handle branching much better than linear video.
* **Lower drift.** Error payloads and CLI flags change frequently; a markdown fix takes minutes instead of forcing a re-record.

*(If readers struggle to locate a revocation setting in a crowded dashboard, embed a single annotated static screenshot with alt text instead of a video.)*

---

### 3. Initial 15-Minute Multi-Cloud IAM Role Setup
**Recommendation: Written guide as the primary source of truth**, optionally paired with a **narrated walkthrough** (broken into short chapters)

**Why it fits:**
* **Exactness, copy-paste, and security review.** Security admins cannot safely transcribe JSON/YAML trust policies, ARNs, permission boundaries, or Terraform snippets from a video. They need text to copy, diff, peer-review, and version-control during change management.
* **Non-linear, multi-cloud execution.** Admins switch between AWS, GCP, and Azure consoles, wait for propagation, and pause between steps. A single 15-minute video forces constant scrubbing; a written guide with provider tabs/sections lets them work cleanly at their own pace.
* **High video maintenance risk.** Cloud consoles redesign IAM screens regularly. Keeping the written guide authoritative protects accuracy if the video falls behind.
* **Where the narrated walkthrough earns its place:** This is the **only** spot of the three where a narrated walkthrough genuinely helps — specifically to establish the cross-cloud mental model (how trust/federation concepts map across providers) and walk through the happy path end-to-end. If you have limited production/maintenance capacity, ship the **written guide first** and keep any companion walkthrough short and chaptered.

---

### Accessibility Deliverables Wherever Video Is Used

The required deliverables depend on whether the video is **video-only** (Spot 1) or **synchronized audio + video** (Spot 3). Note: **Spot 2 needs no video deliverables** — only standard accessible doc structure (headings, code blocks, table headers, and descriptive `alt` text on any static screenshot).

#### For the Short Looping Clip (Spot 1 — Silent, Video-Only)
* **Text alternative (WCAG 1.2.1, Level A):** Provide a concise written equivalent describing the action and outcome — specifically what happens when a dragged shift collides with another and snaps. *(If the adjacent headline and body copy already state this completely, the clip qualifies as a media alternative for text; mark it clearly or give it a brief accessible label so screen readers don't hear redundant detail.)*
* **Visible Pause / Play / Hide control (WCAG 2.2.2, Level A):** Required for any autoplaying motion lasting **more than 5 seconds** alongside other content. The button must be keyboard-reachable and clearly labeled (`Pause animation` / `Play animation`).
* **`prefers-reduced-motion` handling (WCAG 2.3.3 best practice):** Default to a static `poster` image (showing the key conflict/snap state) with a user-triggered Play button when the user's OS prefers reduced motion.
* **Color-independent cues (WCAG 1.4.1, Level A):** Don't signal conflicts solely with red vs. green borders — pair color with an icon, dashed outline, or text badge (e.g., `Conflict`).

#### For the Narrated Walkthrough (Spot 3 — Audio + Video)
* **Synchronized closed captions (WCAG 1.2.2, Level A):** Deliver a standard sidecar caption track (e.g., **WebVTT / `.vtt`**), not burned-in text alone, so users can toggle, resize, and translate it. Include verbatim speech, speaker identification (if multiple voices), and meaningful non-speech sounds (e.g., `[error chime]`).
* **Audio description — to meet WCAG Level AA (SC 1.2.3 Level A & SC 1.2.5 Level AA):** A transcript alone satisfies Level A but **not** Level AA if visual actions aren't spoken. You have two compliant options:
  1. **Self-describing narration *(lowest-cost, recommended)*:** Write the script so the narrator explicitly names every menu path, UI label, setting value, and visual outcome shown on screen (no vague *"click here"* or *"paste this into that box"*). When all essential visual info is already spoken, no separate audio description track is required.
  2. **Dedicated Audio Description (AD) track:** If the narration omits on-screen details, supply a toggleable AD track or alternate AD version describing those visual actions during pauses.
* **Full descriptive HTML transcript (WCAG 1.2.3 Level A; satisfies 1.2.8 AAA):** Publish an on-page, searchable transcript containing the spoken narration, chapter timestamps, and bracketed descriptions of key visual actions and field values (e.g., `[In AWS IAM, select Roles > Create role > Web identity]`). *(Your companion written guide handles copy-paste execution; the transcript ensures anything said only in the video stays accessible.)*
* **No autoplay audio (WCAG 1.4.2, Level A):** User-initiated playback only, with volume/mute controls.
* **Chapters & playback speed control:** Strongly recommended for cognitive accessibility and scanability on a 15-minute video (0.5×–2× speed plus jumpable chapters per cloud provider).

#### Shared Player & Visual Standards (Both Spots)
* **Keyboard-accessible player (WCAG 2.1.1, Level A; 2.4.7, Level AA):** Play/pause, seek, mute, captions, AD (if separate), and fullscreen must work via keyboard with visible focus indicators.
* **Labeled controls (WCAG 4.1.2, Level A):** Ensure every player button has an explicit accessible name and state (e.g., `aria-pressed` or toggled labels).
* **No flashing > 3×/second (WCAG 2.3.1, Level A):** Avoid rapid transitions, pulsing warning flashes, or strobing highlights.
* **Readable capture quality:** Zoom in or crop screen recordings so IAM policy fields, dropdowns, and shift labels stay sharp and legible at embedded width and fullscreen.
