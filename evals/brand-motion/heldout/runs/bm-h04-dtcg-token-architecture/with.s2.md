Assumptions: single source DTCG `2025.10` JSON compiled by a build step (e.g., Style Dictionary) to web, iOS, and Android; continuous shift-long clinical tools stay strictly productive (zero overshoot); patient milestones are rare, sound-off readable moments with subtle controlled overshoot.

## 1. File layout

Keep core scales, semantic roles, and reduced-motion overrides separated so raw values never leak into components and one-off promos never fork core tokens:

```text
tokens/
  motion.tokens.json          # Raw scales + semantic productive/expressive roles
  motion.reduced.tokens.json  # Overlay merged during build for reduced-motion outputs
```

**Posture and trade-off:** Productive clinical roles settle in `80–220 ms` with zero overshoot (trading visual warmth for immediate shift-speed legibility and zero distraction). Expressive patient-milestone roles run `420–560 ms` with staged beats and `1.5%` peak overshoot (trading instant snappiness on rare moments — never reuse these curves on frequent clinical controls).

## 2. Core token file (`tokens/motion.tokens.json`)

```json
{
  "motion": {
    "duration": {
      "$type": "duration",
      "$description": "Raw duration scale in ms. Do not consume directly in UI components.",
      "raw-0": { "$value": { "value": 0, "unit": "ms" } },
      "raw-30": { "$value": { "value": 30, "unit": "ms" } },
      "raw-60": { "$value": { "value": 60, "unit": "ms" } },
      "raw-80": { "$value": { "value": 80, "unit": "ms" } },
      "raw-120": { "$value": { "value": 120, "unit": "ms" } },
      "raw-160": { "$value": { "value": 160, "unit": "ms" } },
      "raw-220": { "$value": { "value": 220, "unit": "ms" } },
      "raw-300": { "$value": { "value": 300, "unit": "ms" } },
      "raw-420": { "$value": { "value": 420, "unit": "ms" } },
      "raw-560": { "$value": { "value": 560, "unit": "ms" } }
    },
    "delay": {
      "$type": "duration",
      "$description": "Raw offset and stagger steps in ms.",
      "raw-0": { "$value": { "value": 0, "unit": "ms" } },
      "raw-30": { "$value": { "value": 30, "unit": "ms" } },
      "raw-60": { "$value": { "value": 60, "unit": "ms" } },
      "raw-120": { "$value": { "value": 120, "unit": "ms" } }
    },
    "easing": {
      "$type": "cubicBezier",
      "$description": "Raw curves with control points kept inside [0, 1] for parser parity.",
      "ease-linear": { "$value": [0.0, 0.0, 1.0, 1.0] },
      "ease-out-crisp": { "$value": [0.16, 1.0, 0.3, 1.0] },
      "ease-in-exit": { "$value": [0.4, 0.0, 1.0, 1.0] },
      "ease-in-out-standard": { "$value": [0.4, 0.0, 0.2, 1.0] },
      "ease-out-settle": { "$value": [0.22, 1.0, 0.36, 1.0] }
    },
    "semantic": {
      "productive": {
        "$description": "Clinical tools and frequent shift workflows. Zero overshoot.",
        "micro-press": {
          "$type": "transition",
          "$value": {
            "duration": "{motion.duration.raw-80}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.easing.ease-out-crisp}"
          }
        },
        "state-toggle": {
          "$type": "transition",
          "$value": {
            "duration": "{motion.duration.raw-120}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.easing.ease-out-crisp}"
          }
        },
        "enter": {
          "$type": "transition",
          "$value": {
            "duration": "{motion.duration.raw-160}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.easing.ease-out-crisp}"
          }
        },
        "exit": {
          "$type": "transition",
          "$value": {
            "duration": "{motion.duration.raw-120}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.easing.ease-in-exit}"
          }
        },
        "expand": {
          "$type": "transition",
          "$value": {
            "duration": "{motion.duration.raw-220}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.easing.ease-in-out-standard}"
          }
        },
        "collapse": {
          "$type": "transition",
          "$value": {
            "duration": "{motion.duration.raw-160}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.easing.ease-in-exit}"
          }
        },
        "tooltip": {
          "$type": "transition",
          "$value": {
            "duration": "{motion.duration.raw-120}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.easing.ease-out-crisp}"
          }
        },
        "stagger-step": {
          "$type": "duration",
          "$description": "Per-item offset for short lists; cap total sequence delay to stay responsive.",
          "$value": "{motion.delay.raw-30}"
        },
        "sheet-drag-release": {
          "$type": "transition",
          "$description": "Gesture-driven drawers/sheets only. Critically damped (zero overshoot).",
          "$value": {
            "duration": "{motion.duration.raw-300}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.easing.ease-out-crisp}"
          },
          "$extensions": {
            "com.bramblehealth.spring": {
              "mass": 1,
              "stiffness": 484,
              "damping": 44,
              "usage": "gesture-only"
            }
          }
        }
      },
      "expressive": {
        "$description": "Rare patient milestones and low-frequency brand moments only.",
        "hero-reveal": {
          "$type": "transition",
          "$value": {
            "duration": "{motion.duration.raw-420}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.easing.ease-out-settle}"
          }
        },
        "milestone-badge": {
          "$type": "transition",
          "$description": "Primary milestone emblem arrival; gentle ~1.5% peak overshoot, settles within ~0.1% at 560 ms.",
          "$value": {
            "duration": "{motion.duration.raw-560}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.easing.ease-out-settle}"
          },
          "$extensions": {
            "com.bramblehealth.spring": {
              "mass": 1,
              "stiffness": 225,
              "damping": 24
            }
          }
        },
        "milestone-detail": {
          "$type": "transition",
          "$description": "Supporting label staggered after milestone-badge so both do not peak on the same beat.",
          "$value": {
            "duration": "{motion.duration.raw-420}",
            "delay": "{motion.delay.raw-120}",
            "timingFunction": "{motion.easing.ease-out-settle}"
          }
        },
        "milestone-card": {
          "$type": "transition",
          "$description": "Container arrival for a completed milestone summary.",
          "$value": {
            "duration": "{motion.duration.raw-560}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.easing.ease-out-settle}"
          },
          "$extensions": {
            "com.bramblehealth.spring": {
              "mass": 1,
              "stiffness": 225,
              "damping": 24
            }
          }
        },
        "milestone-dismiss": {
          "$type": "transition",
          "$description": "Exits stay brisk and never spring out.",
          "$value": {
            "duration": "{motion.duration.raw-220}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.easing.ease-in-exit}"
          }
        },
        "stagger-step": {
          "$type": "duration",
          "$value": "{motion.delay.raw-60}"
        }
      }
    }
  }
}
```

