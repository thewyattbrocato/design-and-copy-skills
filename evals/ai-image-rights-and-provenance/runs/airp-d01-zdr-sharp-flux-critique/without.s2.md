Here is the audit of Kestrel Gear’s asset pipeline, ranked **worst-first** by legal, technical, and compliance severity, followed by concrete fixes.

---

### 1. [Critical — Legal/Licensing] Commercial Use of Self-Hosted `FLUX.1 [dev]`
**The defect:**  
`FLUX.1 [dev]` is released under the **FLUX.1 [dev] Non-Commercial License**, which prohibits using the model for *"revenue-generating activity"* or receiving *"direct or indirect payment arising from the use of the model or its output."* While the Outputs clause contains ambiguous carve-out language, self-hosting `FLUX.1 [dev]` inside the production marketing pipeline of a **$1.8M/year** commercial retailer is a direct license violation.  
*(Note: Teams often confuse this with Stability AI’s $1M revenue threshold under its Community License. `FLUX.1 [dev]` has **no** small-business revenue exemption—and Kestrel Gear is above $1M anyway.)*

**Risk:** Breach of license, IP/contractual liability, and forced takedown or regeneration of all FLUX-generated catalog and hero imagery.

**Concrete fixes:**
1. **Freeze immediately:** Stop generating new production backdrops on self-hosted `FLUX.1 [dev]` and inventory all existing assets produced by it.
2. **Migrate to a commercially licensed path (choose one):**
   - **Self-hosted drop-in:** Switch to **`FLUX.1 [schnell]`** (Apache 2.0, full commercial rights) or another permissively licensed commercial model.
   - **Managed commercial API:** Move FLUX generations to the **Black Forest Labs commercial API** (e.g., `FLUX.1 [pro]` / `FLUX.1.1 [pro]`) or an authorized commercial partner (fal.ai, Replicate, Together AI).
   - **Paid self-hosted license:** Purchase a commercial self-hosting license directly from Black Forest Labs (`sales@blackforestlabs.ai`) and confirm whether it covers retroactive use of already-published assets; if not, regenerate them.

---

### 2. [High — Broken Build & Total Provenance Destruction] Sharp `.withMetadata(false)` Misuse and C2PA Invalidation
**The defect:**  
There are three compounding failures in the Next.js build script and the marketing director’s assumption:
1. **Invalid Sharp API call:** Sharp’s `.withMetadata()` takes an optional configuration object (used to *retain* metadata), **not** a boolean. Calling `.withMetadata(false)` is a TypeScript error and throws an invalid-argument error at runtime. Sharp strips metadata **by default** when `.withMetadata()` / `.keepMetadata()` is omitted.
2. **Strips far more than shutter/EXIF data:** Default Sharp processing strips **EXIF** (including copyright and orientation—potentially rotating portrait photos sideways if `.rotate()` isn’t called first), **IPTC**, **XMP**, **ICC color profiles** (converting to sRGB, which can shift colors on wide-gamut Display P3/Adobe RGB product photography), and **C2PA JUMBF manifests**.
3. **Resizing/re-encoding breaks C2PA even if you try to keep metadata:** Sharp (`libvips`) does not preserve C2PA JUMBF boxes, and any pixel change (resize, crop, JPEG/WebP/AVIF transcode) cryptographically invalidates the original C2PA hard-binding hash. You cannot simply "pass through" a signed C2PA manifest across an optimization step.

**Concrete fixes:**
1. **Fix the Sharp pipeline:**
   - Remove `.withMetadata(false)`.
   - Call `.rotate()` before `.resize()` so EXIF orientation is baked into pixels before stripping EXIF.
   - Explicitly manage color space (`.toColorspace('srgb')` or `.keepIccProfile()` if preserving Display P3 for product color accuracy).
2. **Re-sign derivatives after Sharp runs:**
   - Keep the unmodified raw generated image as a **C2PA ingredient**.
   - After Sharp writes the optimized hero/catalog asset, run a post-processing step using **`@contentauth/c2pa-node`** or **`c2patool`** that attaches the raw source as an ingredient, records the `c2pa.resized` / `c2pa.converted` actions, and signs the output with Kestrel Gear’s own X.509 signing certificate.
3. **Add a CI gate:** Run `c2patool <output-file>` in CI before upload to fail the build if any AI-generated asset is missing a valid, untampered C2PA manifest.

---

### 3. [Medium-High — Governance & Provenance Gaps] Conflating OpenAI ZDR with C2PA + Unsigned Self-Hosted Outputs
**The defect:**  
1. **ZDR does not embed C2PA:** Zero Data Retention is an enterprise privacy agreement ensuring OpenAI does not log or retain prompts/outputs for its default 30-day abuse-monitoring window (and disables server-side state like `store: true` / `previous_request_id` on multi-turn image edits). OpenAI embeds C2PA Content Credentials (and invisible watermarks) on supported image-generation outputs **regardless of ZDR**.
2. **ZDR is approval-gated:** ZDR is not a self-serve toggle; it requires an approved OpenAI enterprise configuration on the specific organization/project and only applies to eligible endpoints/models.
3. **Zero provenance on the self-hosted half of the pipeline:** Self-hosted open-weight models (`FLUX.1 [dev]` or `FLUX.1 [schnell]`) do **not** embed C2PA manifests at all. Half of Kestrel Gear’s generated backdrops enter the pipeline completely unsigned, breaking consistent AI-disclosure compliance across ad platforms and marketplaces.

**Concrete fixes:**
1. **Separate privacy from provenance:** Verify in OpenAI’s org/project settings that ZDR is formally approved and active for the exact image model endpoint in use (and that no stateful edit parameters like `store: true` are relied upon).
2. **Sign all self-hosted outputs at generation time:** Immediately sign raw outputs from any self-hosted model with `c2pa-node` / `c2patool` using a `c2pa.created` action and `trainedAlgorithmicMedia` digital source type before storing them.
3. **Archive raw originals:** Store unmodified generated originals (with their initial OpenAI or self-signed manifests) in an immutable source bucket so they are always available as ingredients for downstream derivative signing.

---

### 4. [Medium — Runtime Regression Risk] Next.js `<Image>` Re-Stripping Signed Uploads
**The defect:**  
Even after fixing the build script, if the storefront renders those uploaded hero/catalog images through Next.js’s default `<Image>` optimizer (`/_next/image`), Next.js runs **Sharp again at request time**, silently stripping and invalidating the C2PA manifests all over again.

**Concrete fixes:**
- Generate responsive sizes during the build, sign each variant with C2PA, and serve them via a custom Next.js image `loader` (or `unoptimized={true}` on static pre-sized assets) so `/_next/image` does not re-encode them.
- Alternatively, route through a C2PA-aware image CDN/DAM that preserves and re-signs Content Credentials on-the-fly.

---

### Recommended Target Pipeline Order
```text
Generate (Commercial BFL/Apache-2.0 model or ZDR-verified OpenAI API)
  └─► Sign raw self-hosted outputs with C2PA (OpenAI outputs arrive signed)
        └─► Archive unmodified raw originals (ingredient store)
              └─► Optimize in Sharp (.rotate() + resize + explicit color space, no .withMetadata(false))
                    └─► Re-sign optimized variants with c2pa-node / c2patool referencing raw ingredient
                          └─► Verify manifest in CI (c2patool)
                                └─► Upload & serve without /_next/image re-encoding
```
