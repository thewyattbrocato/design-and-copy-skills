*Assumptions & dating: Assuming the private Discord is strictly internal to the 4-person studio and the Steam page targets global storefronts (including the U.S. and EU). Policy and vendor checkpoints below are summarized as of late 2026—re-verify current Midjourney and Steam terms before launch.*

---

### 1. Commercial Tier: What Applies to Bramblewood

- **Midjourney revenue threshold:** Midjourney requires a paid plan for commercial use, and mandates **Pro or Mega** seats only once an organization exceeds **$1,000,000 USD in gross annual revenue**.
- **Where Bramblewood stands:** At **$180K gross annual revenue**, you are well below the $1M threshold—meaning **Pro is not legally required for commercial use** (Basic or Standard covers commercial rights at your revenue level).
- **Why keeping Midjourney Pro is still the right call:** Pro includes **Stealth Mode** (private generation). On Basic or Standard, your prompts and outputs appear on Midjourney’s public gallery/feeds by default, which would expose unreleased character concepts and capsule drafts.
- **What the paid plan does *not* give you:** Commercial permission is separate from **exclusivity** (Midjourney does not stop competitors from generating similar textures), **copyright ownership**, and **IP indemnity** (Midjourney Pro carries no enterprise IP indemnification, so Bramblewood bears the risk if prompts or uploaded references mimic third-party IP).

---

### 2. Copyrightability: What Can vs. Cannot Be Copyrighted

Under U.S. Copyright Office (USCO) *Part 2: Copyrightability* guidance (January 2025), text prompts—no matter how detailed or iterative—do not establish human authorship.

| Asset / Layer | Copyrightable in the U.S.? | Why |
|---|---|---|
| **Raw Midjourney character thumbnails** (Discord) | **No** | Purely machine-generated from prompts; no human authorship. |
| **Raw AI background textures** (in isolation) | **No** | Unmodified generative pixels cannot be claimed or enforced on their own. |
| **Original hand-drawn character illustrations** | **Yes** | Perceptible, wholly human-authored artistic expression. |
| **Custom title typography** | **Yes (artistic lettering) / Trademark** | Original graphic lettering can qualify for copyright (though short titles/basic letterforms alone do not; game titles and logos are primarily protected via **trademark**). |
| **Human overpainting & composite layout** | **Yes (human additions & arrangement only)** | Substantial manual painting, lighting, integration, and creative selection/arrangement over the AI background qualify—provided modifications clear the *de minimis* creativity bar (not trivial filter tweaks). |

**Recordkeeping rule:** Save layered source files (`.psd`, `.clip`, `.ai`) and version history that clearly separate the raw Midjourney background layer(s) from your manual overpainting, hand-drawn characters, and title typography. If you ever register the capsule art with the USCO, you must disclose the AI background textures and disclaim those unprotectable portions.

---

### 3. Provenance & Disclosure: Private Discord vs. Steam Store

Keep compliance proportionate to where each asset actually goes:

#### (a) Private Discord (internal-only character thumbnails)
- **Skip heavy compliance:** Do **not** build C2PA signing pipelines, add public AI disclosure labels, or seek legal/registration review for throwaway internal exploration.
- **Lightweight hygiene only:**
  - Keep **Stealth Mode** enabled in Midjourney Pro so unreleased concepts stay private.
  - Label or channel-tag them clearly as **internal-only / non-ship concepts** so raw AI thumbnails do not accidentally slip into public marketing or store assets.
  - Avoid prompting for recognizable third-party characters/brands or uploading copyrighted reference art if those concepts will guide final shippable designs.

#### (b) Steam Store Capsule Art (external commercial release)
- **Steam storefront disclosure (primary requirement):** Steam requires developers to complete its **AI-Generated Content Disclosure** in Steamworks for pre-generated AI assets used in the game or its store/marketing materials, which displays publicly on the store page. Accurately disclose that AI-generated background textures were painted over and composited with original hand-drawn characters and typography.
- **Metadata & provenance hygiene:**
  - Tag your archived/exported composite masters with **IPTC `digitalSourceType`** set to **`compositeWithTrainedAlgorithmicMedia`** (`http://cv.iptc.org/newscodes/digitalsourcetype/compositeWithTrainedAlgorithmicMedia`)—not `trainedAlgorithmicMedia`, which is for purely AI-generated images.
  - Avoid blanket metadata-stripping scripts (`exiftool -all=`, ImageMagick `-strip`, Sharp `.withMetadata(false)`) during export, as they wipe XMP, IPTC, and any C2PA manifests. Strip only sensitive local EXIF (e.g., private workstation paths/usernames or GPS) while preserving XMP, IPTC, ICC color profiles, and C2PA blocks. *(Steam’s CDN may still re-encode uploaded capsules, so keep tagged masters alongside your layered source files.)*
- **EU & California transparency rules (calibrated to indie game art):**
  - **EU AI regulations (Article 50, active August 2026):** Visible "deepfake" labeling targets realistic synthetic depictions of real people, places, objects, or events. For clearly stylized/fictional illustrated game art, Steam’s store-page disclosure is your main operational requirement; add an explicit visible label only if the capsule uses photorealistic depictions of real-world people, places, or events that could be mistaken for real photography.
  - **California AI transparency laws (SB 942 / AB 853 / SB 1000, operative August 2026):** Latent-provenance marking duties apply primarily to the AI provider (Midjourney). As a small studio deployer, simply preserve provider provenance metadata where present rather than intentionally stripping it.

---

### Next Steps

**Fix operationally now**
1. Keep Midjourney Pro’s **Stealth Mode** on for all studio work and tag Discord thumbnails as internal-only placeholders.
2. Archive layered source files (`.psd`/`.ai`) separating raw Midjourney textures from hand-drawn characters, manual overpaint, and typography.
3. Export Steam capsule masters with selective EXIF cleanup only (preserving XMP/IPTC `compositeWithTrainedAlgorithmicMedia` and any C2PA data) and complete Steam’s store-page AI disclosure accurately.
4. Double-check prompts and final capsule art for unintended similarity to third-party characters, brands, or identifiable real people.

**Escalate to legal counsel (only if needed)**
- If Bramblewood plans to **register the capsule art with the U.S. Copyright Office** (to draft the required AI disclaimer cleanly) or **register the game title/logo as a trademark** (for clearance and filing).
