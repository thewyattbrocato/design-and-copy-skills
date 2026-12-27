---
name: thumbnail-and-cover-design
description: >-
  Use when designing, planning, mocking up, critiquing, cutting, or split-testing
  small clickable preview images: video thumbnails, podcast show covers,
  newsletter and article covers, social link-preview share cards, or app and game
  store capsules. Covers title-and-image pairing, feed-scale and grayscale
  legibility, element and word budgets, platform overlay danger zones and policy
  rules, honest curiosity gaps, and multi-ratio crop safety. Not for full page
  grids (layout-structure), standalone headlines without visuals
  (headlines-and-leads), logos or app icons (brand-identity), campaign strategy
  (campaign-ideas), or image-alt descriptions
  (plain-language-and-accessible-copy).
---

# Thumbnail and cover design

A thumbnail or cover wins its click at postage-stamp size, beside louder rivals, on both light and dark app feeds. Unguided, drafts repeat the title word for word inside the image, crowd five ideas onto a giant monitor canvas, park text or marks under platform timestamps and play buttons, hide behind murky mid-tones, ignore store-policy bans on badges, or reach for fake shock. Treat the image and its paired title as one tiny poster built for a one-second glance.

## When to use

- Designing, sketching, or building HTML/SVG mockups of YouTube or short-form video thumbnails, podcast covers, newsletter or course covers, social link-preview cards, or Steam and app-store capsules.
- Auditing an existing preview image before upload, choosing between competing thumbnail concepts, trimming overlay copy, or planning split-test variants.

## When not to use

- Full page, landing, or slide grids around images: `layout-structure` if installed.
- Standalone article headlines, title tags, or hero copy without a companion visual: `headlines-and-leads` if installed.
- Brand marks, wordmarks, monograms, and 16 px favicons: `brand-identity` if installed.
- Campaign concepts before formats exist: `campaign-ideas` if installed.
- Text descriptions and alt attributes for images: `plain-language-and-accessible-copy` if installed.
- UI contrast tokens and site palettes: `color-palette` if installed.
- An existing thumbnail or cover that already clears feed-scale legibility, value separation, overlay zones, honesty, and non-duplication: say it works and offer at most one tiny optional check. Do not invent faults, add clutter, or pile on extra revision lists.
- Explicit user limits, platform policy, and an established channel system win over every default here.

## Procedure

Scale the steps to the ask. A quick word trim needs only step 3 and the output rule; a full design or audit runs every step.

1. **Pin the surface and real display size.** Name the destination (video feed, podcast directory, chat/social link preview, newsletter grid, or store capsule), its native master ratio, its smallest real display width (starting points: ~120 to 160 px for video feeds, ~55 to 60 px for podcast tiles, compact link cards in chat), and both light and dark surrounding themes. Load [platform specs and safe zones](references/platform-specs-and-safe-zones.md) for dimensions, file rules, overlay corners, and store-policy bans.
2. **Pair image and title as one unit.** Write or inspect the exact title beside the visual. Divide the work: the title carries context, stakes, or framing; the image shows the subject, transformation, tension, or payoff. If the overlay repeats the title verbatim, cut the duplicate words or switch to a sharper visual contrast. Load [packaging and split testing](references/packaging-and-ab-testing.md) when designing pairs or test hypotheses.
3. **Cut to the element and word budget.** Start with 2 to 3 visual elements: one dominant focal subject (roughly 40 to 60% of the frame), one supporting cue (object, state change, or before/after split), and optional short text. Keep video thumbnail text to 0 to 3 words by default (stretch to 4 or 5 only when no object can carry the premise). Never set body sentences, feature bullets, episode numbers, or fine subtitles on a small preview.
4. **Separate values before chasing color.** Check the composition mentally or in preview as grayscale and squinted: dark subject on a light ground, or light subject on a dark ground, with a clean silhouette. Confirm the outer frame separates cleanly from both dark-mode and light-mode feed backgrounds so edges do not melt away.
5. **Clear every UI overlay and crop edge.** Keep faces, numbers, key marks, and text inside the surface's safe area, clear of platform chrome (for example: bottom-right duration pills and top-right hover buttons on video feeds, dead-center play buttons on Google Play feature graphics, slight edge trims and center-square crops on link-preview cards, rounded corner masks on feeds). Do not assume transparency where a platform rejects alpha channels.
6. **Build an honest curiosity gap.** Every badge, number, expression, and implied event must actually exist in the linked video, post, audio, or product. Decline fabricated amounts, fake alerts, unowned awards, deceptive before/afters, or store-prohibited starbursts in one plain sentence, then give a credible alternative anchored strictly to the supplied facts.
7. **Test real-size previews and distinct variants.** When building a mockup, place the small feed-scale preview (with simulated dark/light ground and realistic chrome overlay) beside or beneath the master frame so legibility is proven rather than guessed. When asked to A/B test, design 2 to 3 genuinely distinct hypotheses rather than minor color swaps, and name the right outcome metric (watch-time share on YouTube rather than raw clicks alone).

## Judgment calls

