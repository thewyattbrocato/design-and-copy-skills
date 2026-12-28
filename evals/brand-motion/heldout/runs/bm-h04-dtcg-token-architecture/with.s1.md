Assumptions: one self-contained W3C Design Tokens (`2025.10`) JSON file feeding Web, iOS, and Android builds; clinical tools stay fast with zero overshoot while patient milestones allow bounded warmth (`~3%` max overshoot); no video-export metadata.

### `motion.tokens.json`

Two tiers keep concerns separate: raw scales (`motion.duration`, `motion.delay`, `motion.curve`) carry no product or brand meaning, and semantic roles (`motion.semantic.productive`, `motion.semantic.expressive`, `motion.semantic.reducedMotion`) are the only tier components consume. Semantic names describe role, not speed or feel, so tuning a value never contradicts its name.

```json
{
  "$description": "W3C Design Tokens (2025.10) motion tokens for Bramble Health. Components read only motion.semantic.* roles.",
  "motion": {
    "duration": {
      "$type": "duration",
      "$description": "Raw time scale. Never consume directly from components.",
      "raw-0": { "$value": { "value": 0, "unit": "ms" } },
      "raw-90": { "$value": { "value": 90, "unit": "ms" } },
      "raw-120": { "$value": { "value": 120, "unit": "ms" } },
      "raw-150": { "$value": { "value": 150, "unit": "ms" } },
      "raw-200": { "$value": { "value": 200, "unit": "ms" } },
      "raw-250": { "$value": { "value": 250, "unit": "ms" } },
      "raw-350": { "$value": { "value": 350, "unit": "ms" } },
      "raw-500": { "$value": { "value": 500, "unit": "ms" } },
      "raw-700": { "$value": { "value": 700, "unit": "ms" } }
    },
    "delay": {
      "$type": "duration",
      "$description": "Raw stagger and offset scale.",
      "raw-0": { "$value": { "value": 0, "unit": "ms" } },
      "raw-30": { "$value": { "value": 30, "unit": "ms" } },
      "raw-60": { "$value": { "value": 60, "unit": "ms" } },
      "raw-100": { "$value": { "value": 100, "unit": "ms" } }
    },
    "curve": {
      "$type": "cubicBezier",
      "$description": "Raw easing curves (x1, x2 in [0, 1]; zero overshoot).",
      "linear": { "$value": [0, 0, 1, 1] },
      "ease-out": { "$value": [0, 0, 0.2, 1] },
      "ease-in": { "$value": [0.4, 0, 1, 1] },
      "ease-in-out": { "$value": [0.4, 0, 0.2, 1] },
      "standard": { "$value": [0.2, 0, 0, 1] },
      "settle": { "$value": [0.16, 1, 0.3, 1] }
    },
    "semantic": {
      "productive": {
        "$description": "Clinical tools, forms, triage tables, alerts, and daily navigation. Zero overshoot; keep travel short and state changes immediate.",
        "micro-press": {
          "$type": "transition",
          "$description": "Control press/release and toggle feedback.",
          "$value": {
            "duration": "{motion.duration.raw-90}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.curve.ease-out}"
          }
        },
        "state-enter": {
          "$type": "transition",
          "$description": "Tooltips, inline status banners, menus, and filter chips.",
          "$value": {
            "duration": "{motion.duration.raw-150}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.curve.standard}"
          }
        },
        "state-exit": {
          "$type": "transition",
          "$description": "Dismissing transient clinical surfaces and popovers.",
          "$value": {
            "duration": "{motion.duration.raw-120}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.curve.ease-in}"
          }
        },
        "row-stagger": {
          "$type": "transition",
          "$description": "Short per-row offset for small incoming lists only. Cap total stagger sequence and never delay clinical alerts.",
          "$value": {
            "duration": "{motion.duration.raw-150}",
            "delay": "{motion.delay.raw-30}",
            "timingFunction": "{motion.curve.standard}"
          }
        },
        "panel-expand": {
          "$type": "transition",
          "$description": "Drawers, sheets, and expandable clinical detail panels. Critically damped spring (zero overshoot) for interruptible native gestures.",
          "$value": {
            "duration": "{motion.duration.raw-250}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.curve.settle}"
          },
          "$extensions": {
            "health.bramble.spring": {
              "mass": 1,
              "stiffness": 625,
              "damping": 50,
              "initialVelocity": 0,
              "maxOvershoot": 0,
              "settleThreshold": 0.015
            },
            "health.bramble.web": {
              "easingStrategy": "sampled-linear",
              "fallbackTimingFunction": "cubic-bezier(0.16, 1, 0.3, 1)"
            }
          }
        },
        "panel-collapse": {
          "$type": "transition",
          "$description": "Closing drawers, sheets, and detail panels.",
          "$value": {
            "duration": "{motion.duration.raw-200}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.curve.ease-in}"
          }
        }
      },
      "expressive": {
        "$description": "Low-frequency patient milestones only (care-plan completions, goal confirmations, onboarding moments). Never reuse inside clinical shift workflows.",
        "milestone-reveal": {
          "$type": "transition",
          "$description": "Primary milestone badge or card arrival. Gently underdamped (~3% peak overshoot, settled < 0.5% by 500 ms).",
          "$value": {
            "duration": "{motion.duration.raw-500}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.curve.settle}"
          },
          "$extensions": {
            "health.bramble.spring": {
              "mass": 1,
              "stiffness": 260,
              "damping": 24,
              "initialVelocity": 0,
              "maxOvershoot": 0.035,
              "settleThreshold": 0.005
            },
            "health.bramble.web": {
              "easingStrategy": "sampled-linear",
              "fallbackTimingFunction": "cubic-bezier(0.16, 1, 0.3, 1)"
            }
          }
        },
        "milestone-label": {
          "$type": "transition",
          "$description": "Supporting milestone headline/copy offset after milestone-reveal so the visual and text settle on separate beats.",
          "$value": {
            "duration": "{motion.duration.raw-350}",
            "delay": "{motion.delay.raw-100}",
            "timingFunction": "{motion.curve.settle}"
          }
        },
        "milestone-accent": {
          "$type": "transition",
          "$description": "Progress-ring completion or subtle non-blocking celebratory mark settle.",
          "$value": {
            "duration": "{motion.duration.raw-700}",
            "delay": "{motion.delay.raw-60}",
            "timingFunction": "{motion.curve.settle}"
          }
        },
        "milestone-exit": {
          "$type": "transition",
          "$description": "Brisk exit when a patient dismisses a milestone card.",
          "$value": {
            "duration": "{motion.duration.raw-250}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.curve.ease-in}"
          }
        }
      },
      "reducedMotion": {
        "$description": "Override map when reduced motion is enabled. Swaps travel and spring physics for instant state change or <= 150 ms opacity cross-fade; omit spring extensions.",
        "micro-press": {
          "$type": "transition",
          "$value": {
            "duration": "{motion.duration.raw-0}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.curve.linear}"
          }
        },
        "state-enter": {
          "$type": "transition",
          "$value": {
            "duration": "{motion.duration.raw-120}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.curve.linear}"
          }
        },
        "state-exit": {
          "$type": "transition",
          "$value": {
            "duration": "{motion.duration.raw-90}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.curve.linear}"
          }
        },
        "row-stagger": {
          "$type": "transition",
          "$value": {
            "duration": "{motion.duration.raw-0}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.curve.linear}"
          }
        },
        "panel-expand": {
          "$type": "transition",
          "$value": {
            "duration": "{motion.duration.raw-150}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.curve.linear}"
          }
        },
        "panel-collapse": {
          "$type": "transition",
          "$value": {
            "duration": "{motion.duration.raw-120}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.curve.linear}"
          }
        },
        "milestone-reveal": {
          "$type": "transition",
          "$value": {
            "duration": "{motion.duration.raw-150}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.curve.linear}"
          }
        },
        "milestone-label": {
          "$type": "transition",
          "$value": {
            "duration": "{motion.duration.raw-150}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.curve.linear}"
          }
        },
        "milestone-accent": {
          "$type": "transition",
          "$value": {
            "duration": "{motion.duration.raw-150}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.curve.linear}"
          }
        },
        "milestone-exit": {
          "$type": "transition",
          "$value": {
            "duration": "{motion.duration.raw-120}",
            "delay": "{motion.delay.raw-0}",
            "timingFunction": "{motion.curve.linear}"
          }
        }
      }
    }
  }
}
```

