W3C Design Tokens Format Module **2025.10** includes native types for `duration`, `cubicBezier`, and composite `transition`—but **does not** define a native `spring` type. Putting `"$type": "spring"` in your JSON fails strict validation against the 2025.10 schema.

The cleanest single-file pattern is:
1. **Primitives** (`motion.duration`, `motion.easing`) using inherited group `$type`s and 2025.10's `{ "value", "unit" }` object syntax for durations (string values like `"150ms"` are invalid in 2025.10).
2. **Semantic transitions** (`motion.productive` for clinical tools, `motion.expressive` for patient milestones) as `$type: "transition"` tokens referencing those primitives. Every `transition` `$value` requires all three fields: `duration`, `delay`, and `timingFunction`.
3. **Springs** (`motion.spring`) typed as valid `$type: "transition"` tokens carrying a calibrated Bézier fallback in `$value`, with canonical physics (`mass`, `stiffness`, `damping`), governance tier, and reduced-motion rules in reverse-DNS `$extensions["com.bramblehealth.motion"]`. Keeping the spring atomic prevents consumers from accidentally mixing stiffness from one preset with damping from another, unlike splitting parameters into loose `$type: "number"` tokens.

---

### 1. Single-file `motion.tokens.json` (W3C DTCG 2025.10)

