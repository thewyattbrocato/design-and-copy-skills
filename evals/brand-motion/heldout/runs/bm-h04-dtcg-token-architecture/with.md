**Assumptions:** Flat UI vector system across web, iOS, and Android; light and dark themes; sound-off readable; mandatory reduced-motion overrides. Any brand-recognition or patient-trust effect from motion is unverified without user testing.

### Movement thesis & trade-off

- **Physics:** Firm, zero-overshoot deceleration for clinical tools; restrained single-peak settle (`2.8–4.6%` overshoot, no ringing) for rare patient milestones.
- **Travel & axis:** Short orthogonal moves or in-place opacity/scale changes only—no elastic bounce, radial bursts, or spinning chrome.
- **Trade-off accepted:** Clinical screens feel deliberately understated rather than expressive so staff never wait on animation across a shift, while patient milestones earn one calm beat without drifting into playful overshoot.

### W3C DTCG (`2025.10`) motion token file (`motion.tokens.json`)

Two tiers keep one file clean to export: **raw scales** (`duration`, `delay`, `curve`) carry zero track or component meaning, and **semantic roles** split `productive`, `expressive`, and `reduced` using purpose names so tuning values never makes a token name lie. Components read semantic tokens only.

```json
{
  "motion": {
    "duration": {
      "$type": "duration",
      "$description": "Raw duration scale. Do not reference directly from UI components.",
      "raw-0": { "$value": { "value": 0, "unit": "ms" } },
      "raw-90": { "$value": { "value": 90, "unit": "ms" } },
      "raw-120": { "$value": { "value": 120, "unit": "ms" } },
      "raw-150": { "$value": { "value": 150, "unit": "ms" } },
      "raw-200": { "$value": { "value": 200, "unit": "ms" } },
      "raw-240": { "$value": { "value": 240, "unit": "ms" } },
      "raw-420": { "$value": { "value": 420, "unit": "ms" } },
      "raw-500": { "$value": { "value": 500, "unit": "ms" } },
      "raw-650": { "$value": { "value": 650, "unit": "ms" } }
    },
    "delay": {
      "$type": "duration",
      "$description": "Raw offset and stagger scale.",
      "raw-0": { "$value": { "value": 0, "unit": "ms" } },
      "raw-30": { "$value": { "value": 30, "unit": "ms" } },
      "raw-120": { "$value": { "value": 120, "unit": "ms" } }
    },
    "curve": {
      "$type": "cubicBezier",
      "$description": "Raw easing curves. x1 and x2 stay within [0, 1].",
      "linear": { "$value": [0, 0, 1, 1] },
      "ease-out-crisp": { "$value": [0.2, 0, 0, 1] },
      "ease-out-settle": { "$value": [0.16, 1, 0.3, 1] },
      "ease-in-exit": { "$value": [0.4, 0, 1, 1] },
      "ease-in-out-standard": { "$value": [0.4, 0, 0.2, 1] },
      "ease-out-overshoot-low": {
        "$value": [0.34, 1.28, 0.64, 1],
        "$description": "Subtle ~2.6% peak overshoot fallback."
      },
      "ease-out-overshoot-mid": {
        "$value": [0.34, 1.36, 0.64, 1],
        "$description": "Restrained ~4.3% peak overshoot fallback."
      }
    },
    "semantic": {
      "productive": {
        "$description": "High-frequency clinical tools: forms, tables, menus, triage, navigation.",
        "micro-press": {
          "$type": "transition",
          "$value": {
            "duration": "{motion.duration.raw-90}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.curve.ease-out-crisp}"
          }
        },
        "state-change": {
          "$type": "transition",
          "$value": {
            "duration": "{motion.duration.raw-120}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.curve.ease-out-crisp}"
          }
        },
        "enter": {
          "$type": "transition",
          "$value": {
            "duration": "{motion.duration.raw-150}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.curve.ease-out-settle}"
          }
        },
        "exit": {
          "$type": "transition",
          "$value": {
            "duration": "{motion.duration.raw-120}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.curve.ease-in-exit}"
          }
        },
        "expand": {
          "$type": "transition",
          "$value": {
            "duration": "{motion.duration.raw-200}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.curve.ease-in-out-standard}"
          }
        },
        "panel-enter": {
          "$type": "transition",
          "$description": "Drawers and gesture-driven clinical sheets; critically damped (zero overshoot).",
          "$value": {
            "duration": "{motion.duration.raw-240}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.curve.ease-out-settle}"
          },
          "$extensions": {
            "health.bramble.spring": {
              "stiffness": 576,
              "damping": 48,
              "mass": 1,
              "initialVelocity": 0,
              "settleThreshold": 0.001
            }
          }
        },
        "panel-exit": {
          "$type": "transition",
          "$value": {
            "duration": "{motion.duration.raw-150}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.curve.ease-in-exit}"
          }
        },
        "row-stagger": {
          "$type": "duration",
          "$description": "Per-item offset for short batch updates; cap total sequence duration.",
          "$value": "{motion.delay.raw-30}"
        }
      },
      "expressive": {
        "$description": "Low-frequency patient milestones only. Never apply to routine clinical controls.",
        "milestone-badge": {
          "$type": "transition",
          "$description": "Completed task, streak badge, or check-in confirmation (~2.8% spring overshoot).",
          "$value": {
            "duration": "{motion.duration.raw-420}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.curve.ease-out-overshoot-low}"
          },
          "$extensions": {
            "health.bramble.spring": {
              "stiffness": 324,
              "damping": 27,
              "mass": 1,
              "initialVelocity": 0,
              "settleThreshold": 0.001
            }
          }
        },
        "milestone-celebration": {
          "$type": "transition",
          "$description": "Major patient milestone such as care-plan completion (~4.6% spring overshoot).",
          "$value": {
            "duration": "{motion.duration.raw-500}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.curve.ease-out-overshoot-mid}"
          },
          "$extensions": {
            "health.bramble.spring": {
              "stiffness": 225,
              "damping": 21,
              "mass": 1,
              "initialVelocity": 0,
              "settleThreshold": 0.001
            }
          }
        },
        "hero-reveal": {
          "$type": "transition",
          "$description": "Care-summary or onboarding hero entry with calm zero-overshoot settle.",
          "$value": {
            "duration": "{motion.duration.raw-650}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.curve.ease-out-settle}"
          }
        },
        "beat-offset": {
          "$type": "duration",
          "$description": "Stagger between primary milestone visual and supporting copy so beats stay distinct.",
          "$value": "{motion.delay.raw-120}"
        }
      },
      "reduced": {
        "$description": "Overrides for prefers-reduced-motion, accessibilityReduceMotion, and zero animator scale. Keep focus and state cues intact.",
        "productive-fade": {
          "$type": "transition",
          "$value": {
            "duration": "{motion.duration.raw-90}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.curve.linear}"
          }
        },
        "expressive-fade": {
          "$type": "transition",
          "$value": {
            "duration": "{motion.duration.raw-150}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.curve.linear}"
          }
        },
        "stagger": {
          "$type": "duration",
          "$value": "{motion.delay.raw-0}"
        }
      }
    }
  }
}
```

