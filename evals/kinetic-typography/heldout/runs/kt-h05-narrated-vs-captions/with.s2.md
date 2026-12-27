*Assumptions: adult audience, Latin script, 16×9 primary walkthrough (with 9×16/1×1 notes if repurposed), sound may be off, frame-based video delivery, and accessible/reduced-motion equivalents needed.*

---

## 1. Evaluation of the Producer's Direction

The proposed direction will actively hurt comprehension and retention rather than hook viewers. Ranked by severity:

1. **Critical — Verbatim duplication creates split attention and visual fatigue.**
   Putting every spoken word in giant center-screen text *and* burning standard subtitles at the bottom forces viewers to process the same script twice in two conflicting styles while listening and watching a product demo. Captions and display titles have different jobs; running both verbatim lowers recall.
2. **Critical — Huge center-screen text blocks the product.**
   In a product walkthrough, the UI is the focal subject. Filling the center of the frame with continuous bold text covers the exact workflows viewers need to see and violates the one-focal-zone-at-a-time rule.
3. **High — Word-by-word pop + bounce + color highlights breaks reading flow.**
   Stacking pop-in, bounce, and color highlights on every word prevents phrases from settling into a clean reading hold, makes eyes chase moving targets, and risks exceeding safe flash rates (> 3 flashes/sec) on fast narration.
4. **Medium — Burned-in bottom subtitles remove viewer control and risk UI collisions.**
   Hard-burning captions prevents viewers from toggling them off, resizing them, or using player accessibility features, and risks colliding with the 16×9 scrub bar (bottom ~8–10%) or 9×16 feed chrome (bottom ~24–32%).
5. **Medium — Contrast and accessibility fragility.**
   Colored word highlights over shifting product UI screens routinely fail contrast floors (>= 4.5:1 for captions, >= 3:1 for large display type) and leave muted or motion-sensitive viewers with an exhausting experience.

---

## 2. Revised On-Screen Text Plan

Split on-screen text into **two separate, non-competing tracks**:

### Track A: Calm Speech Captions (Verbatim Meaning)
- **Delivery:** Separate toggleable caption track (WebVTT/SRT) wherever the player supports it; burn in only for platforms that lack native captions.
- **Placement:** Fixed bottom safe lane—clear of the bottom ~8–10% scrub bar in 16×9 (and clear of the bottom ~24–32% chrome + right ~16–20% action rail if cut to 9×16).
- **Formatting:** Max **2 lines** per cue, balanced phrase breaks (~37–42 chars/line in 16×9; ~24–32 chars/line in 9×16), medium/semibold weight (`500–700`) over a **75–90% opaque dark neutral plate** (>= 4.5:1 contrast against the brightest UI frame).
- **Motion & pacing:** Crisp cue swaps only—no bounce, no word-by-word jumping. Target **<= 15–17 CPS (~150–170 WPM)** on clean hold (below the 17–20 CPS ceiling because UI motion competes for attention), with a `0.83 s` minimum and `7.0 s` maximum cue hold.

### Track B: Sparse Kinetic Display Titles & Callouts (Structure Only)
- **Job:** Carry the hook, 2–3 milestone callouts or key proof stats, and the closing CTA/URL so the video still reads cleanly **100% muted**—without transcribing the voiceover.
- **Frequency:** **5 brief beats** across 45 seconds, leaving ~23 seconds of completely unobstructed product demo.
- **Placement:** Full-frame solid cards for the opening hook and closing CTA; quiet margin/corner bands (never dead-center over active UI) for mid-video callouts, keeping **one focal text zone at a time** (plus bottom captions).
- **Motion:** **Whole-block or line-by-line** (60–120 ms line stagger)—no word-by-word bounce. Animate 1–2 properties max: short `8–24 px` vertical slide or padded `clip-path` mask reveal (with ascender/descender clearance) + opacity. Ease-out enter `0.25–0.30 s`, faster exit `0.20–0.25 s`.
- **Contrast:** Consistent backing plate or directional gradient scrim verified at **>= 3:1** (aim higher on mobile) against the brightest frame behind the text.

---

## 3. Sample 45-Second Beat & Timing Budget

*Placeholder copy shown to verify clean-hold math (`CPS = chars / clean_hold`, `WPM = words / clean_hold × 60`, excluding enter/exit). Target <= 10–15 CPS for display titles over motion and <= 8–12 CPS for numbers/URLs.*

| Timecode | Beat / Role | Placement & Surface | Sample Copy (Chars / Words) | Enter / Clean Hold / Exit | Clean-Hold Speed |
|---|---|---|---|---|---|
| `0:00.00–0:03.50` | **1. Opening Hook** | Full-frame solid card (zero UI clutter) | `"Cut setup time in half"` (22 chars / 5 words) | `0.30 s` / `2.95 s` / `0.25 s` | 7.5 CPS · 102 WPM |
| `0:03.50–0:08.00` | *Product Demo* | Unobstructed UI + Track A captions | — | `4.50 s` breathing room | — |
| `0:08.00–0:11.60` | **2. Step 1 Callout** | Quiet upper-left margin, dark plate | `"1. One-click import"` (19 chars / 3 words) | `0.25 s` / `3.15 s` / `0.20 s` | 6.0 CPS · 57 WPM |
| `0:11.60–0:19.00` | *Product Demo* | Unobstructed UI + Track A captions | — | `7.40 s` breathing room | — |
| `0:19.00–0:22.80` | **3. Step 2 Callout** | Quiet upper-left margin, dark plate | `"2. Auto-filled tax rules"` (24 chars / 4 words) | `0.25 s` / `3.35 s` / `0.20 s` | 7.2 CPS · 72 WPM |
| `0:22.80–0:30.50` | *Product Demo* | Unobstructed UI + Track A captions | — | `7.70 s` breathing room | — |
| `0:30.50–0:34.80` | **4. Key Proof Stat** | Scrim-backed side band or clean card | `"4x faster monthly close"` (23 chars / 4 words) | `0.30 s` / `3.75 s` / `0.25 s` | 6.1 CPS · 64 WPM |
| `0:34.80–0:38.50` | *Product Demo Wrap* | Unobstructed UI + Track A captions | — | `3.70 s` breathing room | — |
| `0:38.50–0:45.00` | **5. CTA / URL End Card** | Full-frame solid card (holds to end) | `"Start free at acme.example"` (26 chars / 4 words) | `0.30 s` / `6.20 s` / `0.00 s` | 4.2 CPS · 39 WPM |

---

## 4. Pre-Export Verification Checklist

- **Muted watch at phone width (~360–390 pt):** Confirm the hook, 3 core takeaways, and URL are clear without audio or captions.
- **Brightest-frame contrast check:** Scrub to the brightest UI state behind every caption and callout; confirm >= 4.5:1 (captions) and >= 3:1 (display).
- **Safe-zone overlay pass:** Check mock player/platform UI rectangles for 16×9 (and 9×16/1×1 if cross-posting) so nothing clips captions or callouts.
- **Clean poster & accessibility:** Export an intact poster frame (never a blank `t=0` or half-masked title), ship a full text transcript, and replace slides/wipes with calm fades or static cuts for any reduced-motion or web-embedded cut.
