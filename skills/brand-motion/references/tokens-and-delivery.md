# Motion tokens and delivery contract

Load this when authoring W3C Design Tokens (`2025.10`) motion JSON files, mapping spring physics across platforms, syncing an optional audio motif, or shipping production logo-animation deliverables.

## W3C DTCG 2025.10 motion token structure

Follow a two-tier token split aligned with `design-system-builder`:

1. **Raw scale tier:** Plain numeric scales with no component or brand-moment meaning (`motion.duration.raw-150`, `motion.delay.raw-30`, `motion.curve.ease-out`). Components never read raw tokens directly, and raw scales never embed track names like `productive` or `expressive`.
2. **Semantic role tier:** Purpose-named tokens separating **productive** UI roles (`enter`, `exit`, `expand`, `micro-press`, stagger `delay`) from **expressive** brand roles (`hero-reveal`, `milestone`, and optional `ident-lockup`). Keep video-export metadata (alpha matte, poster frames) out of UI design-system token JSON unless specifically requested. Avoid appearance words (`slow`, `bouncy`) in semantic names so tuning a role never makes the name lie.

Use exact DTCG `2025.10` token contracts:

- **`$type: "duration"`:** `$value` is an object `{"value": <number>, "unit": "ms" | "s"}` (only `"ms"` or `"s"`).
- **`$type: "cubicBezier"`:** `$value` is a 4-number array `[x1, y1, x2, y2]`.
- **`$type: "transition"` (composite):** `$value` is an object with `duration`, optional `delay`, and `timingFunction` (each an inline value or curly-brace alias like `"{motion.duration.productive-fast}"`).

### Handling the DTCG spring gap safely

W3C DTCG `2025.10` has **no native `spring` or choreography token type** because physics solvers differ across CSS, iOS, and Android. Never invent an unsupported `$type: "spring"` that breaks standard parsers. Instead:

- Store the spring specification inside `$extensions` under a team namespace (for example `"com.example.spring": {"stiffness": 280, "damping": 26, "mass": 1}` or perceptual `{"durationMs": 420, "bounce": 0.12}`), noting that `$extensions` values cannot rely on standard DTCG `{alias}` resolution in every parser.
- Keep a valid `cubicBezier` or `transition` token in `$value` as the cross-platform fallback, and prefer build-time sampling to generate a smooth CSS `linear(...)` curve rather than hand-typing coarse stops.
- Keep UI design-system token files focused on productive and expressive interface/brand roles; do not add video-clip export fields unless the brief asks for video deliverables.

```json
{
  "motion": {
    "duration": {
      "$type": "duration",
      "fast": { "$value": { "value": 150, "unit": "ms" } },
      "ident": { "$value": { "value": 650, "unit": "ms" } }
    },
    "easing": {
      "$type": "cubicBezier",
      "settle": { "$value": [0.16, 1.0, 0.3, 1.0] }
    },
    "semantic": {
      "productive": {
        "panel-enter": {
          "$type": "transition",
          "$value": {
            "duration": "{motion.duration.fast}",
            "delay": { "value": 0, "unit": "ms" },
            "timingFunction": "{motion.easing.settle}"
          }
        }
      },
      "expressive": {
        "brand-lockup": {
          "$type": "transition",
          "$value": {
            "duration": "{motion.duration.ident}",
            "delay": { "value": 0, "unit": "ms" },
            "timingFunction": "{motion.easing.settle}"
          },
          "$extensions": {
            "brand.spring": { "stiffness": 240, "damping": 24, "mass": 1 },
            "brand.cssFallback": "linear(0, 0.4 15%, 0.85 40%, 1.02 65%, 1)"
          }
        }
      }
    }
  }
}
```

### Reduced-motion token overrides

Define a second semantic mapping (such as a `reducedMotion` mode or CSS `@media (prefers-reduced-motion: reduce)` override) that compresses expressive durations or swaps movement for a brief opacity cross-fade (`<= 150 ms`) while keeping focus and state indicators intact.

## Audio-logo sync and sound-off parity

- **Optional visual anchor:** When a brand has a sonic logo or chime for video/broadcast, mark one exact visual lockup or accent frame where the audio peak lands.
- **Mute-safe first:** Never tie comprehension or pacing to audio—viewers scrolling feeds with sound muted must still read the complete reveal and end-hold effortlessly.
- **No product UI autoplay:** Keep web/app logo accents silent unless triggered explicitly inside user-started media.

## Export and delivery checklist

Every brand-motion deliverable ships with:

- **Surface polarity:** Light-ground, dark-ground, and flat one-color masters (no baked-in drop shadows or muddy gradients).
- **Clean matte or alpha:** Transparent export (WebM/ProRes 4444/Lottie/SVG) or an exact brand-surface matte matching adjacent scenes so cuts never flash white.
- **Resting poster frame:** A crisp, legible, complete final lockup frame used as the video thumbnail and static fallback.
- **Reduced-motion variant:** Tested static or subtle fade version alongside the full motion export.
