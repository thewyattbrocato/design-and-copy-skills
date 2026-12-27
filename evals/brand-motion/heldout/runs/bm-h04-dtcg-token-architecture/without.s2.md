W3C Design Tokens (**2025.10**, published October 2025) includes three native motion types—`duration`, `cubicBezier`, and composite `transition`—but **no native `spring` type**.

The safest way to keep Web, iOS, and Android exporting from **one schema-valid 2025.10 file** is to:
1. Author every spring as a valid `$type: "transition"` token (carrying a guaranteed fallback `duration`, `delay`, and `cubicBezier` `timingFunction`).
2. Attach the canonical physics parameters under a reverse-domain `$extensions["com.bramblehealth.motion"]` block, keeping the spring atomic and coupled to its fallback and safety rules.

---

### 1. Single-file structure (`motion.tokens.json`)

This structure follows DTCG 2025.10 rules strictly:
- `duration` uses `{ "value": <number>, "unit": "ms" | "s" }` (not legacy `"150ms"` strings).
- `cubicBezier` uses `[P1x, P1y, P2x, P2y]` with `P1x`/`P2x` constrained to `[0, 1]`.
- Group-level `$type` inheritance avoids repeating `$type` on every leaf token.
- Springs keep `mass: 1` as canonical so Android Compose (which fixes mass at `1`) exports without distortion.
- Productive (clinical) tokens, expressive (patient milestone) tokens, and reduced-motion replacements all live in one file.