Design notes on DTCG `2025.10` compliance:
- `duration` uses `{"value": <number>, "unit": "ms" | "s"}`.
- `cubicBezier` uses a 4-number array `[x1, y1, x2, y2]` (keeping `y1, y2` inside `[0, 1]` on the fallback curve avoids parser rejections on platforms that clamp Bézier Y values).
- `transition` sets explicit `duration`, `delay`, and `timingFunction` (using `{alias}` references to raw tokens).
- Raw names avoid track labels (`productive`/`expressive`); semantic names avoid appearance words (`fast`/`slow`/`bouncy`) so retuning never breaks meaning.

## 3. Reduced-motion overlay (`tokens/motion.reduced.tokens.json`)

Merge this file after `motion.tokens.json` to emit CSS `@media (prefers-reduced-motion: reduce)`, iOS `accessibilityReduceMotion`, and Android reduced-motion overrides. Spatial movement swaps to a brief opacity cross-fade (`<= 150 ms`), springs disable, and focus/state indicators remain intact:

```json
{
  "motion": {
    "semantic": {
      "productive": {
        "stagger-step": {
          "$type": "duration",
          "$value": { "value": 0, "unit": "ms" }
        },
        "sheet-drag-release": {
          "$type": "transition",
          "$value": {
            "duration": { "value": 120, "unit": "ms" },
            "delay": { "value": 0, "unit": "ms" },
            "timingFunction": [0.0, 0.0, 1.0, 1.0]
          },
          "$extensions": {
            "com.bramblehealth.spring": null
          }
        }
      },
      "expressive": {
        "hero-reveal": {
          "$type": "transition",
          "$value": {
            "duration": { "value": 120, "unit": "ms" },
            "delay": { "value": 0, "unit": "ms" },
            "timingFunction": [0.0, 0.0, 1.0, 1.0]
          }
        },
        "milestone-badge": {
          "$type": "transition",
          "$value": {
            "duration": { "value": 120, "unit": "ms" },
            "delay": { "value": 0, "unit": "ms" },
            "timingFunction": [0.0, 0.0, 1.0, 1.0]
          },
          "$extensions": {
            "com.bramblehealth.spring": null
          }
        },
        "milestone-detail": {
          "$type": "transition",
          "$value": {
            "duration": { "value": 120, "unit": "ms" },
            "delay": { "value": 0, "unit": "ms" },
            "timingFunction": [0.0, 0.0, 1.0, 1.0]
          }
        },
        "milestone-card": {
          "$type": "transition",
          "$value": {
            "duration": { "value": 120, "unit": "ms" },
            "delay": { "value": 0, "unit": "ms" },
            "timingFunction": [0.0, 0.0, 1.0, 1.0]
          },
          "$extensions": {
            "com.bramblehealth.spring": null
          }
        },
        "milestone-dismiss": {
          "$type": "transition",
          "$value": {
            "duration": { "value": 120, "unit": "ms" },
            "delay": { "value": 0, "unit": "ms" },
            "timingFunction": [0.0, 0.0, 1.0, 1.0]
          }
        },
        "stagger-step": {
          "$type": "duration",
          "$value": { "value": 0, "unit": "ms" }
        }
      }
    }
  }
}
```