---

### How to handle springs safely

1. **Never invent `"$type": "spring"`.** W3C DTCG `2025.10` has no native spring or choreography type because ODE solvers and parameterization differ across platforms. A custom `$type` fails schema validators and breaks standard token exporters.
2. **Keep `$value` strictly valid as a fallback.** Every token carrying a spring stays `$type: "transition"` with a valid `{duration, delay, timingFunction}` triple referencing a calm, zero-overshoot `cubicBezier` (`settle`). Any parser or older browser that ignores `$extensions` still produces a usable, non-janky transition.
3. **Store only canonical physics inputs in `$extensions`.** Inside `"health.bramble.spring"`, store literal numeric `mass`, `stiffness`, `damping`, and `initialVelocity`—not `{motion.*}` alias strings (standard DTCG parsers do not guarantee alias resolution inside `$extensions`). Do not duplicate derived numbers like `dampingRatio`, SwiftUI `bounce`, or sampled CSS stops in the JSON, or manual edits will drift out of sync.
4. **Derive platform values at build time.** Let your Style Dictionary / token build step compute each platform's native representation from `(mass, stiffness, damping)` and enforce CI assertions against `maxOvershoot` (for example, fail the build if a `productive` spring has $\zeta < 1.0$).

#### Build-time cross-platform mapping