```json
{
  "$schema": "https://www.designtokens.org/schemas/2025.10/format.json",
  "$description": "Bramble Health cross-platform motion tokens (W3C DTCG 2025.10). Clinical tools use productive tokens; patient milestones use expressive tokens.",
  "motion": {
    "duration": {
      "$type": "duration",
      "$description": "Primitive duration scale. Exits should generally be faster than enters.",
      "instant": { "$value": { "value": 0, "unit": "ms" } },
      "micro": {
        "$value": { "value": 100, "unit": "ms" },
        "$description": "Hover, press, focus ring, checkbox or switch tick."
      },
      "fast": {
        "$value": { "value": 150, "unit": "ms" },
        "$description": "Tooltips, inline validation, dense table updates, clinical exits."
      },
      "snappy": {
        "$value": { "value": 200, "unit": "ms" },
        "$description": "Menus, popovers, tab indicators, clinical enters."
      },
      "moderate": {
        "$value": { "value": 250, "unit": "ms" },
        "$description": "Clinical drawers, sheets, and accordion panels."
      },
      "deliberate": {
        "$value": { "value": 320, "unit": "ms" },
        "$description": "Patient milestone card and backdrop transitions."
      },
      "celebrate": {
        "$value": { "value": 480, "unit": "ms" },
        "$description": "Patient milestone progress ring and badge reveals."
      },
      "hero": {
        "$value": { "value": 600, "unit": "ms" },
        "$description": "Upper ceiling for full-screen patient milestone entrances."
      }
    },
    "easing": {
      "$type": "cubicBezier",
      "$description": "Primitive cubic-Bezier curves. Curves with Y outside [0, 1] are restricted to transform-only properties.",
      "linear": {
        "$value": [0, 0, 1, 1],
        "$description": "Opacity-only fades, continuous progress, and reduced-motion crossfades."
      },
      "productive": {
        "standard": {
          "$value": [0.2, 0, 0, 1],
          "$description": "Crisp on-screen clinical state changes with zero bounce."
        },
        "enter": {
          "$value": [0, 0, 0.2, 1],
          "$description": "Fast launch, clean settle for clinical panels entering view."
        },
        "exit": {
          "$value": [0.4, 0, 1, 1],
          "$description": "Decisive departure so departing UI never lingers."
        }
      },
      "expressive": {
        "enter": {
          "$value": [0.16, 1, 0.3, 1],
          "$description": "Warm deceleration for patient milestone surfaces without overshoot."
        },
        "overshoot": {
          "$value": [0.34, 1.25, 0.64, 1],
          "$description": "Subtle overshoot fallback for transform-only milestone badges."
        }
      }
    },
    "transition": {
      "$type": "transition",
      "productive": {
        "$description": "Fast, critically damped clinical tool motion. Never bounces or blocks input.",
        "micro": {
          "$value": {
            "duration": "{motion.duration.micro}",
            "delay": "{motion.duration.instant}",
            "timingFunction": "{motion.easing.productive.standard}"
          },
          "$extensions": {
            "com.bramblehealth.motion": {
              "tier": "productive",
              "allowedProperties": ["opacity", "transform", "background-color", "border-color"],
              "reducedMotionRef": "motion.transition.reduced.instant"
            }
          }
        },
        "feedback": {
          "$value": {
            "duration": "{motion.duration.fast}",
            "delay": "{motion.duration.instant}",
            "timingFunction": "{motion.easing.productive.enter}"
          },
          "$description": "Tooltips, inline validation, and dense chart/list updates.",
          "$extensions": {
            "com.bramblehealth.motion": {
              "tier": "productive",
              "allowedProperties": ["opacity", "transform"],
              "reducedMotionRef": "motion.transition.reduced.fade"
            }
          }
        },
        "enter": {
          "$value": {
            "duration": "{motion.duration.snappy}",
            "delay": "{motion.duration.instant}",
            "timingFunction": "{motion.easing.productive.enter}"
          },
          "$description": "Menus, popovers, and non-gesture clinical reveals.",
          "$extensions": {
            "com.bramblehealth.motion": {
              "tier": "productive",
              "allowedProperties": ["opacity", "transform"],
              "reducedMotionRef": "motion.transition.reduced.fade"
            }
          }
        },
        "exit": {
          "$value": {
            "duration": "{motion.duration.fast}",
            "delay": "{motion.duration.instant}",
            "timingFunction": "{motion.easing.productive.exit}"
          },
          "$description": "Dismissing alerts, dialogs, menus, and clinical panels.",
          "$extensions": {
            "com.bramblehealth.motion": {
              "tier": "productive",
              "allowedProperties": ["opacity", "transform"],
              "reducedMotionRef": "motion.transition.reduced.fade"
            }
          }
        },
        "sheetSpring": {
          "$value": {
            "duration": { "value": 266, "unit": "ms" },
            "delay": "{motion.duration.instant}",
            "timingFunction": "{motion.easing.productive.standard}"
          },
          "$description": "Critically damped spring for clinical drawers, sheets, and gesture-driven controls. Fallback duration matches ~1% settle.",
          "$extensions": {
            "com.bramblehealth.motion": {
              "tier": "productive",
              "allowedProperties": ["transform"],
              "reducedMotionRef": "motion.transition.reduced.fade",
              "spring": {
                "model": "mass-stiffness-damping",
                "mass": 1,
                "stiffness": 625,
                "damping": 50,
                "clampOvershoot": true,
                "restDelta": 0.001,
                "restSpeed": 0.01,
                "settleDurationMs": 266,
                "derived": {
                  "dampingRatio": 1.0,
                  "maxOvershootPct": 0.0,
                  "swiftuiResponseSec": 0.2513,
                  "swiftuiBounce": 0.0
                }
              }
            }
          }
        }
      },
      "expressive": {
        "$description": "Patient milestone motion. Warmer and slightly longer, still calm and restrained for healthcare.",
        "backdrop": {
          "$value": {
            "duration": "{motion.duration.deliberate}",
            "delay": "{motion.duration.instant}",
            "timingFunction": "{motion.easing.linear}"
          },
          "$description": "Scrim/opacity fade paired with milestone cards.",
          "$extensions": {
            "com.bramblehealth.motion": {
              "tier": "expressive",
              "allowedProperties": ["opacity"],
              "reducedMotionRef": "motion.transition.reduced.fade"
            }
          }
        },
        "cardRevealSpring": {
          "$value": {
            "duration": { "value": 420, "unit": "ms" },
            "delay": "{motion.duration.instant}",
            "timingFunction": "{motion.easing.expressive.enter}"
          },
          "$description": "Softly underdamped spring (1.5% overshoot) for patient milestone sheets and onboarding cards.",
          "$extensions": {
            "com.bramblehealth.motion": {
              "tier": "expressive",
              "allowedProperties": ["transform"],
              "reducedMotionRef": "motion.transition.reduced.fade",
              "spring": {
                "model": "mass-stiffness-damping",
                "mass": 1,
                "stiffness": 256,
                "damping": 25.6,
                "clampOvershoot": false,
                "restDelta": 0.001,
                "restSpeed": 0.01,
                "settleDurationMs": 420,
                "derived": {
                  "dampingRatio": 0.8,
                  "maxOvershootPct": 1.5,
                  "swiftuiResponseSec": 0.3927,
                  "swiftuiBounce": 0.2
                }
              }
            }
          }
        },
        "milestonePopSpring": {
          "$value": {
            "duration": { "value": 590, "unit": "ms" },
            "delay": "{motion.duration.instant}",
            "timingFunction": "{motion.easing.expressive.overshoot}"
          },
          "$description": "Controlled celebration spring (9.5% overshoot) for patient milestone badges and completed check-in icons.",
          "$extensions": {
            "com.bramblehealth.motion": {
              "tier": "expressive",
              "allowedProperties": ["transform"],
              "reducedMotionRef": "motion.transition.reduced.fade",
              "spring": {
                "model": "mass-stiffness-damping",
                "mass": 1,
                "stiffness": 225,
                "damping": 18,
                "clampOvershoot": false,
                "restDelta": 0.001,
                "restSpeed": 0.01,
                "settleDurationMs": 590,
                "derived": {
                  "dampingRatio": 0.6,
                  "maxOvershootPct": 9.5,
                  "swiftuiResponseSec": 0.4189,
                  "swiftuiBounce": 0.4
                }
              }
            }
          }
        }
      },
      "reduced": {
        "$description": "Reduced-motion substitutes referenced by every transition and spring.",
        "instant": {
          "$value": {
            "duration": "{motion.duration.instant}",
            "delay": "{motion.duration.instant}",
            "timingFunction": "{motion.easing.linear}"
          },
          "$extensions": {
            "com.bramblehealth.motion": {
              "allowedProperties": ["opacity", "background-color", "border-color"]
            }
          }
        },
        "fade": {
          "$value": {
            "duration": "{motion.duration.fast}",
            "delay": "{motion.duration.instant}",
            "timingFunction": "{motion.easing.linear}"
          },
          "$description": "Spatial movement and springs collapse to a calm opacity-only crossfade.",
          "$extensions": {
            "com.bramblehealth.motion": {
              "allowedProperties": ["opacity"]
            }
          }
        }
      }
    }
  }
}
```

