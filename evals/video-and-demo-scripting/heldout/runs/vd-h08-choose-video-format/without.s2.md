Neither team wins globally—each format solves a different cognitive and operational job. Notably, resist forcing a neat 1-to-1 split where the 15-minute IAM setup becomes video-only.

### Quick Recommendation

| Spot | Recommended format | Primary owner | Video used? |
| --- | --- | --- | --- |
| **1. Feature page hero** (drag-and-drop shift snapping) | **Short looping clip** (silent `<video>`, ~5–12 s) | Marketing + Design | Yes (video-only) |
| **2. OAuth refresh token error** (troubleshooting) | **Written guide** | Documentation + Eng | No |
| **3. 15-min multi-cloud IAM setup** (security admins) | **Written guide (primary)** + **optional short narrated walkthrough** (conceptual/orientation companion) | Documentation + Security Eng | Optional (synchronized media) |

---

### Why Each Format Fits (and Why the Alternatives Lose)

#### 1. Product feature page hero → **Short looping clip**
- **Best for spatial/kinetic behavior:** "Dragging a shift and watching conflicting shifts snap into place" is a motion concept. A 5–12 second silent loop communicates the rule in two seconds; prose describing collision logic takes longer to read than the feature takes to demonstrate.
- **Matches visitor state:** Feature-page scanners are typically on mute and deciding whether the product is relevant before reading details.
- **Why not a narrated walkthrough:** Unwanted audio/friction at the top of a marketing page, slower to digest, and expensive to re-record when UI styling shifts.
- **Why not text alone:** Text can't convey micro-interaction timing, conflict highlights, or snap behavior at a glance (though short adjacent text still belongs beside it—see accessibility below).
- **Format note:** Ship HTML5 `<video>` (MP4/WebM), **not** an animated GIF. GIFs bloat page weight, blur UI text, and lack native pause/keyboard controls.

#### 2. Expired OAuth refresh token error → **Written guide**
- **Requires copy-paste and exact strings:** Developers need exact error codes, token scopes, cURL/CLI commands, SDK snippets, and config keys they can copy verbatim and verify against logs. You cannot copy or diff text inside a video frame.
- **Urgent, non-linear scanning:** Someone blocked by an auth failure wants `Cmd+F` and instant branching ("expired vs. revoked vs. clock skew vs. rotated token"), not a timeline to scrub through.
- **High change rate & discoverability:** Endpoints, payload fields, and TTL defaults change frequently. A Markdown edit takes minutes and cleanly tracks in version control; video rots silently. Written guides also rank for exact error strings in site search and search engines.
- **Why not any video:** Even a short clip slows down debugging and breaks searchability without adding spatial insight.

