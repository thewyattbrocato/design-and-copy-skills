### Decision summary

| Badge | Decision | Next step |
| :--- | :--- | :--- |
| **`summit.png`** | **Approve (ship as-is)** | Bundle now and use as the style/export reference. |
| **`anchor.png`** | **Hold — fix & re-export** | Remove the white/gray edge fringe and baked drop shadow, add safe bottom padding (regenerate only if source is missing and cleanup harms the gold rim). |
| **`flame.png`** | **Reject — regenerate** | Replace with a true RGBA PNG (no baked checkerboard). Only re-export instead if the clean transparent source file already exists. |
| **`feather.png`** | **Hold — patch in place** | Repair the ~25% opacity hole inside the ivory plume without touching the outer edges; do not regenerate. |

---

### Per-badge details

#### 1. `summit.png` — Approve
* **Why:** Passes technical format (RGBA, `alpha = 0` outside), visual checks on both `#F8F9FA` and `#181A1F`, and matches the enamel-pin style.
* **Next step:**
  * Bundle into the app as-is (optional: lossless PNG optimization that preserves exact RGBA alpha values).
  * Use its dimensions, visual scale/padding inside the 512×512 frame, and export settings as the baseline for the other three badges.

#### 2. `anchor.png` — Hold (fix & re-export)
* **Why:** Fails on two separate issues masked by white previewing: a 2–3 px light matte halo on `#181A1F`, and a baked soft drop shadow clipped flat against the bottom edge of the canvas.
* **Next step:**
  1. **Drop the baked shadow.** Remove it in the source file and let the app apply theme-aware shadows in code if needed.
  2. **Clean the outer halo.** Re-export with true un-matted alpha (straight alpha, not matted against white). If working only from the flat PNG, defringe / contract the alpha edge by 1–3 px and re-smooth without eating into the gold border.
  3. **Add safe margin & recenter.** Keep transparent padding (`alpha = 0`) on all four sides—matching `summit.png`'s optical bounds—so nothing touches or clips against the bottom edge.
  4. **Fallback:** If there is no layered source and removing the shadow/fringe visibly damages the gold border or anti-aliasing, regenerate `anchor.png` cleanly with no drop shadow and explicit margin.
  5. **Re-check** on `#F8F9FA` and `#181A1F` before bundling.

#### 3. `flame.png` — Reject (regenerate)
* **Why:** It is an RGB PNG with no alpha channel and a fake transparency checkerboard baked into the pixels. Keying out baked gray squares reliably without jagged edges or damaged flame/enamel highlights is not worth the risk or effort.
* **Next step:**
  1. First confirm with the designer whether a clean, transparent source/original file exists (in case this file was accidentally saved as a flattened preview or screenshot). If so, re-export directly as an **RGBA PNG**.
  2. Otherwise, **regenerate** as a true RGBA PNG with genuine transparency (`alpha = 0` outside), matching `summit.png`'s enamel-pin style, safe padding, and no baked shadow.
  3. **Verify the file metadata** explicitly (must be RGBA / color type 6 with an alpha channel) plus both card themes before bundling.

#### 4. `feather.png` — Hold (patch in place)
* **Why:** Outer silhouette, edges, and transparency already pass on both surfaces. Regenerating risks introducing new fringe or padding regressions for a tiny isolated defect.
* **Next step:**
  1. Double-check the hole isn't an intended cutout (assuming accidental as noted).
  2. **Patch the interior only:** fill the damaged region with matching ivory RGB (flat fill if uniform, or clone/sample neighboring shading if textured) and set those interior pixels to **100% opacity (`alpha = 255`)**—or place a matching opaque ivory backing patch directly underneath the hole so the existing outer alpha mask stays untouched.
  3. **Scan the rest of the interior** to confirm no other stray semi-transparent pixels remain, then re-verify on both `#F8F9FA` and `#181A1F`.

---

### Quick QA gate to prevent repeats
White-only inspection missed all three defects (light halos blend into white, clipped faint shadows fade on white, baked checkerboards get mistaken for editor transparency, and ivory holes look subtle on white). Before designer approval on future badges, require:
1. **File check:** 512×512 **RGBA** PNG, border/corner pixels all `alpha = 0`, no baked drop shadows, and uniform optical padding matching `summit.png`.
2. **Three-background review:** `#F8F9FA`, `#181A1F`, and a loud solid test backing (e.g., `#FF00FF` magenta) so both pale edge fringes and small interior alpha holes stand out immediately.