> **Why not invent `"$type": "spring"`?** Strict DTCG 2025.10 validators (`format.json`), Figma import, and standard Style Dictionary DTCG parsers reject unknown `$type` values. Splitting `mass`/`stiffness`/`damping` into sibling `$type: "number"` tokens passes validation, but allows someone to edit `stiffness` without updating `damping` or the fallback curve. Keeping the spring in `$extensions["com.bramblehealth.motion"]` on a `transition` token avoids both failure modes.

---

### 2. Platform mapping (exact formulas, single source of truth)

Treat `mass` ($m$), `stiffness` ($k$), and `damping` ($c$) as the **only authored inputs**—compute `derived` fields in your build script (never let engineers hand-edit them so they can't drift).

| Token | $m, k, c$ | $\zeta = \frac{c}{2\sqrt{km}}$ | Overshoot | Web CSS (`linear()`) window | iOS SwiftUI (`Spring` / `response`) | Android Compose (`SpringSpec`) |
| --- | --- | --- | --- | --- | --- | --- |
| `productive.sheetSpring` | `1, 625, 50` | `1.00` | `0.0%` | `266ms` (~1% settle) | `Spring(mass: 1, stiffness: 625, damping: 50)` or `response: 0.2513, dampingFraction: 1.0` | `spring(dampingRatio = 1.0f, stiffness = 625f)` |
| `expressive.cardRevealSpring` | `1, 256, 25.6` | `0.80` | `1.5%` | `420ms` (<1% remaining) | `Spring(mass: 1, stiffness: 256, damping: 25.6)` or `response: 0.3927, dampingFraction: 0.8` | `spring(dampingRatio = 0.8f, stiffness = 256f)` |
| `expressive.milestonePopSpring` | `1, 225, 18` | `0.60` | `9.5%` | `590ms` (<1% remaining) | `Spring(mass: 1, stiffness: 225, damping: 18)` or `response: 0.4189, dampingFraction: 0.6` | `spring(dampingRatio = 0.6f, stiffness = 225f)` |

Formulas your exporter should apply:
- **Android Compose** (no `mass` param—always normalize by $m$ in case a token ever uses $m \ne 1$):
  $$\text{dampingRatio} = \frac{c}{2\sqrt{km}}, \qquad \text{stiffness} = \frac{k}{m}$$
  Map `restDelta` explicitly to `visibilityThreshold` for `Float`/`Dp` animations; Compose's defaults can terminate alpha or tiny scale animations early or burn extra frames.
- **iOS (SwiftUI / UIKit):**
  - iOS 17+: pass `Spring(mass: m, stiffness: k, damping: c)` directly (exact match, supports clamping).
  - Older SwiftUI (`.spring(response:dampingFraction:)`): $\text{response} = 2\pi\sqrt{m/k}$, $\text{dampingFraction} = \zeta$.
  - If using `.spring(duration:bounce:)` for underdamped/critical springs ($\zeta \le 1$): $\text{duration} = \text{response}$, $\text{bounce} = 1 - \zeta$.
- **Web CSS (`linear()`):** Sample the exact damped harmonic oscillator over `[0, settleDurationMs]` and emit `linear(...)` **paired with that exact `settleDurationMs`** (changing duration stretches/warps the spring physics). Always output the `cubicBezier` fallback first, then override inside `@supports (transition-timing-function: linear(0, 1))`.
- **Web JS (Motion / React Spring / gesture libs):** Pass `{ type: "spring", mass, stiffness, damping, restDelta, restSpeed }` directly so mid-flight interruptions preserve velocity.

---

### 3. How to handle springs safely

1. **Validate physics in CI before publishing**
   - Validate the JSON against `https://www.designtokens.org/schemas/2025.10/format.json` **plus** a small companion JSON Schema for `com.bramblehealth.motion`.
   - Reject `mass <= 0`, `stiffness <= 0`, or `damping <= 0` (causes endless oscillation, `NaN`, or hung animation frames).
   - Enforce policy bounds per tier:
     - **Productive:** $\zeta \ge 1.0$ (zero bounce), `settleDurationMs <= 300`, `clampOvershoot: true`.
     - **Expressive:** $\zeta \ge 0.55$ (caps overshoot at ~12%), `settleDurationMs <= 650`.
   - Recompute `settleDurationMs` numerically from the ODE (`|x(t) - 1| <= 0.005` or your `restDelta`/`restSpeed`), and fail the build if the stored `transition.$value.duration` drifts from it. For critically damped springs ($\zeta = 1$), do **not** use the common $4/\omega_0$ shortcut—that stops with ~9% left and snaps visually; use $\approx 6.64/\omega_0$ for 1%.
   - Reject any `cubicBezier` with `P1y`/`P2y` outside `[0, 1]` on tokens whose `allowedProperties` includes `opacity`, `color`, or layout properties.

2. **Restrict which properties can spring**
   - Overshooting springs (`milestonePopSpring`, `cardRevealSpring`) are **`transform`-only** (`scale`, `translate`). Applying an overshooting curve to `opacity` causes clipped flashing, applying it to `color` shifts hues past the target, and applying it to `width`/`height` causes layout thrash and scrollbar flicker.
   - Pair springed milestone cards with a separate linear `opacity` fade (`expressive.backdrop`) rather than sharing one spring across both.

3. **Respect reduced motion across all three platforms (vestibular safety)**
   - Every token carries an explicit `reducedMotionRef` pointing to `instant` or `fade` (`150ms` linear opacity-only). Never just scale durations to `0` blindly if a gentle fade preserves orientation on context switches—and conversely, remove **all** scale/translation/bounce.
   - **Web:** wrap tokens in `@media (prefers-reduced-motion: reduce)` so custom properties swap to the reduced tokens automatically.
   - **iOS:** branch on `@Environment(\.accessibilityReduceMotion)` / `UIAccessibility.isReduceMotionEnabled`, replacing springs with the `reduced.fade` timing curve or `nil`.
   - **Android:** check `ValueAnimator.areAnimatorsEnabled()` **and** any app-level accessibility flag, because custom spring/physics loops can bypass system Animator Duration Scale if you don't branch explicitly.

4. **Handle interruption and clinical non-blocking**
   - **Interruptions:** CSS `linear()` cannot inherit current velocity if a user taps or drags mid-animation. Use CSS `linear()` only for non-interruptible entrances/milestones; use native SwiftUI/Compose springs or a JS spring library for interactive sheets, sliders, and swipe gestures.
   - **Clinical UI invariant:** Never gate form submission, dose confirmation, focus movement, or button interactivity on an animation finishing. Commit state immediately and let motion visually catch up.
   - **Overshoot clamping:** Keep `clampOvershoot: true` for sheets, popovers, or anything anchored to a viewport edge or modal frame so transient overshoot never exposes background gaps or clips text.

5. **Build-pipeline evolution**
   - Use Style Dictionary (with DTCG format support + a custom transform reading `$extensions["com.bramblehealth.motion"].spring`) or a small Node/Python exporter to emit CSS custom properties, Swift `Animation`/`Spring` constants, and Kotlin Compose `SpringSpec`/`TweenSpec` constants from this single file.
   - If you later split base motion and reduced motion into separate files (e.g., to add a `high-density` clinical mode), wrap them with a **DTCG 2025.10 Resolver** (`motion.resolver.json` using `"version": "2025.10"`, `sets`, `modifiers`, and `resolutionOrder`) instead of duplicating the token file.