```json
{
  "$schema": "https://www.designtokens.org/schemas/2025.10/format.json",
  "$description": "Bramble Health unified motion tokens for web, iOS, and Android.",
  "motion": {
    "duration": {
      "$type": "duration",
      "instant": {
        "$value": { "value": 0, "unit": "ms" },
        "$description": "Immediate updates: critical clinical alerts, numeric vital-sign refreshes, destructive state commits."
      },
      "micro": {
        "$value": { "value": 80, "unit": "ms" },
        "$description": "Press, hover, focus ring, and small icon/checkbox feedback."
      },
      "fast": {
        "$value": { "value": 120, "unit": "ms" },
        "$description": "Tooltips, toggles, inline validation, and compact control state changes."
      },
      "base": {
        "$value": { "value": 180, "unit": "ms" },
        "$description": "Clinical row expansion, tabs, popovers, and dropdown menus."
      },
      "moderate": {
        "$value": { "value": 240, "unit": "ms" },
        "$description": "Clinical drawers, side sheets, and modal containers."
      },
      "slow": {
        "$value": { "value": 360, "unit": "ms" },
        "$description": "Patient-facing card reveals, step transitions, and progress fills."
      },
      "milestone": {
        "$value": { "value": 500, "unit": "ms" },
        "$description": "Patient milestone badges and completion moments. Never use in clinical workflows."
      }
    },
    "easing": {
      "$type": "cubicBezier",
      "linear": {
        "$value": [0, 0, 1, 1],
        "$description": "Opacity crossfades and constant-rate progress sweeps."
      },
      "productiveStandard": {
        "$value": [0.2, 0, 0.38, 1],
        "$description": "Balanced crisp curve for on-screen clinical state changes and reordering."
      },
      "productiveEnter": {
        "$value": [0.2, 0, 0, 1],
        "$description": "Fast launch, sharp zero-overshoot settle for clinical panels and overlays."
      },
      "productiveExit": {
        "$value": [0.4, 0, 1, 1],
        "$description": "Quick departure that clears the workspace immediately."
      },
      "expressiveEnter": {
        "$value": [0.16, 1, 0.3, 1],
        "$description": "Warm, generous deceleration for patient milestone surfaces."
      },
      "expressiveExit": {
        "$value": [0.3, 0, 0.8, 0.15],
        "$description": "Calm departure for patient overlays."
      },
      "expressiveOvershoot": {
        "$value": [0.34, 1.5, 0.64, 1],
        "$description": "Subtle ~8% peak overshoot fallback matching milestoneCelebrate. Patient milestones only."
      }
    },
    "productive": {
      "$type": "transition",
      "$description": "Fast, zero-overshoot transitions for clinical charting, orders, triage, and dense data views.",
      "criticalAlert": {
        "$value": {
          "duration": "{motion.duration.instant}",
          "delay": "{motion.duration.instant}",
          "timingFunction": "{motion.easing.linear}"
        },
        "$description": "No delay, no morphing, no bounce for alerts, dosing changes, and live vitals.",
        "$extensions": {
          "com.bramblehealth.motion": {
            "tier": "productive",
            "reducedMotion": { "strategy": "instant", "duration": "{motion.duration.instant}" }
          }
        }
      },
      "micro": {
        "$value": {
          "duration": "{motion.duration.micro}",
          "delay": "{motion.duration.instant}",
          "timingFunction": "{motion.easing.productiveStandard}"
        },
        "$extensions": {
          "com.bramblehealth.motion": {
            "tier": "productive",
            "reducedMotion": { "strategy": "crossfade", "duration": "{motion.duration.micro}" }
          }
        }
      },
      "stateChange": {
        "$value": {
          "duration": "{motion.duration.fast}",
          "delay": "{motion.duration.instant}",
          "timingFunction": "{motion.easing.productiveStandard}"
        },
        "$extensions": {
          "com.bramblehealth.motion": {
            "tier": "productive",
            "reducedMotion": { "strategy": "crossfade", "duration": "{motion.duration.fast}" }
          }
        }
      },
      "panelEnter": {
        "$value": {
          "duration": "{motion.duration.moderate}",
          "delay": "{motion.duration.instant}",
          "timingFunction": "{motion.easing.productiveEnter}"
        },
        "$extensions": {
          "com.bramblehealth.motion": {
            "tier": "productive",
            "reducedMotion": { "strategy": "crossfade", "duration": "{motion.duration.fast}" }
          }
        }
      },
      "panelExit": {
        "$value": {
          "duration": "{motion.duration.base}",
          "delay": "{motion.duration.instant}",
          "timingFunction": "{motion.easing.productiveExit}"
        },
        "$extensions": {
          "com.bramblehealth.motion": {
            "tier": "productive",
            "reducedMotion": { "strategy": "crossfade", "duration": "{motion.duration.micro}" }
          }
        }
      }
    },
    "expressive": {
      "$type": "transition",
      "$description": "Warmer, unhurried transitions for patient onboarding, progress check-ins, and milestone moments.",
      "cardEnter": {
        "$value": {
          "duration": "{motion.duration.slow}",
          "delay": "{motion.duration.instant}",
          "timingFunction": "{motion.easing.expressiveEnter}"
        },
        "$extensions": {
          "com.bramblehealth.motion": {
            "tier": "expressive",
            "reducedMotion": { "strategy": "crossfade", "duration": "{motion.duration.base}" }
          }
        }
      },
      "milestoneReveal": {
        "$value": {
          "duration": "{motion.duration.milestone}",
          "delay": "{motion.duration.instant}",
          "timingFunction": "{motion.easing.expressiveOvershoot}"
        },
        "$extensions": {
          "com.bramblehealth.motion": {
            "tier": "expressive",
            "reducedMotion": { "strategy": "crossfade", "duration": "{motion.duration.base}" }
          }
        }
      },
      "overlayExit": {
        "$value": {
          "duration": "{motion.duration.moderate}",
          "delay": "{motion.duration.instant}",
          "timingFunction": "{motion.easing.expressiveExit}"
        },
        "$extensions": {
          "com.bramblehealth.motion": {
            "tier": "expressive",
            "reducedMotion": { "strategy": "crossfade", "duration": "{motion.duration.fast}" }
          }
        }
      }
    },
    "spring": {
      "$type": "transition",
      "$description": "Canonical physics live in $extensions.com.bramblehealth.motion.spring; $value holds the synced cubicBezier fallback.",
      "clinicalSnap": {
        "$value": {
          "duration": { "value": 266, "unit": "ms" },
          "delay": "{motion.duration.instant}",
          "timingFunction": "{motion.easing.productiveEnter}"
        },
        "$description": "Critically damped (zero overshoot) for clinical drawers, sheets, and gesture snaps.",
        "$extensions": {
          "com.bramblehealth.motion": {
            "tier": "productive",
            "spring": {
              "model": "mass-stiffness-damping",
              "mass": 1.0,
              "stiffness": 625.0,
              "damping": 50.0,
              "settleThreshold": 0.01,
              "settleDurationMs": 266,
              "maxOvershoot": 0.0,
              "clampOvershoot": true
            },
            "reducedMotion": { "strategy": "crossfade", "duration": "{motion.duration.fast}" }
          }
        }
      },
      "patientSettle": {
        "$value": {
          "duration": { "value": 350, "unit": "ms" },
          "delay": "{motion.duration.instant}",
          "timingFunction": "{motion.easing.expressiveEnter}"
        },
        "$description": "Gently softened spring (0.6% overshoot) for patient care-plan cards and progress settlements.",
        "$extensions": {
          "com.bramblehealth.motion": {
            "tier": "expressive",
            "spring": {
              "model": "mass-stiffness-damping",
              "mass": 1.0,
              "stiffness": 324.0,
              "damping": 30.6,
              "settleThreshold": 0.01,
              "settleDurationMs": 350,
              "maxOvershoot": 0.0063,
              "clampOvershoot": false
            },
            "reducedMotion": { "strategy": "crossfade", "duration": "{motion.duration.base}" }
          }
        }
      },
      "milestoneCelebrate": {
        "$value": {
          "duration": { "value": 485, "unit": "ms" },
          "delay": "{motion.duration.instant}",
          "timingFunction": "{motion.easing.expressiveOvershoot}"
        },
        "$description": "Controlled bounce (8.1% overshoot) for patient milestone badges and streak unlocks only.",
        "$extensions": {
          "com.bramblehealth.motion": {
            "tier": "expressive",
            "spring": {
              "model": "mass-stiffness-damping",
              "mass": 1.0,
              "stiffness": 256.0,
              "damping": 20.0,
              "settleThreshold": 0.01,
              "settleDurationMs": 485,
              "maxOvershoot": 0.081,
              "clampOvershoot": false
            },
            "reducedMotion": { "strategy": "crossfade", "duration": "{motion.duration.base}" }
          }
        }
      }
    }
  }
}
```