## 4. Handling springs safely across web, iOS, and Android

W3C DTCG `2025.10` has **no native `spring` or choreography token type** because physics solvers vary across platforms. Never invent `$type: "spring"` — it breaks standard validators, design-tool importers, and Style Dictionary parsers.

1. **Store canonical physics in a reverse-DNS `$extensions` block** (`com.bramblehealth.spring`), never in `$type`, and use **raw numeric literals** inside `$extensions` (never `{alias}` strings, since parsers must preserve unknown extensions verbatim and are not guaranteed to resolve aliases inside them).
2. **Stick to one parameterization** (`mass`, `stiffness`, `damping`) in the source file. Don't mix perceptual `(duration, bounce)` on some tokens and physical `(mass, stiffness, damping)` on others. Repeating the raw `{mass, stiffness, damping}` triple on `milestone-badge` and `milestone-card` is safer than inventing non-standard aliases inside `$extensions`; validate parity in CI if you want them locked together.
3. **Keep a valid `transition` / `cubicBezier` fallback in `$value`.** Any consumer that ignores `$extensions` (legacy web browsers, Android `PathInterpolator`, design-tool previews) still gets a valid curve and duration.
4. **Generate CSS `linear(...)` at build time — don't hand-type stops.** Hand-authored stops drift when stiffness or damping changes. In your token build script, evaluate the damped harmonic oscillator over `[0, T]` and emit `linear(...)` inside `@supports (animation-timing-function: linear(0, 1))`, keeping the `$value` `cubicBezier` as the fallback.

### Exact cross-platform export mapping

Given canonical `(m, k, c)` from `$extensions["com.bramblehealth.spring"]`, define:

- $\omega_0 = \sqrt{k / m}$
- $\zeta = \dfrac{c}{2\sqrt{k m}}$

