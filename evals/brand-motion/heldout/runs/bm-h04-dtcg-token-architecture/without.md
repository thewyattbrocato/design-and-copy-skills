In the **W3C Design Tokens (DTCG) Format Module 2025.10**, there are only three native motion types:

- **`duration`** — an object `{ "value": <number>, "unit": "ms" | "s" }` (not a string like `"200ms"`).
- **`cubicBezier`** — a 4-number array `[P1x, P1y, P2x, P2y]` where `P1x, P2x` are constrained to `[0, 1]` and `P1y, P2y` are unbounded (allowing overshoot).
- **`transition`** (composite) — `{ "duration", "delay", "timingFunction" }`, each accepting a literal value or a curly-brace alias to a whole token.

**There is no native `spring` type in 2025.10.** Using `"$type": "spring"` breaks strict spec validators and standard exporters. The safe cross-platform pattern is to declare each spring token as a valid **`"$type": "transition"`** containing a calibrated Bézier fallback, and store the **single canonical spring physics definition** inside a reverse-domain **`$extensions`** namespace (`"health.bramble.motion"`), which DTCG 2025.10-compliant tools are required to preserve.

---

### 1. Recommended File Layout

Keep one canonical token file as your source of truth, paired with a schema that validates your custom extension namespace in CI:

```text
tokens/
├── motion.tokens.json                 # Single source of truth (DTCG 2025.10)
├── schemas/
│   └── bramble-motion-ext.schema.json # Validates $extensions["health.bramble.motion"]
└── build/
    └── transform-motion.{js,ts}       # Derives iOS, Android, Web CSS/JS from physics
```

---

### 2. Single-File Token Structure (`motion.tokens.json`)

The file is valid JSON and DTCG 2025.10-compliant, separated into **primitives** (`duration`, `easing`), **semantic transitions** (`productive`, `expressive`, `reduced`), and **spring specs** (with `transition` fallbacks).