Derived from the two canonical specs above ($\omega_0 = \sqrt{k / m}$, $\zeta = c / (2\sqrt{km})$):

| Token | Canonical physics (`m, k, c`) | Web (CSS) | iOS (SwiftUI / UIKit) | Android (Compose / SpringForce) |
| --- | --- | --- | --- | --- |
| `productive.panel-expand` | `mass: 1`, `stiffness: 625`, `damping: 50` ($\zeta = 1.0$, `0%` overshoot, `98.6%` settled at `250 ms`) | Build-sampled `linear(...)` over `250 ms`; fallback `cubic-bezier(0.16, 1, 0.3, 1)` | `Spring(mass: 1, stiffness: 625, damping: 50)` or `Spring(duration: 0.25, bounce: 0)` | `spring(dampingRatio = 1.0f, stiffness = 625f)` |
| `expressive.milestone-reveal` | `mass: 1`, `stiffness: 260`, `damping: 24` ($\zeta \approx 0.744$, `~3.0%` overshoot, peak `~292 ms`, `< 0.5%` residual by `500 ms`) | Build-sampled `linear(...)` (~24 stops) over `500 ms`; fallback `cubic-bezier(0.16, 1, 0.3, 1)` | `Spring(mass: 1, stiffness: 260, damping: 24)` or `Spring(duration: 0.39, bounce: 0.256)` | `spring(dampingRatio = 0.744f, stiffness = 260f)` |

Watch for these platform traps in the exporter:
- **Android `damping` vs. `dampingRatio`:** Jetpack Compose `spring()` and `SpringForce` expect `dampingRatio` ($\zeta$), not raw `damping` ($c$), and implicitly assume `mass = 1f`. Passing `24` as `dampingRatio` massively over-damps the animation.
- **Non-unit `mass`:** If you ever change `mass` away from `1`, normalize Android with `stiffness' = k / m` and $\zeta = c / (2\sqrt{km})$ so all three platforms solve the same equation.
- **SwiftUI perceptual conversion:** For `bounce >= 0`, SwiftUI's `Spring(duration:bounce:)` maps via `duration` $= 2\pi\sqrt{m / k}$ and `bounce` $= 1 - \zeta$. Use `Spring(mass:stiffness:damping:)` directly if you want zero rounding drift.
- **CSS `linear(...)` sampling:** Sample the closed-form damped harmonic oscillator into ~20–24 points during the build rather than hand-authoring coarse stops, and emit the `$value` `cubicBezier` before the `linear(...)` rule as a progressive-enhancement fallback. Avoid `transition: all` in generated CSS helpers—bind explicit properties (`transform`, `opacity`).
- **Reduced motion overrides everything:** Map `motion.semantic.reducedMotion.*` to `@media (prefers-reduced-motion: reduce)` on Web, `accessibilityReduceMotion` on iOS, and animator-duration-scale checks on Android. Drop the spring entirely and swap spatial travel for the short (`<= 150 ms`) opacity cross-fade or instant change—do not merely clamp overshoot to zero while keeping full travel.
- **Velocity and governance:** Native spring calls should forward gesture release velocity where interactive (`initialVelocity` is only the non-gesture default). Keep expressive tokens out of clinical screens and avoid forking core tokens for one-off campaigns (use time-boxed overrides instead).

Next step: wire a build-time DTCG validator plus the spring-math transform (and CI check enforcing $\zeta \ge 1.0$ on `productive` tokens) before distributing exports to platform repos. If you want, I can write the exact Style Dictionary transform/formatter for Web, Swift, and Kotlin from this schema.