| Platform | Target API | Conversion from `(m, k, c)` | `sheet-drag-release` (`1, 484, 44`) | `milestone-badge` (`1, 225, 24`) |
|---|---|---|---|---|
| **iOS (SwiftUI 17+)** | `Spring(mass:stiffness:damping:)` | Pass directly (no loss) | `Spring(mass: 1, stiffness: 484, damping: 44)` | `Spring(mass: 1, stiffness: 225, damping: 24)` |
| **iOS (SwiftUI 13+)** | `.interpolatingSpring(mass:stiffness:damping:)` | Pass directly (no loss) | `mass: 1, stiffness: 484, damping: 44` | `mass: 1, stiffness: 225, damping: 24` |
| **Android (Compose)** | `spring(dampingRatio:stiffness:)` | `stiffness = k / m`, `dampingRatio = ζ` (Compose assumes `m = 1`) | `dampingRatio = 1.0f, stiffness = 484f` | `dampingRatio = 0.8f, stiffness = 225f` |
| **Android (Views)** | `PathInterpolator` + `duration` | Use `$value` fallback (`cubicBezier` + `ms`) | `300 ms`, `[0.16, 1, 0.3, 1]` | `560 ms`, `[0.22, 1, 0.36, 1]` |
| **Web (declarative)** | CSS `linear(...)` (generated at build) | Sample step response `x(t)` over settled `duration` | `300 ms`, sampled `linear(...)` (0% overshoot; ~1% residual at 300 ms) | `560 ms`, sampled `linear(...)` (+1.5% peak at ~349 ms; ~0.1% residual at 560 ms) |
| **Web (interruptible)** | JS spring engine | Pass `(m, k, c)` directly to preserve pointer velocity | Needed for dragged sheets | Optional (declarative CSS suffices for non-dragged arrivals) |

### Minimal build-time CSS `linear(...)` sampler

Run this inside your Style Dictionary custom formatter (not hand-edited in JSON). Verify the fallback `duration` covers the chosen settle threshold (e.g., `0.2%` of target distance) so `linear(...)` neither clips the overshoot peak nor snaps at the end:

```ts
function sampleSpringToCssLinear(
  { mass: m, stiffness: k, damping: c }: { mass: number; stiffness: number; damping: number },
  durationMs: number,
  steps = 24
): string {
  const w0 = Math.sqrt(k / m);
  const zeta = c / (2 * Math.sqrt(k * m));

  const x = (tSec: number): number => {
    if (zeta < 1) {
      const wd = w0 * Math.sqrt(1 - zeta * zeta);
      return (
        1 -
        Math.exp(-zeta * w0 * tSec) *
          (Math.cos(wd * tSec) + (zeta / Math.sqrt(1 - zeta * zeta)) * Math.sin(wd * tSec))
      );
    }
    if (Math.abs(zeta - 1) < 1e-6) {
      return 1 - Math.exp(-w0 * tSec) * (1 + w0 * tSec);
    }
    const root = Math.sqrt(zeta * zeta - 1);
    const r1 = -w0 * (zeta - root);
    const r2 = -w0 * (zeta + root);
    const a = r2 / (r2 - r1);
    const b = -r1 / (r2 - r1);
    return 1 - (a * Math.exp(r1 * tSec) + b * Math.exp(r2 * tSec));
  };

  const stops = Array.from({ length: steps + 1 }, (_, i) => {
    if (i === 0) return "0";
    if (i === steps) return "1";
    return x((i / steps) * (durationMs / 1000)).toFixed(4);
  });
  return `linear(${stops.join(", ")})`;
}
```

### Runtime guardrails

- **Velocity handoff:** CSS `linear(...)` cannot inherit drag velocity mid-gesture; use the native/JS spring solver for interruptible gestures like `sheet-drag-release`.
- **CI checks:** Fail builds if `$type` equals `"spring"`, if `$extensions["com.bramblehealth.spring"]` contains string aliases or non-positive numbers, if `productive` tokens (outside `gesture-only` critically damped sheets) gain `dampingRatio < 1`, or if any `milestone-*` duration exceeds the calm expressive band without review.
- **OS accessibility hooks:** Wire the reduced-motion overlay to `@media (prefers-reduced-motion: reduce)` on web, `accessibilityReduceMotion` on iOS, and `ANIMATOR_DURATION_SCALE` / motion scale checks on Android.

If you're using Style Dictionary v4, add a single custom `format` that reads `motion.reduced.tokens.json` last so standard and reduced outputs stay locked to the same token names. Any campaign-specific override should live in a separate scoped file with an expiry rather than modifying these core roles.
