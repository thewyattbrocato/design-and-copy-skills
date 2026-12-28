# Safe areas, contrast and captions

Load this reference when designing reusable title cards and lower thirds across aspect ratios (16×9, 1×1, 9×16), placing type over moving footage, limiting simultaneous text zones, or coordinating captions with kinetic titles and narration. Percentages below are practical starting points; always check current target-platform UI overlays before finalizing a template.

## Multi-format safe margins (starting points)

Design one **shared hierarchy and text-role system** (display title, short kicker/label, speaker lower third, calm caption track), then map each role to format-specific safe zones rather than shrinking a widescreen frame into vertical.

| Format | Primary use | Horizontal margins | Vertical margins / chrome clearance | Sizing & viewing note |
|---|---|---|---|---|
| **16×9 (landscape)** | Talks, YouTube, web embeds, demos | ~5–10% left & right (broadcast title-safe ~10%) | ~5–10% top & bottom | Keep lower thirds inside bottom ~10–20% without colliding with player scrub bar (~bottom 8–10%) |
| **1×1 (square)** | Feed embeds, carousels, linked clips | ~6–8% left & right | ~6–10% top & bottom | Fewer characters per line (~28–36); shorten multi-line titles rather than shrinking font |
| **9×16 (vertical)** | Mobile reels, Shorts, Stories | ~6–10% left; **~16–20% right** to clear vertical action rails (like/comment/share buttons) | **~14–19% top** (camera/header/search chrome); **~24–32% bottom** (account handle, caption block, audio ticker, nav bar) | Phone viewing distance means **larger relative type** (~25–45% larger relative to frame width than scaled 16×9) and shorter lines (~18–28 chars/line for titles, ~24–32 chars/line for captions) |

**Common mistake:** placing a 9×16 caption at `bottom: 16px–24px` (like a desktop webpage). On a 1080×1920 vertical frame, the bottom ~460–600 px and top ~270–340 px are frequently covered by platform chrome. Always export a guide-overlay check frame with mock UI rectangles before signing off a template.

## Simultaneous text zones and lower-third layout

Limit the viewer's visual bandwidth:

- **One focal text zone at a time** (plus calm bottom captions when speech requires them). Never run a headline, a speaker lower third, a corner stat badge, a scrolling ticker and captions simultaneously.
- **Speaker lower third structure:**
  - Max **2 lines**: Line 1 = speaker name (stronger weight/size); Line 2 = short role and organization (smaller, lighter contrast step, still >= 4.5:1).
  - Keep it concise (~35–42 chars per line max in 16×9; shorter in 9×16, wrapping or cutting org tag rather than overflowing into right-side rail).
  - **Hold timing:** unfamiliar names take longer to process than ordinary verbs—budget roughly **3.5–5.0 s total** (e.g., `0.25–0.35 s` enter + `3.0–4.2 s` clean hold + `0.20–0.30 s` exit). Do not flash a speaker name for 1.5 s.
  - **Coexistence with captions:** either (a) delay captions briefly only if silent, **or better**, (b) place the lower third on a stacked band *clearly above* the caption lane (or temporarily shift the lower third to the upper-left safe zone on 9×16 while captions stay stable at the bottom-safe lane). Never let two text blocks touch or swap positions abruptly mid-sentence.
- **Title cards:** short claim or topic (1–2 lines, typically 3–7 words); optional tiny kicker above only if it adds context (e.g., episode number or section label), not decoration.

## Contrast and legibility over moving footage

Footage changes brightness every second. Text that reads cleanly on a dark studio frame often disappears when the camera pans past a sunlit window or white shirt.

**Verify contrast against the brightest/busiest frame behind the text** (targets: **>= 4.5:1** for body text, role lines and captions; **>= 3.1:1** minimum for large display headlines—aim higher on phones outdoors).

Choose one legibility treatment and stay consistent across the system:

1. **Solid or semi-opaque backing plate / pill** (most reliable): e.g., dark neutral plate at 75–90% opacity behind light text (or off-white plate behind dark text), comfortable padding (`0.2–0.35em` vertical, `0.4–0.6em` horizontal), crisp subtle radius matching brand tone. Best for captions, lower thirds and mobile reels.
2. **Localized directional gradient scrim**: smooth transparent-to-dark (or light) gradient anchored behind the text edge (spanning ~1.4–2x text block height so the edge feels soft rather than boxed). Verify minimum contrast holds at the *weakest* edge of the gradient where the top line sits.
3. **Clean solid backdrop card**: full-frame or side-panel flat color for opening title cards, key stats and closing URL end cards—zero footage distraction.
4. **Heavy stroke/drop shadow** (last resort only): use subtle crisp shadow only to assist an already high-contrast frame, never as the sole fix for thin light text over bright video.

**Weight over video:** avoid ultra-light/thin (`100–300`) weights on small captions or role lines over footage; compression artifacts and motion blur chew up hairlines. Start at `500–700` for small moving/over-footage captions and `400–600` for crisp opaque plates.

## Captions versus kinetic display titles

These serve two different jobs and should never fight each other:

| Dimension | Timed captions (speech track) | Kinetic display titles / callouts |
|---|---|---|
| **Job** | Faithfully carry spoken dialogue and essential sound cues for viewers who are deaf, hard of hearing or muted | Establish hook, highlight 1–3 key concepts/numbers, guide silent viewers through structure |
| **Placement** | Calm, consistent bottom safe lane (or upper lane only if covering critical UI) | Intentional visual focal area with clear hierarchy |
| **Motion** | None or crisp cue swap (optional subtle word-highlight only in karaoke/short-form styles without jumping positions) | Restrained mask, slide, opacity or beat-synced reveal |
| **Volume** | Complete meaning of speech, max 2 lines per cue, balanced breaks | Sparse—keywords, short claims or numbers; never verbatim paragraphs |
| **Control** | Separate toggleable track (WebVTT/SRT) whenever player supports it; burned-in only where platform requires | Built into visual edit; paired with clean still/poster and transcript |

**The verbatim-duplication trap:** when a narrated clip puts the *entire* spoken script in giant bouncing center text **and** also burns standard subtitles at the bottom, viewers read the same words in two conflicting styles while trying to listen—causing split attention, visual fatigue and worse recall.

**Better pattern for narrated explainers:**
- Keep accurate, calm **captions** in the bottom safe zone (or toggleable CC track).
- Keep the main screen reserved for **visual demonstration** plus **sparse 1–5 word emphasis titles or key numbers** at genuine topic transitions (leaving generous empty beats between callouts).
- If the piece must also succeed **100% muted without captions**, make the title cards stand alone as concise summaries rather than transcribing every spoken filler word.

## Silent-first verification checklist

Before exporting or handing off a template:
- Watch once **muted** at actual phone width (~360–390 pt): can you understand the hook, core points and next step without audio?
- Overlay platform chrome guides for 16×9, 1×1 and 9×16: zero overlap on titles, lower thirds, captions or logos.
- Scrub to the brightest frame behind each text block: contrast still passes.
- Export one clean **poster/still frame** showing the hook or end card intact (never a blank `t=0` or half-clipped mask) and keep a full text **transcript** alongside narrated pieces.