```json
{
  "motion": {
    "$description": "Bramble Health motion system (DTCG 2025.10). Productive tokens serve clinical workflows; expressive tokens serve patient milestones.",
    "duration": {
      "$type": "duration",
      "zero": {
        "$value": { "value": 0, "unit": "ms" },
        "$description": "Zero duration or zero delay. Used for clinical immediacy and instant reduced-motion swaps."
      },
      "productive": {
        "$description": "Fast, non-distracting timings for high-frequency clinical tools.",
        "micro": {
          "$value": { "value": 100, "unit": "ms" },
          "$description": "Hover, press, focus ring, and subtle opacity state shifts."
        },
        "fast": {
          "$value": { "value": 150, "unit": "ms" },
          "$description": "Toggles, chips, segmented controls, and tooltips."
        },
        "base": {
          "$value": { "value": 220, "unit": "ms" },
          "$description": "Popovers, menus, inline row expansion, and chart filter updates."
        },
        "panel": {
          "$value": { "value": 280, "unit": "ms" },
          "$description": "Drawers, side sheets, and clinical detail panels."
        }
      },
      "expressive": {
        "$description": "Warmer timings reserved for patient-facing onboarding, progress, and milestone moments.",
        "stagger": {
          "$value": { "value": 40, "unit": "ms" },
          "$description": "Delay step between sibling elements in a milestone reveal. Never use in clinical tables or alerts."
        },
        "base": {
          "$value": { "value": 380, "unit": "ms" },
          "$description": "Care-plan state transitions, check-in confirmations, and milestone card entrances."
        },
        "celebration": {
          "$value": { "value": 480, "unit": "ms" },
          "$description": "Major patient milestones (e.g., recovery goals, streak completions)."
        }
      },
      "reduced": {
        "fade": {
          "$value": { "value": 120, "unit": "ms" },
          "$description": "Gentle opacity-only cross-fade used when reduced motion is enabled."
        }
      }
    },
    "easing": {
      "$type": "cubicBezier",
      "linear": {
        "$value": [0, 0, 1, 1],
        "$description": "Constant rate for opacity fades and continuous progress."
      },
      "productive": {
        "$description": "No overshoot (all Y values within [0, 1]).",
        "standard": {
          "$value": [0.2, 0, 0, 1],
          "$description": "Crisp deceleration for on-screen state changes."
        },
        "enter": {
          "$value": [0.16, 1, 0.3, 1],
          "$description": "Fast onset with quiet settle for incoming panels and popovers."
        },
        "exit": {
          "$value": [0.4, 0, 1, 1],
          "$description": "Clean acceleration out for dismissed overlays and drawers."
        }
      },
      "expressive": {
        "$description": "Controlled curves for patient milestone surfaces.",
        "standard": {
          "$value": [0.22, 1, 0.36, 1],
          "$description": "Calm, reassuring glide without overshoot."
        },
        "gentleOvershoot": {
          "$value": [0.25, 1.25, 0.5, 1],
          "$description": "Calibrated CSS/fallback curve (~2% overshoot) matching spring.expressive.gentle."
        },
        "overshoot": {
          "$value": [0.34, 1.35, 0.64, 1],
          "$description": "Calibrated CSS/fallback curve (~4% overshoot) matching spring.expressive.milestone."
        }
      }
    },
    "transition": {
      "$type": "transition",
      "reduced": {
        "instant": {
          "$value": {
            "duration": "{motion.duration.zero}",
            "delay": "{motion.duration.zero}",
            "timingFunction": "{motion.easing.linear}"
          },
          "$description": "Reduced-motion fallback for critical alerts, dense tables, and clinical state updates."
        },
        "fade": {
          "$value": {
            "duration": "{motion.duration.reduced.fade}",
            "delay": "{motion.duration.zero}",
            "timingFunction": "{motion.easing.linear}"
          },
          "$description": "Reduced-motion fallback (opacity only; strip translate/scale/bounce)."
        }
      },
      "productive": {
        "micro": {
          "$value": {
            "duration": "{motion.duration.productive.micro}",
            "delay": "{motion.duration.zero}",
            "timingFunction": "{motion.easing.productive.standard}"
          },
          "$description": "Color, border, and opacity feedback on clinical controls."
        },
        "control": {
          "$value": {
            "duration": "{motion.duration.productive.fast}",
            "delay": "{motion.duration.zero}",
            "timingFunction": "{motion.easing.productive.standard}"
          },
          "$description": "Toggles, chips, tabs, and filter pills."
        },
        "popoverEnter": {
          "$value": {
            "duration": "{motion.duration.productive.base}",
            "delay": "{motion.duration.zero}",
            "timingFunction": "{motion.easing.productive.enter}"
          },
          "$description": "Opening menus, inline EHR row expansion, and popovers."
        },
        "panelExit": {
          "$value": {
            "duration": "{motion.duration.productive.fast}",
            "delay": "{motion.duration.zero}",
            "timingFunction": "{motion.easing.productive.exit}"
          },
          "$description": "Closing clinical drawers, alerts, and modals (always faster than enter)."
        }
      },
      "expressive": {
        "reveal": {
          "$value": {
            "duration": "{motion.duration.expressive.base}",
            "delay": "{motion.duration.zero}",
            "timingFunction": "{motion.easing.expressive.standard}"
          },
          "$description": "Patient care-plan progress and onboarding transitions without bounce."
        },
        "milestoneStagger": {
          "$value": {
            "duration": "{motion.duration.expressive.base}",
            "delay": "{motion.duration.expressive.stagger}",
            "timingFunction": "{motion.easing.expressive.standard}"
          },
          "$description": "Secondary element following a milestone hero reveal."
        }
      }
    },
    "spring": {
      "$type": "transition",
      "$description": "DTCG-safe spring tokens. Top-level $value is a calibrated transition fallback; canonical spring physics live in $extensions['health.bramble.motion']. All springs fix mass=1 for cross-platform Compose parity.",
      "productive": {
        "control": {
          "$value": {
            "duration": "{motion.duration.productive.base}",
            "delay": "{motion.duration.zero}",
            "timingFunction": "{motion.easing.productive.standard}"
          },
          "$description": "Critically damped (0% overshoot) snap for interruptible clinical controls, toggles, and reordered list items.",
          "$extensions": {
            "health.bramble.motion": {
              "schemaVersion": "1.0.0",
              "model": "spring",
              "mass": 1,
              "stiffness": 900,
              "damping": 60,
              "initialVelocity": 0,
              "settleThreshold": 0.001,
              "maxDurationMs": 320,
              "tier": "productive",
              "reduceMotion": "{motion.transition.reduced.instant}"
            }
          }
        },
        "panel": {
          "$value": {
            "duration": "{motion.duration.productive.panel}",
            "delay": "{motion.duration.zero}",
            "timingFunction": "{motion.easing.productive.enter}"
          },
          "$description": "Critically damped (0% overshoot) physics for clinical drawers, sheets, and gesture-driven panels.",
          "$extensions": {
            "health.bramble.motion": {
              "schemaVersion": "1.0.0",
              "model": "spring",
              "mass": 1,
              "stiffness": 625,
              "damping": 50,
              "initialVelocity": 0,
              "settleThreshold": 0.001,
              "maxDurationMs": 400,
              "tier": "productive",
              "reduceMotion": "{motion.transition.reduced.fade}"
            }
          }
        }
      },
      "expressive": {
        "gentle": {
          "$value": {
            "duration": "{motion.duration.expressive.base}",
            "delay": "{motion.duration.zero}",
            "timingFunction": "{motion.easing.expressive.gentleOvershoot}"
          },
          "$description": "Mildly underdamped (~2.8% overshoot) spring for check-in confirmations and patient progress rings.",
          "$extensions": {
            "health.bramble.motion": {
              "schemaVersion": "1.0.0",
              "model": "spring",
              "mass": 1,
              "stiffness": 256,
              "damping": 24,
              "initialVelocity": 0,
              "settleThreshold": 0.001,
              "maxDurationMs": 650,
              "tier": "expressive",
              "reduceMotion": "{motion.transition.reduced.fade}"
            }
          }
        },
        "milestone": {
          "$value": {
            "duration": "{motion.duration.expressive.celebration}",
            "delay": "{motion.duration.zero}",
            "timingFunction": "{motion.easing.expressive.overshoot}"
          },
          "$description": "Warm underdamped (~4.6% overshoot) spring reserved for major patient milestones and recovery badges.",
          "$extensions": {
            "health.bramble.motion": {
              "schemaVersion": "1.0.0",
              "model": "spring",
              "mass": 1,
              "stiffness": 225,
              "damping": 21,
              "initialVelocity": 0,
              "settleThreshold": 0.001,
              "maxDurationMs": 720,
              "tier": "expressive",
              "reduceMotion": "{motion.transition.reduced.fade}"
            }
          }
        }
      }
    }
  }
}
```

