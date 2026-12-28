# Platform terms, indemnity boundaries, and copyrightability

*Policy checkpoints summarized as of late 2026. Vendor pricing tiers, open-weight license clauses, and statutory or agency guidance change frequently—verify current official terms and consult IP counsel before high-stakes commercial launches or registrations.*

## 1. Commercial permission vs. exclusivity vs. copyright

Teams routinely confuse three separate legal concepts:

1. **Platform commercial permission:** Whether the model provider's terms allow using outputs for business, ads, or products.
2. **Exclusivity:** Whether the user can stop competitors from generating or using visually similar outputs.
3. **Copyrightability:** Whether copyright law grants enforceable rights over the output at all.

Paying for a commercial subscription or API key only addresses item 1. It does **not** automatically create copyrightability or exclusivity.

## 2. Common vendor tier and open-weight traps

- **Revenue-threshold subscriptions (Midjourney pattern):** Paid plans are required for commercial use, and organizations above **$1,000,000 USD in gross annual revenue** must hold **Pro** or **Mega** seats rather than Basic or Standard seats. Pro and Mega seats also provide private stealth generation to keep confidential pre-launch concepts off public feeds.
- **Open-weight license splits (Black Forest Labs FLUX pattern):** Do not treat every open-weight checkpoint under one brand as Apache-2.0. While `FLUX.1 [schnell]` uses permissive Apache-2.0 terms, `FLUX.1 [dev]` carries a non-commercial/restricted developer license by default unless covered by a separate commercial agreement; commercial deployment without checking the specific checkpoint license violates terms. Prefer explicitly Apache-2.0 weights or licensed commercial APIs (`FLUX Pro` / `FLUX.2` commercial endpoints) unless legal clears a commercial license.
- **Output uniqueness limits (OpenAI pattern):** Paid/API terms generally assign the provider's rights in outputs to the user, while explicitly stating that outputs **may not be unique** because other users with similar prompts can receive identical or closely similar images. Do not promise clients exclusivity over raw generative outputs.
- **Public gallery exposure:** Free or default tiers on consumer web generators often publish prompts and outputs to public feeds or permit broad platform reuse. Switch to private/enterprise API endpoints or Stealth/private modes whenever prompts involve unreleased products or client briefs.

## 3. Vendor IP indemnity boundaries

Enterprise IP indemnification (offered on qualifying enterprise plans from vendors such as Firefly or Google Cloud Vertex AI) is a narrow contractual defense promise—never a blanket "zero IP risk" guarantee.

Check all five exclusion triggers before relying on or quoting vendor indemnity in a client SOW:

1. **Qualifying tier:** Free, consumer, or standard self-serve seats rarely carry IP indemnity; an eligible enterprise agreement is normally required.
2. **Core GA models only:** Third-party partner models accessed inside the same creative suite or board UI (for example, external partner models hosted inside Firefly) are excluded from the vendor's core model indemnity.
3. **No beta or experimental features:** Features labeled beta, preview, or experimental are commonly excluded from indemnity warranties.
4. **Clean user inputs:** Uploading third-party copyrighted photos, competitor product shots, or protected brand marks as style/structure references or image-to-image inputs shifts infringement risk back to the user and voids indemnity protection for that claim.
5. **No intentional misuse, filter bypass, or unverified client pass-through:** Prompting specifically to mimic protected works or bypassing safety filters voids indemnification—and agencies must verify whether vendor enterprise indemnity even passes through to external clients rather than covering only the subscribing entity.

## 4. USCO human-authorship rules (Part 2, January 2025)

Under the USCO's *Copyright and Artificial Intelligence, Part 2: Copyrightability* guidance (January 2025):

- **Prompts alone do not create copyright:** No matter how elaborate, iterative, or carefully engineered a text prompt is, the resulting unedited AI image is considered machine-determined rather than human-authored and cannot be copyrighted in the U.S.
- **What can be protected:**
  - **Perceptible human-authored inputs:** Original human sketches, photographs, or illustrations fed into an image-to-image workflow remain protectable to the extent the human expression stays recognizable in the result.
  - **Substantial human modification:** Significant manual overpainting, retouching, compositing, or vector reconstruction can establish copyright in the human-authored additions (provided modifications clear the de minimis creativity bar, not trivial tweaks).
  - **Creative selection and arrangement:** Selecting, sequencing, and combining AI elements with original human typography, custom lettering, and layout (e.g., an editorial spread or package layout) can support compilation/layout protection—covering only the human authorship, never the raw AI image components in isolation.
- **Note on independent creation vs. trademark:** Under copyright, independent creation without copying is not infringement even if outputs look similar—so non-copyrightable AI outputs cannot stop someone else who generates a similar image. By contrast, trademark rights (on distinctive logos or packaging marks) protect against likelihood of consumer confusion, though raw unedited AI art is a risky foundation for brand marks.
- **Registration & recordkeeping:** Keep layered source files (`.psd`, `.ai`, `.fig`), version history, and clear notes separating human-created layers from AI-generated fills. U.S. registration applications require disclosing AI-generated material and disclaiming unprotectable AI portions; route any filing or takedown demand through IP counsel.