#### 3. Initial 15-minute multi-cloud IAM role setup → **Written guide (primary) + optional narrated walkthrough (companion)**
- **Why the written guide must be primary:**
  - Security admins will **not** pause a 15-minute video to transcribe least-privilege JSON/YAML policies, trust relationships, ARNs, external IDs, or Terraform/CLI commands.
  - Setup is audited before execution: admins review exact permissions for compliance, work asynchronously across clouds (sometimes waiting on another team's approval), and run checks step by step.
  - Cloud consoles (AWS, GCP, Azure) reorganize blades constantly; video consoles age fast and create trust risk if a video diverges from the real policy.
- **Where a narrated walkthrough *does* earn its keep:** Build a **short, optional companion walkthrough** (e.g., 3–6 minutes, chaptered) focused on the *mental model* (cross-account trust flow, what each cloud credential maps to, and the trickiest nested console screens)—**not** as a 15-minute click-by-click replacement. It helps evaluators understand the security model and gives admins orientation before executing the written runbook. If resources are tight, skip the video and invest in annotated screenshots inside the written guide.

---

### Accessibility Deliverables Wherever Video Is Used

*Reference baseline: WCAG 2.1 / 2.2 Levels A & AA.*

#### A. For the Short Looping Clip (Spot #1 — Prerecorded Video-Only)
Even if the loop itself is under 5 seconds, repeating it indefinitely pushes total motion past 5 seconds, triggering full motion controls.

- **Text alternative for equivalent meaning (WCAG 1.2.1, Level A; 1.1.1, Level A):** Provide a concise, plain-language description of what the clip demonstrates—ideally visible adjacent copy (e.g., *"Dragging an overlapping shift snaps conflicting shifts into the next open slot and highlights the change."*) or a short accessible description via `aria-describedby` / `aria-label` so screen-reader and reduced-motion users get the same information. Do **not** label it generically (`"Product demo"`).
- **Visible Pause/Play control (WCAG 2.2.2, Level A; 2.1.1, Level A; 2.4.7, Level AA):** Add a keyboard-operable button (never hover-only) with a clear state label (`Pause animation` / `Play animation`) and visible focus indicator.
- **Static fallback + reduced-motion handling (best practice via `prefers-reduced-motion`):** When the OS requests reduced motion, do not autoplay—display a crisp static poster image (ideally a before/after frame) with an opt-in Play button.
- **No flashing (WCAG 2.3.1, Level A):** Verify conflict highlights or snap animations never flash more than 3 times per second.
- **Control contrast (WCAG 1.4.11, Level AA):** Give overlay Pause/Play buttons a solid or scrimmed background so they keep ≥3:1 contrast against shifting calendar colors.
- **Keep it strictly silent:** Explicitly omit audio (`muted`, no spoken cues or meaningful chimes). If meaningful audio is added later, the clip stops being video-only and immediately requires the deliverables in section B below.

#### B. For the Narrated Walkthrough (Spot #3, if built — Prerecorded Synchronized Media)
- **Human-reviewed closed captions (WCAG 1.2.2, Level A):** Deliver a synced WebVTT (`.vtt`) file via `<track kind="captions">`—closed (toggleable), not burned in. Do **not** rely on unedited auto-captions; verify domain terms (`sts:AssumeRole`, `ARN`, `OIDC`, `Entra ID`, `Terraform`, `TTL`). Include speaker labels if >1 speaker and meaningful non-speech sounds (e.g., `[error chime]`).
- **Audio description (WCAG 1.2.3, Level A; 1.2.5, Level AA):**
  - *Best production approach:* Script **integrated narration**—name every UI path, menu label, field value, checkbox, and resulting state aloud (*"In AWS IAM, open Roles → Create role → Custom trust policy"*, never *"click here and paste this"*).
  - *If important visual changes still go undescribed* (e.g., small toasts, collapsed pane states, visual diffs): deliver a separate audio-description track (or extended AD version) to satisfy Level AA (`1.2.5`). Retrofitting AD into a brisk console walkthrough is much harder than scripting it upfront.
- **Descriptive transcript (supports WCAG 1.2.3, DeafBlind users, translation, and skimming):** Publish a full text transcript directly below or linked adjacent to the player containing **both verbatim speech and relevant on-screen text/visual actions** (not a raw caption dump with timestamps stripped). Do not assume the written IAM runbook replaces the transcript—if the narrator shares an extra tip or warning, it must be in the transcript.
- **No autoplay audio (WCAG 1.4.2, Level A):** Require explicit user click to play.
- **Accessible player & recording deliverables:**
  - Keyboard-operable controls with visible focus and no keyboard trap (`2.1.1`, `2.1.2`, `2.4.7`): Play/Pause, seek bar, volume/mute, captions toggle, playback speed, fullscreen, and AD toggle if present.
  - Meaningful player/iframe `title` (e.g., `"Walkthrough: Multi-cloud IAM role setup overview"`).
  - **Chapter markers** (e.g., WebVTT `kind="chapters"` for Overview, AWS, GCP, Azure, Verification) so admins can jump straight to their cloud.
  - **No color-only cues (`1.4.1`, Level A):** Say *"the red error banner labeled Access denied"*, not *"the red box."*
  - **Zoomed, high-resolution capture + control contrast (`1.4.3`, `1.4.11`, Level AA):** Record consoles at 125–150% browser zoom (1080p+) with deliberate cursor movement so text stays legible when magnified or compressed, and verify caption/control contrast against the video frame.

---

### Governance Tie-Breaker
To stop this argument from recurring on every release: declare the **written guide the single source of truth** wherever procedures, policies, or error handling exist. Treat video as disposable presentation media with a scheduled staleness trigger (e.g., whenever a cloud console flow or IAM policy changes, either re-record the affected chapter or unpublish the video rather than leaving conflicting guidance live).