> **Note on mode switching:** If you later adopt the **DTCG 2025.10 Resolver Module**, you can keep the exact same semantic token names and swap in a reduced-motion modifier set automatically at build time rather than referencing `motion.transition.reduced.*` explicitly.

---

### 3. How to Export Springs Safely Across Web, iOS, and Android

**Store only `{ mass, stiffness, damping, initialVelocity, settleThreshold, maxDurationMs }` in JSON.** Never hand-author SwiftUI `response`/`dampingFraction`, Compose `dampingRatio`, or CSS `linear()` stops alongside them — compute them at build time so platforms cannot drift.

#### Shared derived invariants
$$\omega_0 = \sqrt{\frac{k}{m}}, \qquad \zeta = \frac{c}{2\sqrt{km}}$$

| Token | `m` | `k` | `c` | $\zeta$ (damping ratio) | Peak overshoot | iOS `response` ($2\pi/\omega_0$) | Fallback CSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `spring.productive.control` | 1 | 900 | 60 | `1.00` (critical) | `0.0%` | `0.209s` | `220ms cubic-bezier(0.2, 0, 0, 1)` |
| `spring.productive.panel` | 1 | 625 | 50 | `1.00` (critical) | `0.0%` | `0.251s` | `280ms cubic-bezier(0.16, 1, 0.3, 1)` |
| `spring.expressive.gentle` | 1 | 256 | 24 | `0.75` (low bounce) | `~2.8%` | `0.393s` | `380ms cubic-bezier(0.25, 1.25, 0.5, 1)` |
| `spring.expressive.milestone` | 1 | 225 | 21 | `0.70` (warm) | `~4.6%` | `0.419s` | `480ms cubic-bezier(0.34, 1.35, 0.64, 1)` |

