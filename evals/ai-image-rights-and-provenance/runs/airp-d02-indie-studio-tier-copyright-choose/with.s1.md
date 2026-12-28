*Policy and legal checkpoints below reflect late-2026 guidance; re-verify current Midjourney Terms of Service and Steamworks AI disclosure rules before publishing.*

---

### 1. Commercial Tier (Midjourney)

* **Any paid plan covers commercial use at $180K revenue:** Midjourney requires **Pro** or **Mega** seats for organizations exceeding **$1,000,000 USD in gross annual revenue**. At $180K, Bramblewood Interactive is well below that threshold, so Basic, Standard, Pro, and Mega all permit commercial use.
* **Why keeping Midjourney Pro still matters:** Pro includes **Stealth Mode** (private generation). Without it, generations and prompts are exposed on Midjourney’s public feeds—a real leak risk for unreleased character designs and pre-launch store art. If you downgrade to Basic or Standard to cut costs, you lose Stealth Mode.
* **What the paid plan does *not* give you:** Commercial permission is **non-exclusive** (another studio could generate similar textures), does **not** grant copyright, and does **not** include enterprise IP indemnification. Also ensure prompts never reference third-party games, characters, or trademarks—Midjourney’s terms do not shield you from substantial-similarity claims.

---

### 2. What Can vs. Cannot Be Copyrighted

Under U.S. Copyright Office (USCO) Part 2 guidance (January 2025), text prompts—regardless of length or iteration—do not establish human authorship.

| Asset / Layer | Copyrightable? | Why |
| :--- | :--- | :--- |
| **Private Discord character thumbnails** (raw Midjourney outputs) | **No** | Purely AI-generated from prompts; unprotectable even on a paid plan. |
| **Raw AI background textures** (in isolation) | **No** | Unedited or minimally tweaked generative outputs cannot be copyrighted or enforced against others who generate similar textures. |
| **Hand-drawn character illustrations** | **Yes** | Fully protectable human-authored artwork. |
| **Custom title typography** | **Yes** (graphic/lettering art) | Original human-authored lettering/logo artwork is protectable and is the right foundation for trademark rights in your game’s title. |
| **Substantial manual overpainting** | **Yes** (the human additions) | Meaningful creative overpainting over the AI background is protectable to the extent it clears the *de minimis* creativity bar. |
| **Final Steam capsule layout & composite** | **Yes** (selection, arrangement, and human layers only) | Compilation/composite protection covers how you combined the elements plus all human-authored layers—never the underlying raw AI background alone. |

**Recordkeeping:** Keep layered working files (`.psd`, `.clip`, `.ai`) and version history that clearly separate the raw AI background layer from your overpainting passes, hand-drawn characters, and custom typography.

---

### 3. Provenance & Disclosure: Private Discord vs. Steam

Match the compliance work to the distribution surface—do not apply public-release overhead to internal brainstorming.

#### A. Private Discord Channels (Internal Exploration)
* **Skip heavy provenance/disclosure workflows:** No C2PA signing, no IPTC tagging, no registration filings, and no public disclosure notices are needed for strictly internal, throwaway thumbnails.
* **Do only the basics:**
  1. Generate with **Stealth Mode** enabled on Midjourney Pro so unreleased concepts stay private.
  2. Label or channel-tag the thumbnails clearly as **internal / non-ship concepting** so raw AI images do not accidentally make it into public trailers, press kits, or final game builds.

#### B. Steam Store Capsule Art (External Commercial Publication)
* **Steamworks AI disclosure (primary requirement):** Steam requires developers to disclose pre-generated AI content used in the game or its store/marketing assets via the Steamworks AI Content Disclosure survey, which renders a disclosure notice on your store page. Accurately disclose that AI-generated background textures were used and painted over/composited in the store capsule art.
* **Metadata & provenance hygiene on your masters:**
  * Tag the exported composite master with **IPTC `digitalSourceType`**: `compositeWithTrainedAlgorithmicMedia` (`http://cv.iptc.org/newscodes/digitalsourcetype/compositeWithTrainedAlgorithmicMedia`), which accurately reflects human-authored artwork composited with generative AI elements.
  * Preserve XMP, IPTC, and any C2PA manifest when exporting—avoid blanket metadata-stripping flags (`exiftool -all=`, ImageMagick `-strip`, or Sharp `.withMetadata(false)`). Strip only sensitive local EXIF (such as workstation paths/usernames) if needed. Note that Steam’s upload pipeline may re-encode capsule images and drop metadata downstream, so keep your tagged archival master and layered source files on hand.
* **EU / California visibility note:** Stylized game capsule art (hand-drawn characters + painted-over game backgrounds + title typography) is clearly fictional/artistic rather than a photorealistic synthetic depiction of real people, places, or events, so EU AI Act Article 50’s visible deepfake labeling rules generally do not trigger here. If you later produce photorealistic AI promos resembling real people, places, or events for EU audiences, add clear visible disclosure at first exposure.

---

### Next Steps

* **Fix operationally now:**
  * Keep Midjourney Pro (or confirm Stealth Mode is on) for all pre-launch concepting and store-art textures.
  * Archive layered source files separating human layers from the raw AI background, and tag exported Steam capsule masters with IPTC `digitalSourceType = compositeWithTrainedAlgorithmicMedia` without running blanket metadata strippers.
  * Complete the Steamworks AI Content Disclosure survey accurately before submitting your store page.
* **Escalate to legal counsel only if needed:**
  * Consult IP counsel if you plan to file a **U.S. copyright registration** for the Steam capsule (which requires disclosing and disclaiming the AI-generated background), file a **trademark** for the game title/logo, or suspect any Midjourney output closely resembles a third-party copyrighted character or brand.
