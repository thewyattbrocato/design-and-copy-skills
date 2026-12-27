Don’t pick one format for everything—and don’t assume the three spots map 1-to-1 to the three formats. Match the format to **user intent, copy-paste needs, and UI churn**.

### Recommendation Summary

| Placement | Primary Format | Optional Companion | Suggested Owner |
| --- | --- | --- | --- |
| **1. Product feature page** (drag-and-drop snapping) | **Short looping clip** (silent) | Short adjacent caption/headline (also serves as the text alternative) | Marketing |
| **2. Troubleshooting page** (expired OAuth refresh token) | **Written guide** | None needed | Docs / Support Engineering |
| **3. Initial 15-min multi-cloud IAM role setup** | **Written guide** | Short **narrated walkthrough** (~3–5 min) for architecture/trust-flow orientation only | Docs + Security Engineering *(Marketing/Enablement if optional video is built)* |

---

### Why Each Format Fits

#### 1. Top of product feature page → **Short looping clip**
* **Spatial behavior is faster to see than read.** Drag momentum, snap lines, and conflict feedback register in ~4–8 seconds visually; explaining the same motion in prose slows down scanning visitors.
* **No sound required.** Visitors on marketing pages are browsing, not settling in for audio—silent looping avoids surprise noise and eliminates speech-caption overhead.
* **Low churn risk for high payoff.** Highlighting one signature interaction justifies lightweight animation upkeep when the calendar UI changes.

#### 2. Troubleshooting page (expired OAuth refresh token) → **Written guide**
* **Users are mid-incident and scanning for answers.** They arrive from a search engine pasting an exact error string (`invalid_grant`, token expiry message, HTTP 400). Video is unsearchable by Ctrl+F, slow to scrub, and irritating when debugging.
* **Precision and copy-paste are mandatory.** Developers need exact commands, token endpoints, expiry checks, scopes, and code snippets—never paused video frames to retype from.
* **Easy to update safely.** When an SDK method, error code, or rotation rule changes, updating a paragraph takes minutes; re-recording a video invites stale instructions that erode trust.

#### 3. Initial 15-minute multi-cloud IAM role setup → **Written guide** *(primary)* + **optional narrated walkthrough** *(orientation only)*
* **Resist making a 15-minute narrated walkthrough the primary guide.** Security admins executing IAM setup across multiple clouds (e.g., AWS, GCP, Azure) need copy-pasteable trust policies, JSON/Terraform/CLI blocks, exact least-privilege permissions, placeholders for account IDs/ARNs, and cloud-specific branches. They also bookmark steps and cite written docs during internal security/change reviews. Forcing them to scrub, pause, and retype from a 15-minute video is slow and error-prone.
* **Multi-cloud console churn breaks videos fast.** Cloud providers rename buttons and rearrange IAM screens constantly. A written guide can be patched per-cloud in minutes; a single multi-cloud video becomes outdated whenever *any* provider moves a menu.
* **Where a narrated walkthrough *does* earn its keep:** If your teams want video here, limit it to a **short companion walkthrough (3–5 minutes)** focused on the conceptual mental model—how cross-account trust, federation, and permissions fit together—plus one end-to-end landmark tour, *linked from* the written guide rather than replacing it. Keep exact policy JSON and copy-paste steps strictly in the written guide.

---

### Required Accessibility Deliverables Wherever Video Is Used

Target **WCAG 2.2 Level AA**. The exact deliverables depend on whether the video is **video-only** (silent loop) or **synchronized media** (narrated walkthrough).

#### A. For the Short Looping Clip (Spot 1 — Prerecorded, Video-Only, Silent)
Use HTML5 **`<video>` (MP4/WebM), not an animated GIF**—GIFs can’t be natively paused by users, balloon file sizes, and blur UI text.