- **Human face vs. concrete object.** Default to a clear, natural human expression only when a person's reaction, skill, or identity drives the story. Change to a crisp object, physical contrast, or visual outcome for tutorials, technical tools, repairs, documentaries, and minimalist editorial brands.
- **No text vs. short overlay.** Default to visual-only (0 words) whenever a single image already raises the question beside the title. Add 1 to 3 bold words when naming a tension, verdict, or comparison label ("OLD" / "NEW", "BROKEN", "DAY 1") the picture cannot state on its own. Change when the user explicitly asks to shorten or edit overlay text: deliver the trimmed text directly instead of advising them to delete all words.
- **Color loudness vs. restraint.** Default to high value contrast and one clear accent so the piece stops a scroll in grayscale and color. Change to calm editorial restraint when every rival in that feed shouts in neon and simplicity acts as the visual break.
- **Series consistency vs. novelty.** Default to holding 1 or 2 recognizable cues steady across episodes or issues (type treatment, framing grammar, or palette family) so returning readers recognize the source without logos. Change one element when testing a new angle or marking a special release.
- **Master aspect ratio vs. secondary crops.** Default to composing each distinct ratio deliberately if text or tight framing sits near the edges. Change to one shared master (such as a 1.91:1 social link-preview card) only when the focal mass and short label sit safely inside the central core that survives narrower trims and square crops.
- **Generated mockups vs. final claims.** When producing an SVG/HTML mockup with no supplied photography, draw crisp, stylized geometric or illustrative vector graphics with accurate proportions and clean negative space; do not pretend a vector sketch is real photographic evidence, and do not invent external stats, ratings, or quotes inside the graphic.

## Missing facts

If a brief omits the exact title, channel palette, target ratio, or product details, state the smallest needed assumption in one line and still deliver the work. Use only facts, prices, dates, counts, and outcomes supplied in the prompt — and do not imply larger actions or rebuilds beyond what the brief states. Never invent benchmarks, download counts, review scores, runtime figures, savings, awards, or testimonials. When a user insists on fake clickbait or a rule-breaking store badge, refuse only the deceptive or prohibited part in one neutral sentence (no lecturing) and deliver the strongest honest, policy-safe version right away.

## Do not produce

- Thumbnail text repeating the paired title word for word, or more than 3 words without a clear reason.
- Cluttered drafts stacking 4 or more competing objects, red arrows pointing at nothing, unreadable code screenshots, starbursts, or unreadable mini-subtitles.
- Dark-on-dark or muddy mid-tone text and subjects that vanish at 160 px (video) or 60 px (podcast).
- Key subjects, numbers, or logos parked in the bottom-right video timestamp zone, outer trim bands, or center play-button zone.
- Review scores, award laurels, sale ribbons, or call-to-action stickers on base Steam store capsules.
- Generic podcast clichés (stock microphone, headphones, waveform rings) when a concrete subject or visual metaphor fits the show better.
- Unrequested rewrites of a strong, working thumbnail, or preamble and fluff that breaks a strict word cap.

## Output discipline

- Lead immediately with the requested deliverable (the HTML/SVG mockup, the ordered critique, the single pick, the pairings, or the trimmed line). No greeting, history of thumbnails, or method tour.
- Match the request's scope tightly. For a narrow ask (pick between two options, trim one overlay line, sanity-check a clean draft), give only that answer and brief reasoning — skip unrequested safe-zone checklists, export specs, test plans, or alternative "drop the text" pitches.
- Match exact counts and word limits strictly; count the actual words when a cap is given (for example, 3 words max on overlay text, or 45 words total).
- In critiques, rank findings from biggest feed-scale cost to smallest, state what already works, and prioritize cuts over additions. On a draft that already holds up, stop after the green light, why it works, and at most one optional check.
- Add at most two brief trailing notes only for full briefs or audits where they materially change execution (for example: one platform spec/cache check, or one assumption).

## Quick checks

- Does the visual read clearly in under a second at its smallest real size (~160 px video, ~60 px podcast, compact link card)?
- Does it survive grayscale and squinting, and separate cleanly against both light and dark app themes?
- Do image and title complement each other instead of duplicating text?
- Are all focal details and short labels clear of timestamps, rounded corners, play buttons, and secondary crop trims?
- Are only supplied facts shown, with zero deceptive badges, invented figures, or prohibited store stickers?
- For `build` mockups: strict master aspect ratio, offline self-contained HTML/CSS/SVG (zero external URLs), realistic small-scale preview included, clean spacing.
- If a word limit or exact option count was requested, did you count and hit it exactly?

## References

- [references/platform-specs-and-safe-zones.md](references/platform-specs-and-safe-zones.md): load when checking dimensions, file limits, alpha/color-space rules, overlay danger zones, metadata tags, or store-policy restrictions (YouTube, podcasts, link-preview cards, newsletters, Steam, Google Play, iOS app marketplace).
- [references/packaging-and-ab-testing.md](references/packaging-and-ab-testing.md): load when pairing titles with thumbnails, choosing between competing concepts, breaking out of feed clichés, or designing distinct A/B test hypotheses and metrics.