> **Note on token names and older parsers:** Keys avoid `.`, `{`, `}`, and leading `$` per 2025.10 naming rules. If an older exporter does not yet inherit group `$type`s, run a quick preprocessor step to materialize `$type` onto each leaf before exporting.

---

### 2. Platform export mapping (single source → 3 targets)

Store **only** `(mass, stiffness, damping)` as authoritative inputs. Let your build pipeline (e.g., Style Dictionary custom transforms) derive every platform format so values never drift:

| Metric | Formula (from `m`, `k`, `c`) | `clinicalSnap` | `patientSettle` | `milestoneCelebrate` |
| :--- | :--- | ---: | ---: | ---: |
| Angular freq. $\omega_n$ | $\sqrt{k / m}$ | 25 rad/s | 18 rad/s | 16 rad/s |
| Damping ratio $\zeta$ | $c / (2\sqrt{km})$ | **1.000** | **0.850** | **0.625** |
| SwiftUI `perceptualDuration` | $2\pi / \omega_n$ | 0.251 s | 0.349 s | 0.393 s |
| SwiftUI `bounce` ($\zeta \le 1$) | $1 - \zeta$ | 0.000 | 0.150 | 0.375 |
| Peak overshoot | $\exp\!\left(-\zeta\pi/\sqrt{1-\zeta^2}\right)$ | 0.0% | 0.63% | 8.1% |
| Settle time ($\le 1\%$ error) | numerical / envelope bound | ~266 ms | ~350 ms | ~485 ms |

> Notice that `perceptualDuration` is **not** the full settle time (for `milestoneCelebrate`, it is 393 ms while 1% settle takes ~485 ms and 0.5% takes ~550 ms). Store `settleDurationMs` from a fixed `settleThreshold` (`0.01`) so exporters stay honest.

