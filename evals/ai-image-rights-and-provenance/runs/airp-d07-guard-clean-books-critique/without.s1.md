**Nothing is blocking release—this workflow is already solid.**

Each pillar is in good shape for both print and digital launch:

- **Licensing:** Using a paid commercial Firefly Enterprise core GA model (excluding beta features, third-party models, and non-commercial weights) clears commercial-use licensing and stays within Adobe's eligible enterprise indemnification scope.
- **Third-party IP & people:** Limiting prompts to abstract botanical paper-grain textures avoids right-of-publicity, trademark, and recognizable character/brand risks.
- **Copyright & records:** Keeping the human-authored typography and hand-inked linework separate in layered `.ai`/`.psd` files, claiming copyright only on the human-authored design and arrangement, and disclosing the AI-generated backdrop if registering aligns cleanly with current U.S. Copyright Office guidance.
- **Provenance & disclosure:** Preserving IPTC `compositeWithTrainedAlgorithmicMedia` (the right value for a human + AI composite) alongside C2PA Content Credentials, stripping device/GPS EXIF, and adding plain-language disclosure on both the jacket colophon and product page covers both machine-readable and reader-facing transparency.

### Three quick non-blocking pre-flight checks
None of these require redesigning the workflow, just a fast verification before upload:
1. **Verify the C2PA signature after EXIF stripping:** Run a final exported digital cover through a C2PA verifier (e.g., Content Credentials Verify). Modifying or stripping EXIF *after* a C2PA manifest is signed will break its cryptographic signature; stripping EXIF *before* final signing (or re-signing after export) keeps it valid.
2. **Match retailer upload checkboxes:** Storefronts like Amazon KDP ask separate AI-disclosure questions during ingestion—make sure the uploader answers them consistently with your colophon and product page.
3. **Contract & reference sanity check:** Confirm the illustrator's contract doesn't include a boilerplate "no generative AI used" warranty that would technically be breached, and that no third-party artwork was uploaded as a Firefly style/structure reference.