* **Text alternative (WCAG 1.2.1, Level A):** Provide a concise written description presenting the same information shown in the clip (e.g., visible adjacent feature copy or a `<figcaption>` / `aria-describedby` explaining how dragging a shift into a conflict triggers the snap behavior and updates the schedule). *Note: Because there is no audio track carrying information, you do **not** need speech captions or an audio description track.*
* **Visible Pause/Stop control (WCAG 2.2.2, Level A):** Any auto-playing loop lasting **more than 5 seconds** shown alongside other content must have a persistent, keyboard-operable Play/Pause button (not hover-only). Put the button outside any `aria-hidden="true"` wrapper on the video element itself, with clear focus styling (**2.4.7 AA**) and dynamic accessible label/state (**4.1.2 A**).
* **Reduced-motion handling (`prefers-reduced-motion` / aligns with 2.3.3 AAA):** When the user enables reduced motion, suppress autoplay and display a crisp static **poster frame** showing the key conflict/snap state, with a Play button so users can opt in.
* **Contrast & non-color cues (1.4.3 AA, 1.4.11 AA, 1.4.1 A):** Ensure UI labels/tooltips shown inside the clip and overlay Play/Pause controls meet contrast ratios (4.5:1 text; 3:1 large text/controls). Indicate conflicting vs. valid shifts with icons, labels, or border styles—not red/green alone.
* **Flash safety (2.3.1 A):** Confirm shift highlights or snapping animations never flash more than 3 times in any 1-second period.

*(If you ever add meaningful sound effects or narration to Spot 1, it stops being video-only and requires the full set of deliverables below.)*

#### B. For the Narrated Walkthrough (Spot 3 companion, or any narrated video — Prerecorded, Synchronized Media)
* **Human-reviewed closed captions (WCAG 1.2.2, Level A):** Ship a time-synced **WebVTT (`.vtt`)** caption file loaded via `<track kind="captions">` (toggleable, rather than burned-in only). Include all spoken words plus meaningful non-speech cues (e.g., warning chimes, speaker labels). Manually QA technical identifiers—auto-captions routinely mangle terms like `IAM`, `OIDC`, `ARN`, `sts:AssumeRole`, `Entra ID`, and JSON flags.
* **Audio description / integrated description (WCAG 1.2.3 Level A & 1.2.5 Level AA):**
  * **1.2.3 (A)** allows either audio description *or* a text alternative, **but 1.2.5 (AA) requires audio description for visual information not conveyed by the audio.**
  * **Lowest-effort way to satisfy 1.2.5 (AA):** Script **self-describing (integrated) narration** that explicitly reads every menu path, button name, toggle state, field value, and visual outcome (e.g., *"Open IAM → Roles → Trust relationships and click Edit trust policy"* instead of *"click here and paste this"*). If critical on-screen details remain unspoken (e.g., silent warning banners or highlighted diffs), deliver a separate **audio description track**.
* **Full descriptive transcript (1.2.3 A, 1.2.8 AAA, major usability win):** Place a full text transcript on the page (directly below or inside an expandable `<details>` section) combining verbatim narration with bracketed descriptions of key visual actions and links to the exact copy-paste blocks in the written guide.
* **Accessible player controls & no audio autoplay (1.4.2 A, 2.1.1 A, 2.1.2 A, 2.4.7 AA, 2.5.8 AA, 4.1.2 A):**
  * Default to **click-to-play** (never autoplay with sound).
  * Ensure every control—Play/Pause, seek bar, volume/mute, CC toggle, playback speed, AD toggle (if separate), and fullscreen—is keyboard-operable with no focus traps, clear accessible labels, visible focus states, and touch targets of at least **24×24 CSS px**.
* **Chapters & visual legibility:** Add **chapter timestamps** (e.g., *Trust model overview*, *AWS*, *GCP*, *Azure*, *Verify setup*) so admins can jump straight to their cloud. Record browser screens zoomed (125–150%) with legible contrast (**1.4.3 AA / 1.4.11 AA**) and non-color state cues (**1.4.1 A**), plus a descriptive poster frame (**1.1.1 A**).

---

### One Simple Rule to End Future Debates
Require **written text to be the source of truth** whenever the reader must **search, copy-paste, branch by environment, or pass an audit**. Use **video** where motion or spatial flow does real work—and don’t ship any video until its text alternative, controls, and (if narrated) human-checked captions and transcript are ready alongside it.