> If your exporter uses separate mode files (such as Style Dictionary platform/theme layers or a resolver document), move `semantic.reduced` into a matching override file targeting the same semantic keys (`productive.*` → `90 ms` linear opacity, `expressive.*` → `150 ms` linear opacity, springs stripped).

### Handling springs safely across web, iOS, and Android

1. **Never invent `$type: "spring"`.** W3C DTCG `2025.10` has no native spring type because solvers diverge across platforms. Standard parsers reject or drop unknown types. Always keep a valid `transition` (`duration`, `delay`, `timingFunction`) in `$value` as the fallback.
2. **Store springs in a namespaced `$extensions` block with literals only.** `health.bramble.spring` uses raw numeric values—no `{alias}` references—because DTCG parsers do not guarantee reference resolution inside `$extensions`.
3. **Keep one source of truth (`stiffness`, `damping`, `mass`).** Do not hand-edit duplicate `duration`/`bounce` values or hand-type coarse CSS `linear(...)` stops inside the JSON. Have your build script sample the damped harmonic oscillator at build time and emit platform outputs from those three numbers (with `mass: 1` as a schema rule to avoid conversion bugs).
4. **Match `$value` fallback curves to the spring physics.** Above, `ease-out-overshoot-low` peaks at `~2.6%` (`288 ms` on `420 ms`) to mirror `milestone-badge` (`2.8%` at `264 ms`), and `ease-out-overshoot-mid` peaks at `~4.3%` (`322 ms` on `500 ms`) to mirror `milestone-celebration` (`4.6%` at `293 ms`). Both curves settle cleanly within their declared durations.
5. **Respect solver and velocity limits.** CSS `linear(...)` is fixed-duration and cannot preserve mid-flight gesture velocity—use a JS physics spring only for interruptible drag/sheet interactions on web. On native platforms, expect tiny settle-time differences due to differing visibility/rest thresholds; test interruption and end-state focus on real devices.
6. **Enforce reduced motion unconditionally.** Strip `health.bramble.spring` whenever reduced motion is active—swap travel and overshoot for an opacity fade (`<= 150 ms`) and keep focus rings, errors, and state indicators unchanged.

