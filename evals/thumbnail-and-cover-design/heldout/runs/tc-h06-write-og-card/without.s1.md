# Production Brief: `pgdiff` v1.0 Launch Open Graph Card

**Deliverable:** One static Open Graph link-preview card (`pgdiff-v1-og.png`) for the `pgdiff` v1.0 launch post, shared on **Slack, LinkedIn, X**, and embedded in the **newsletter archive**.

**Goal:** Communicate what `pgdiff` is and why this link matters (`v1.0`) in under a second—even when scaled down to a ~360 px Slack unfurl or archive thumbnail—using only verified launch facts.

---

## 1. Canvas & Technical Specs

| Item | Spec |
| :--- | :--- |
| **Dimensions** | `1200 × 630 px` (`1.91:1`) |
| **Safe area** | `80 px` margin on all sides (`1040 × 470 px` inner frame). Keeps text safe from X's ~`2:1` vertical crop and rounded corners. Keep the **bottom-left corner** clear of critical text/badges (X can overlay a small domain pill there). |
| **Format & weight** | sRGB **PNG** (crisper than JPEG for type/terminal edges; safer than WebP across scrapers and email/archive tools). Target **≤ 500 KB** (hard ceiling `< 5 MB`). Do not ship SVG as `og:image`. |
| **Naming / caching** | Versioned filename (e.g., `pgdiff-v1-og.png`); bump filename if updating after launch to bust Slack/LinkedIn/X caches. |

---

## 2. Approved On-Card Copy

Keep copy to three short tiers so nothing shrinks below readable size at ~360 px width. **Use only the provided facts below—no invented claims, metrics, stars, license tags, dates, install commands, or URLs.**

- **Lockup:** `pgdiff` + `v1.0` pill/badge
- **Headline:** `Preview Postgres schema diffs before you deploy.`
- **Supporting line:** `Free, open-source CLI`

**Exclude from the card:** body paragraphs, bullet lists, clickable-looking CTA buttons ("Read more"), domains/URLs (platforms already show the link bar), and social-proof badges not supplied here.

---

## 3. Layout, Visual & Typography Direction

- **Structure:** Two-column asymmetric split inside the safe area:
  - **Left (~52–58%):** `pgdiff` + `v1.0` lockup, headline (2–3 tight lines, no orphan words), supporting line.
  - **Right (~42–48%):** Minimal, high-contrast terminal panel showing a **real, short `pgdiff` v1.0 diff snippet** (`3–5` lines max, `≤ 28` characters per line). Insert `[TBD: real pgdiff v1.0 output]`—do not fabricate CLI flags or output. Keep it simple enough to read as a "schema diff" cue at thumbnail width.
- **Type scale (at `1200 × 630`):**
  - `pgdiff` wordmark: `96–112 px` bold sans or mono
  - `v1.0` badge: `28–34 px` (clear tag, never tiny superscript)
  - Headline: `42–48 px`
  - Supporting line: `26–30 px`
  - Diff snippet: `22–26 px` monospace
  - *Font families:* `[TBD: brand display + monospace tokens]`
- **Color & contrast:**
  - Single polarity (`[TBD: brand palette]`—dark slate suits a CLI tool well and stands out on light feeds, or light neutral with a dark terminal block).
  - Add a subtle `1 px` edge keyline (`8–12%` opacity contrast against the card background) so the card boundary stays crisp in both **dark mode** (Slack/X) and **light mode** (LinkedIn/newsletter archive).
  - Target **≥ 7:1** contrast for headline/`pgdiff` and **≥ 4.5:1** for supporting text and diff lines.
  - Do not signal additions/removals by color alone—always include visible `+` / `−` prefixes for color-blind safety.

---

## 4. Channel Requirements

| Channel | Key Constraint to Design/Test For |
| :--- | :--- |
| **Slack** | Often unfurls narrowly (`~360 px` wide) in light and dark mode; rounded corners. Confirm lockup and headline stay sharp at `360 px`. |
| **LinkedIn** | Light-background feed with title/domain strip below the image. Ensure card edges separate cleanly from white; avoid echoing the exact `og:title` word-for-word if unnecessary. |
| **X** | Requires `twitter:card="summary_large_image"`. Account for slight vertical crop (`~2:1`), rounded corners, and bottom-left domain-overlay clearance. |
| **Newsletter archive** | Image may appear standalone in grids (`300–400 px` wide) or wide embeds (`700–1200 px`) without `og:description` beside it. Card must make sense on its own; `alt` text carries the full summary. |

---

## 5. Required Deliverables & Metadata

1. **Master PNG:** `pgdiff-v1-og.png` (`1200 × 630`, sRGB, ≤ 500 KB).
2. **Editable source file:** `[Figma / HTML-to-image template]` structured so future releases only swap the version badge and real diff snippet.
3. **HTML metadata to wire on the launch post:**
   - `og:image` (absolute HTTPS URL — `[TBD]`), `og:image:width="1200"`, `og:image:height="630"`, `og:image:type="image/png"`
   - `og:image:alt` & `twitter:image:alt`: `"pgdiff v1.0 launch card: a free, open-source CLI that previews Postgres schema diffs before you deploy, with a terminal diff preview."` *(update to match final snippet)*
   - `twitter:card="summary_large_image"`, `twitter:image` (same URL as `og:image`)
   - Pair with concise `og:title` and `og:description` so card + metadata complement rather than duplicate verbatim.

---

## 6. Pre-Ship QA Checklist

- [ ] **360 px thumbnail test:** `pgdiff`, `v1.0`, and headline read cleanly on both white and dark UI backgrounds (`#FFFFFF` and dark slate).
- [ ] **Crop & overlay test:** Center `1200 × 600` crop and rounded corners clip zero text; bottom-left corner stays clear of X's domain pill.
- [ ] **Honesty & accuracy check:** Placeholder diff replaced with real `pgdiff` v1.0 output; only approved facts appear.
- [ ] **Contrast & accessibility:** Primary ≥ 7:1, secondary ≥ 4.5:1, `+`/`−` glyphs included, `alt` text verified.
- [ ] **Live unfurl check:** Confirm render on Slack, LinkedIn Post Inspector, X preview, and the newsletter archive page.

---

## 7. Open Inputs Needed Before Production

- Brand tokens: logo/mark (if any), palette hexes, display + monospace fonts
- One real, short (`3–5` line) `pgdiff` v1.0 terminal diff output
- Final launch post URL / hosting domain and finalized `og:title` / `og:description`