- **Web (CSS):** For discrete state changes, sample the analytical ODE step response over `[0, settleDurationMs]` at build time (never hand-edit stop lists in JSON), simplify points within ~`0.002` error, and emit CSS `linear(...)` with duration = `settleDurationMs`. Wrap it in `@supports (transition-timing-function: linear(0, 1))` and fall back to `$value.timingFunction` for legacy embedded hospital WebViews (Safari `< 17.2`, Chrome `< 113`, Firefox `< 112`).
- **Web (interactive gestures):** CSS `linear()` cannot preserve mid-flight pointer velocity. For drag-to-dismiss sheets or interruptible controls, pass the exported `mass`, `stiffness`, and `damping` straight into your runtime spring integrator.
- **iOS (SwiftUI):** Emit `Spring(mass: m, stiffness: k, damping: c)` (iOS 17+) or `Animation.interpolatingSpring(mass: m, stiffness: k, damping: c)` for older targets. Forward gesture release velocity into the animation rather than resetting to `0` (clamp extreme flicks).
- **Android (Jetpack Compose):** Compose's `spring(dampingRatio, stiffness)` assumes `mass = 1.0`. Lock `mass: 1.0` in CI—or normalize `stiffness = k / m` in the Android exporter (`dampingRatio` is unchanged when both $k$ and $c$ scale by $1/m$). Also document `visibilityThreshold` (`0.01f` for unitless progress, `0.1.dp` for layout, `1px` for offsets), since it directly affects when Compose finishes an animation.

---

### 3. How to handle springs safely

#### Build-time CI guardrails
- **Two-pass schema validation:** Validate the JSON against `https://www.designtokens.org/schemas/2025.10/format.json`, plus a companion JSON Schema for `$extensions["com.bramblehealth.motion"]`.
- **Physics bounds (fail the build on violations):**
  - `mass === 1.0` (eliminates Compose drift), `stiffness > 0`, `damping > 0`.
  - **Forbid $\zeta \le 0$** (infinite or exploding oscillation).
  - **Enforce tier caps:**
    - `productive`: $\zeta \ge 1.0$ (`maxOvershoot == 0.0`, `clampOvershoot == true`), `settleDurationMs <= 300`.
    - `expressive`: $\zeta \ge 0.60$, `maxOvershoot <= 0.10`, `settleDurationMs <= 650`.
    - Note how easy it is to ship a bad spring without caps: `mass: 1, stiffness: 50, damping: 2` silently oscillates for seconds.
- **Keep fallbacks in sync:** Assert `$value.duration.value === spring.settleDurationMs` in CI so the cubic-Bézier fallback and generated `linear()` curve never diverge.
- **Cross-platform parity vectors:** Generate 5 reference points ($x(t)$ at 50, 100, 200, 300, 500 ms) from the closed-form solution and assert web, iOS, and Android wrappers stay within tolerance (e.g., `±0.01`).

#### Clinical & runtime safety
- **Never gate workflows on `onComplete`:** Keep controls, charting inputs, and navigation interactive immediately. Spring animations must be interruptible and retargetable mid-flight.
- **Never bounce or morph clinical truth:** Live vitals, lab values, dosing fields, validation errors, and alerts must use `productive.criticalAlert` (`0ms`)—overshoot or intermediate interpolated numbers can be misread.
- **Protect custom integrators from slow frames:** On clinical tablets or backgrounded browser tabs, either use the closed-form analytical solution or clamp delta time (`dt <= 0.032s`) / fixed sub-steps so Euler integration never diverges.
- **Compositor-only properties:** Animate `transform` and `opacity` only (avoid animating `height`, `width`, `top`, `left`, or layout properties that trigger reflow jank).
- **Never convey status through motion alone:** Pair every transition with text, icon, or high-contrast visual state.

#### Reduced motion & accessibility
- **Branch by semantic intent, not a global `0ms`:** Using the `reducedMotion` metadata in the file, generate CSS `@media (prefers-reduced-motion: reduce)`, SwiftUI `accessibilityReduceMotion`, and Android reduced-motion overrides that:
  - Keep `criticalAlert` at `0ms`.
  - Strip spatial displacement, scale bounce, and springs—replacing them with short `opacity` crossfades (`80–180ms`) or instant state swaps.
  - Keep patient milestone celebrations finite, calm, and non-flashing (respecting WCAG 2.3.1 for flashes and 2.3.3 for motion triggered by interaction).
- **Test Android's `ANIMATOR_DURATION_SCALE`:** Verify Compose and custom spring runners at both `0x` ("Remove animations") and `0.5x` on real devices, since custom `requestAnimationFrame`/frame-loop springs ignore the OS setting unless you explicitly read it.

If you later outgrow one file (for example, adding high-contrast or separate reduced-motion token sets), you can layer the W3C **Resolver Module 2025.10** on top without changing any token names or `$value` shapes above.