### Cross-platform export mapping

Derive damping ratio $\zeta = \frac{c}{2\sqrt{km}}$ and natural frequency $\omega_0 = \sqrt{k / m}$ in your build transform:

| Token | Canonical spring (`k, c, m`) | Derived ($\zeta$, peak, overshoot) | Web (CSS) | iOS (SwiftUI) | Android (Compose) |
| --- | --- | --- | --- | --- | --- |
| `panel-enter` | `576, 48, 1` | `1.00`, none, `0%` | `$value` baseline + sampled `linear(...)` inside `@supports` | `interpolatingSpring(mass: 1, stiffness: 576, damping: 48)` or `spring(duration: 0.262, bounce: 0.0)` | `spring(dampingRatio = 1.0f, stiffness = 576f)` |
| `milestone-badge` | `324, 27, 1` | `0.75`, `264 ms`, `2.8%` | `$value` baseline + sampled `linear(...)` inside `@supports` | `interpolatingSpring(mass: 1, stiffness: 324, damping: 27)` or `spring(duration: 0.349, bounce: 0.25)` | `spring(dampingRatio = 0.75f, stiffness = 324f)` |
| `milestone-celebration` | `225, 21, 1` | `0.70`, `293 ms`, `4.6%` | `$value` baseline + sampled `linear(...)` inside `@supports` | `interpolatingSpring(mass: 1, stiffness: 225, damping: 21)` or `spring(duration: 0.419, bounce: 0.30)` | `spring(dampingRatio = 0.70f, stiffness = 225f)` |

- **Android Compose caveat:** Compose's `spring(dampingRatio, stiffness)` has no `mass` parameter (it assumes `1f`). Always normalize `stiffness = k / m` and compute `dampingRatio` from `k, c, m` so behavior stays identical even if someone later enters `mass != 1`.
- **Fallback mapping:** Every token's `$value` maps directly to CSS `transition`, SwiftUI `timingCurve(x1, y1, x2, y2, duration:)`, and Compose `tween(durationMillis, delayMillis, CubicBezierEasing(x1, y1, x2, y2))`.
- **Accessibility hooks:** Web `@media (prefers-reduced-motion: reduce)`, iOS `@Environment(\.accessibilityReduceMotion)`, Android `Settings.Global.ANIMATOR_DURATION_SCALE` (or app-level reduced-motion preference).

### CI guardrails

Add four lightweight checks to your token build before publishing packages:

- Reject any `$type: "spring"` and any `{` / `}` alias inside `$extensions`.
- Require `dampingRatio >= 0.65` on `expressive` springs and `dampingRatio >= 1.0` on any `productive` spring.
- Verify every spring settles within `settleThreshold` near its declared `$value.duration` (cap expressive UI springs at `<= 650 ms`).
- Lint app repos so components cannot import `motion.duration.*`, `motion.delay.*`, or `motion.curve.*` directly, and flag `expressive.*` tokens inside clinical feature modules.

Next step: wire a single build-time ODE sampler into your Style Dictionary (or Terrazzo) transform to generate the CSS `linear(...)` block alongside SwiftUI and Compose constants from this one JSON source.
