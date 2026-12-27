# Brand motion identity, polarity, and scaling

Load this when writing brand motion guidelines, separating everyday UI motion from brand-signature moments, testing distinctiveness, or scaling one identity across surfaces.

## Movement thesis and honest trade-offs

A usable brand motion thesis translates positioning into observable movement behavior rooted in a concrete physical or material reference from the product's world—never a circular label like "brand-shaped settle" or vague lists ("smooth, energetic, trustworthy"). Define four concrete choices:

- **Acceleration and settle:** crisp arrival that locks cleanly into place (zero bounce), gradual weighted deceleration, or lively controlled overshoot on large expressive surfaces only.
- **Travel and axis discipline:** orthogonal horizontal/vertical paths (printed/editorial feel), diagonal or radial expansion, or short in-place masked reveals.
- **Timing contrast:** tight rapid-fire beats versus unhurried holds that let typography breathe.
- **Explicit trade-off:** name what this posture gives up—for instance, a disciplined zero-overshoot rule feels dependable in technical software and understated in loud social feeds, whereas high-energy overshoot grabs attention in launch reels and feels exhausting inside daily forms.

## Productive versus expressive polarity

Separate routine utility work from brand expression so neither compromises the other:

| Mode | Where it lives | Starting behavior | Goal |
|---|---|---|---|
| **Productive** | Menus, drawers, tabs, form states, table rows, status updates | Fast (~100–250 ms), short travel, zero or near-zero overshoot; defer exact component rules to `ui-motion` | Stay out of the user's way and clarify state changes |
| **Expressive** | Video intro/outro idents, launch heroes, rare milestones, social bumpers | Deliberate (~400 ms–3.5 s depending on surface), staged mark/wordmark beats, brand-specific settle or overshoot | Make a memorable brand impression in low-frequency moments |

**Frequency rule:** Never copy an expressive 1+ second curve onto controls people click dozens of times a day. If a screen is used continuously across a shift (logistics dispatch, warehouse scanning, clinical triage, financial ops), keep everyday UI purely productive and push expressive brand motion out to marketing, onboarding, or release videos.

## Distinctiveness and the swap test

Apply an exchange check before finalizing rules:

1. **Swap the mark:** Imagine a direct competitor's logo and palette inside your motion rules. If the movement still fits them effortlessly, it relies on category clichés (elastic bounce, neon glow, generic upward fade-in) instead of brand character.
2. **Separate invariants from variables:** Name two or three constants that never change across channels (for example, a crisp directional mask axis, a firm detent settle, or a specific rhythmic pause before the lockup resolves) and let secondary parameters (duration, travel distance, flourish detail) flex by surface.
3. **Keep claims honest:** Never assert that a motion style boosts brand recall, trust, or conversion by a percentage without real audience data. When a brief makes or asks for a brand-recognition claim without data, mark recognition as unknown and suggest testing with a handful of real viewers on muted clips first (do not inject that caveat into unrelated operational workflow decisions).

## Scaling across surfaces and governance

Keep one recognizable feel across four common surface scales without letting big-screen timing cripple small controls:

- **Tiny UI badges and header marks (16–32 px):** Drop multi-beat choreography, spinner-like stroke loops, and fine flourishes; keep them static by default or use a single crisp state shift (~150–300 ms).
- **Desktop product panels and modals:** Keep interactions productive (~150–300 ms); express brand character only through shared easing posture and directional discipline, never through added delay.
- **Mobile app launch / splash:** Default to instant entry into the UI. If an explicit brand moment is warranted (such as a consumer onboarding launch), cap at <= 1.0 s total, keep it non-blocking, and skip it for returning utility workflows—redirecting multi-second brand reels strictly to marketing or launch pages, never back onto login.
- **Widescreen and vertical video bumpers and launch reels:** Distinguish **openers** (immediate movement hook on frame 0–0.3 s that hands straight into content so viewers do not drop off) from **end cards / outros** (~1.5–3.5 s total build with ~0.5–1.0 s readable hold). Scale typography and margins up for phone viewing distances in vertical video and frame within platform chrome safe zones.

**Governance:** Store core durations and curves in shared tokens. When a campaign needs a bespoke variation, treat it as a scoped override with an expiry—never fork core product motion tokens for a one-off promo.
