Here is the audit of Kestrel Gear’s asset pipeline, ranked from highest to lowest risk, with concrete fixes for each defect.

---

### 1. Critical (Legal / Licensing Exposure): Unlicensed Commercial Use of Self-Hosted `FLUX.1 [dev]`
* **The defect:** `FLUX.1 [dev]` is distributed under Black Forest Labs’ **Non-Commercial License**, which restricts self-hosted weights to research, testing, and personal use. Unlike Stability AI’s Community License (which has a $1M annual revenue threshold—and which Kestrel Gear’s **$1.8M revenue** would exceed anyway), `FLUX.1 [dev]` has **no free commercial tier at all**. Using self-hosted `FLUX.1 [dev]` to generate production lifestyle backdrops for an e-commerce storefront is a direct license violation exposing Kestrel Gear to breach-of-license/infringement claims and forced removal of catalog imagery.
* **Concrete fixes:**
  1. **Replace the self-hosted model immediately:** Switch to **`FLUX.1 [schnell]`** (Apache 2.0, commercially permissive with no revenue cap) or another Apache 2.0/MIT-licensed open-weights model.
  2. **Or license `FLUX.1 [dev]` / move to a commercial API:** If `FLUX.1 [dev]` quality is required, execute a direct commercial self-hosting license with Black Forest Labs, or move inference to a commercial API tier (e.g., BFL’s FLUX Pro API or an authorized commercial inference provider whose terms include commercial rights).
  3. **Remediate existing assets:** Inventory all live hero and catalog images generated with self-hosted `FLUX.1 [dev]` and either secure retroactive commercial coverage from BFL or regenerate and replace them.

---

### 2. High (Broken Provenance & Build Bug): Sharp Strips C2PA, ICC Profiles, and Rights Data—and `.withMetadata(false)` Is Invalid
* **The defect:** Three compounding failures occur in the Next.js build script:
  1. **C2PA destruction & hash invalidation:** Sharp strips all metadata by default—including JUMBF/`caBX` containers holding C2PA Content Credentials. Even if you called `.withMetadata()` / `.keepMetadata()`, Sharp does not preserve C2PA manifests, and **any pixel transformation (resizing, cropping, re-encoding) cryptographically invalidates upstream C2PA hard-binding hashes**. Every OpenAI-generated image loses its C2PA signature before upload.
  2. **Invalid Sharp API call:** `.withMetadata()` accepts no arguments or a `WriteableMetadata` options object—not a boolean `false`. Passing `false` fails TypeScript compilation and is either a runtime error or a misleading no-op (stripping is already the default).
  3. **Loss of color accuracy and rights data:** The marketing director assumes this only strips camera shutter/EXIF data. In reality, Sharp’s default stripping also removes **ICC color profiles** (causing Display P3 / Adobe RGB product photography to render dull or shifted as untagged sRGB—high risk for outdoor apparel/gear where colorway accuracy affects returns) and **IPTC/XMP copyright metadata**.
* **Concrete fixes:**
  1. **Fix the Sharp pipeline:** Remove `.withMetadata(false)`. Bake EXIF orientation with `.rotate()`, normalize color to sRGB (or preserve the ICC profile), and keep IPTC/XMP rights fields while letting camera/GPS EXIF drop by default:
     ```ts
     await sharp(inputBuffer)
       .rotate()                 // Apply EXIF orientation before EXIF is dropped
       .resize(1600)
       .toColorspace('srgb')     // Or .keepIccProfile() if serving wide-gamut
       .keepIptc()
       .keepXmp()
       .webp({ quality: 82 })
       .toBuffer();
     ```
  2. **Re-sign C2PA *after* optimization:** Integrate `c2pa-node` (or `c2patool`) into the Next.js asset build script **after** Sharp produces each final derivative. Read the upstream OpenAI manifest beforehand as a `c2pa.ingredient`, record the `c2pa.resized`/`c2pa.converted` action, and sign each output file with Kestrel Gear’s own X.509 C2PA certificate and timestamp authority.
  3. **Prevent `next/image` from re-stripping C2PA at runtime:** Next.js’s built-in `/_next/image` optimizer invokes Sharp *again* on request, which will destroy the manifests you just signed. Serve pre-generated, C2PA-signed responsive variants directly from your CDN using a custom loader (or `unoptimized: true`), or use a C2PA-preserving CDN/DAM.

---

### 3. High (Governance & Provenance Gap): Conflating OpenAI ZDR with C2PA, Plus Unsigned Self-Hosted Outputs
* **The defect:** The marketing director’s mental model has two operational blind spots:
  1. **ZDR ≠ C2PA:** OpenAI’s **Zero Data Retention (ZDR)** is a server-side privacy/logging policy (preventing prompts and outputs from being stored in 30-day abuse-monitoring logs). It does *not* generate C2PA credentials. OpenAI embeds C2PA manifests on supported image models independently of ZDR (and ZDR does not strip them), while ZDR eligibility itself varies by endpoint and model.
  2. **Self-hosted assets have zero C2PA provenance:** Even before Sharp runs, images from the self-hosted FLUX pipeline contain **no C2PA manifest at all**, leaving an entire branch of AI-generated lifestyle backdrops unattested.
* **Concrete fixes:**
  1. **Sign *all* AI-generated and composited assets uniformly:** In the post-Sharp `c2pa-node` / `c2patool` step, sign outputs from both OpenAI and the replacement self-hosted model. Tag pure AI images with IPTC digital source type `trainedAlgorithmicMedia`, and tag real Kestrel Gear product photos composited onto AI backdrops with `compositeWithTrainedAlgorithmicMedia`.
  2. **Verify OpenAI ZDR coverage:** Audit your OpenAI ZDR addendum against the exact `/v1/images/*` endpoint and model in production to confirm those calls are actually ZDR-eligible, and document ZDR (privacy) separately from C2PA (provenance).
  3. **Add a CI/CD verification gate:** Run `c2patool <file> --info` (or `c2pa-node` validation) on final build artifacts before upload. Fail the pipeline if any AI-generated or composited asset lacks a valid, verifiable C2PA manifest, or if unintended camera/GPS EXIF tags remain.

---

### Recommended Fix Order
1. **Today (Stop legal bleeding):** Pull self-hosted `FLUX.1 [dev]` out of production (swap to `FLUX.1 [schnell]` or a commercial API) and begin an asset audit.
2. **This sprint (Fix build & color):** Remove `.withMetadata(false)`, fix Sharp color/EXIF handling (`.rotate()`, sRGB/ICC, `.keepIptc()`/`.keepXmp()`), and bypass runtime `/_next/image` re-encoding for signed assets.
3. **Next sprint (Close provenance loop):** Provision a Kestrel Gear C2PA signing cert, add post-Sharp signing via `c2pa-node` for both OpenAI and self-hosted assets, verify OpenAI ZDR endpoint eligibility, and enforce C2PA checks in CI.