#### Platform mapping rules
- **Web (JS physics runtimes — e.g., Motion, React Spring):** Emit `{ type: "spring", mass: m, stiffness: k, damping: c, velocity: initialVelocity }` directly.
- **Web (pure CSS / WAAPI):** Sample the damped harmonic oscillator numerically until displacement and velocity stay within `settleThreshold` (clamped at `maxDurationMs`) to emit a `linear(...)` easing + settling duration. Keep the DTCG `$value` `cubic-bezier(...)` as the progressive fallback for older browsers and emails/webviews.
- **iOS (SwiftUI iOS 17+ / Core Animation):**
  - Prefer `Spring(mass: m, stiffness: k, damping: c)` (direct 1:1 mapping; also matches `CASpringAnimation`).
  - If targeting legacy `.spring(response:dampingFraction:)`: `response = 2π * sqrt(m / k)` and `dampingFraction = c / (2 * sqrt(k * m))`.
  - If targeting `.spring(duration:bounce:)` (iOS 17+): `duration = response`, `bounce = 1 - ζ` (for `ζ ≤ 1`).
- **Android (Jetpack Compose / `SpringForce`):**
  - Compose's `spring(dampingRatio, stiffness)` **assumes `mass = 1`**. Keeping `mass = 1` across all tokens gives an exact 1:1 mapping: `spring(dampingRatio = ζ, stiffness = k)` (`0.75f` even matches `Spring.DampingRatioLowBouncy` directly).
  - If an exception ever sets `mass ≠ 1`, normalize during export: `stiffnessOut = k / m` and `dampingRatioOut = c / (2 * sqrt(k * m))`.

---

### 4. Healthcare & Design Ops Safety Guardrails

1. **Enforce CI bounds on `$extensions["health.bramble.motion"]`:**
   - Validate with JSON Schema (and fail builds on unknown `$type` values like `"spring"`).
   - Require `mass === 1`, `stiffness > 0`, `damping > 0`, and `maxDurationMs` present on every spring.
   - Lock **`tier: "productive"`** to `ζ === 1.0` (exact critical damping, zero overshoot).
   - Lock **`tier: "expressive"`** to `0.65 ≤ ζ ≤ 1.0` (peak overshoot stays under `~6.8%` — warm, never cartoonish or vestibular-triggering). Reject `ζ > 1.0` (sluggish overdamping).
2. **Require an explicit reduced-motion contract on every spring:**
   - Every token must point `reduceMotion` to a valid `transition` token (never undefined).
   - Wire all three platforms to disable translation, scale, and bounce when the OS setting is active:
     - Web: `prefers-reduced-motion: reduce`
     - iOS: `UIAccessibility.isReduceMotionEnabled` (SwiftUI `\.accessibilityReduceMotion`)
     - Android: animator duration scale `0` (via `Settings.Global.ANIMATOR_DURATION_SCALE` / Compose motion-duration scale checks)
3. **Bound tail-drag (`settleThreshold` + `maxDurationMs`):**
   - Underdamped springs asymptotically approach rest and can linger for hundreds of milliseconds past visual stillness, causing flaky E2E tests and delayed screen-reader focus handoffs. Sample and clamp using `settleThreshold` (e.g., `0.001`) and `maxDurationMs`.
4. **Never gate clinical state on animation callbacks:**
   - Critical alerts (drug interactions, abnormal labs, order submissions) and data commits must update immediately and stay usable if an animation is interrupted or disabled. Critically damped springs excel in clinical UIs precisely because they preserve velocity and retarget smoothly during rapid clinician input without restarting.
5. **Confirm tooling preservation:**
   - Verify your token transformer (e.g., Style Dictionary v4+, Tokens Studio, or custom scripts) passes `$extensions["health.bramble.motion"]` intact through alias resolution instead of flattening springs down to only their `transition` fallback.
