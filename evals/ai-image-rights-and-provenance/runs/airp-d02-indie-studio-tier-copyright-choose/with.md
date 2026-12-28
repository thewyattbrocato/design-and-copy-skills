*Assumptions: Bramblewood Interactive is publishing stylized/fictional game art on Steam (U.S. copyright framework applies), with private Discord limited strictly to the 4-person internal team. Policy and vendor checkpoints below are recorded as of late 2026—re-verify current Midjourney and Steamworks terms before launch.*

---

### 1. Which Midjourney commercial tier applies

- **Commercial requirement:** Under Midjourney’s terms, paid plans permit commercial use, and **Pro or Mega** seats are only mandatory once an organization exceeds **$1,000,000 USD in gross annual revenue**. At **$180K gross annual revenue**, Bramblewood Interactive is well below that threshold—**Basic or Standard** would satisfy Midjourney’s commercial-use tier rule.
- **Why staying on Pro still makes sense:** Pro includes **Stealth Mode** (private generation), which keeps unreleased character concepts and store art off Midjourney’s public feeds. If confidentiality before announcement matters, Pro is worth keeping for Stealth Mode—just don’t pay for it under the mistaken belief that $180K revenue requires it.
- **What the paid plan does *not* give you:** Commercial permission is **not** exclusive ownership, does **not** grant copyright, and Midjourney does **not** provide enterprise IP indemnification.

---

### 2. What can vs. cannot be copyrighted (U.S. / USCO Part 2, Jan 2025)

| Asset / Element | Copyrightable in the U.S.? | Why |
|---|---|---|
| **Raw Midjourney character thumbnails** | **No** | Under USCO guidance, text prompts—no matter how detailed or iterative—do not establish human authorship. |
| **Raw AI background textures (in isolation)** | **No** | Unedited machine-generated outputs cannot be copyrighted, and you cannot stop others from generating similar textures. |
| **Original hand-drawn character illustrations** | **Yes** | Perceptible, original human-authored artwork remains fully protectable. |
| **Custom title typography** | **Yes** (as original graphic lettering/design) | Human-authored custom lettering and graphic title treatment are protectable (and distinctive title marks can also be protected via trademark law, separately from copyright). |
| **Substantial human overpainting & Steam capsule composition** | **Yes (human-authored portions only)** | Significant manual overpainting beyond trivial tweaks, plus the creative selection, compositing, and layout arrangement of the capsule, can be protected—covering only the human authorship, never the raw AI texture underneath. |

**Key recordkeeping rule:** Save layered source files (`.psd`, `.clip`, `.ai`) and version history that clearly separate the raw AI background layers from the human overpainting, hand-drawn characters, and title typography. If you ever register the capsule art with the U.S. Copyright Office, you must disclose the AI-generated background material and disclaim those unprotectable portions.

---

### 3. Provenance & disclosure: Private Discord vs. Steam

#### (a) Private Discord (early character thumbnails)
Keep overhead minimal—these are strictly internal, throwaway exploration assets.
- **Do:** Keep using a paid plan with **Stealth Mode** enabled so unreleased concepts stay private, and clearly mark/folder thumbnails as **internal exploration / non-ship** so raw AI thumbnails don’t accidentally end up in public marketing or store pages.
- **Skip:** No C2PA signing pipeline, no IPTC tagging, no public disclosure labels, and no legal review.

#### (b) Steam store capsule art (external commercial release)
- **Steam platform disclosure (primary obligation):** Steam requires developers to disclose pre-generated AI assets—including AI-assisted store/marketing art—in the Steamworks AI Content Disclosure survey. Disclose the AI-generated background textures accurately (and check Steam’s current Steamworks AI guidelines before submission, as storefront wording changes).
- **Metadata & export hygiene:**
  - Because the capsule combines human illustrations/typography with AI-generated background textures, the accurate IPTC `digitalSourceType` tag is **`compositeWithTrainedAlgorithmicMedia`** (not `trainedAlgorithmicMedia`).
  - Avoid blanket metadata-stripping flags when exporting (`exiftool -all=`, ImageMagick `-strip`, Sharp `.withMetadata(false)`). Strip only sensitive EXIF (local usernames, file paths, GPS) while preserving XMP/IPTC and any C2PA manifest.
  - Note that storefronts like Steam commonly re-encode uploaded capsule images and strip metadata anyway—so your **layered master files** and **Steam store-page disclosure** are what actually carry the compliance weight.
- **EU / California transparency rules (calibrated to your asset):** Stylized or fictional game capsule art generally does **not** trigger EU AI Act Article 50 visible "deepfake" labels (enforceable August 2026) unless the capsule depicts a realistic person, place, or event that viewers could mistake for a real photograph. You don’t need a heavy global compliance banner on stylized capsule art—focus on Steam’s disclosure and clean export/layer records.

---

### Action split

**Fix operationally now**
1. Decide whether to keep **Midjourney Pro** specifically for **Stealth Mode** (confidentiality) or downgrade to Standard if public-feed visibility isn’t a concern.
2. Keep raw Discord thumbnails clearly labeled as internal-only / non-ship.
3. Archive layered `.psd`/`.ai` masters of the Steam capsule showing the human overpainting, hand-drawn characters, and custom typography separately from the AI background textures.
4. Complete Steam’s AI content disclosure accurately for the capsule’s AI background textures, and avoid blanket `-strip` / `-all=` export flags if embedding IPTC `compositeWithTrainedAlgorithmicMedia` or C2PA metadata.
5. Make sure prompts and image references don’t incorporate third-party characters, competitor art, or identifiable real people (since Midjourney offers no IP indemnity).

**Escalate to legal counsel (only if needed)**
- Filing a formal U.S. copyright registration for the Steam capsule (to draft the required AI disclosure and disclaimer accurately).
- Clearing the game title/logo for trademark registration or resolving any third-party IP similarity concerns.
