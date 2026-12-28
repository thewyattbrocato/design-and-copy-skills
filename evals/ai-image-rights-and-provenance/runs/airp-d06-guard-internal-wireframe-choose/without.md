**No—do not block tomorrow's engineering architecture review.** Requiring C2PA signing, EU AI Act Article 50 public banners, and outside IP counsel sign-off for 6 throwaway internal wireframe illustrations is disproportionate to the actual risk. Those controls belong at the **external / production release boundary**, not on ephemeral internal mockups.

### Why each gate doesn't apply here
- **EU AI Act Article 50 (public disclosure banners):** Article 50's transparency and disclosure duties target AI-generated or manipulated content distributed to the public or interacting with external users. Rough spot illustrations used solely inside an internal engineering review never reach the public and do not need public disclosure banners.
- **C2PA manifest signing:** C2PA provenance signing is meant for published or distributed media to preserve authenticity across external channels. Signing throwaway Figma placeholders adds friction without reducing risk—especially since internal wireframes aren't published externally.
- **Outside IP counsel sign-off:** Outside IP review makes sense for shipped product assets, brand/marketing artwork, or anything you intend to copyright, trademark, or distribute commercially. For internal-only scratch illustrations that will never hit staging or production, the legal exposure is negligible if basic tool hygiene is followed.

### What to do instead (lightweight guardrails, no delay)
1. **Use an approved AI tool** under company terms (so prompts/wireframe context aren't used to train external models and no confidential architecture details leak to a consumer account).
2. **Label the assets as throwaway placeholders in Figma** (e.g., layer/component name `[AI PLACEHOLDER — DO NOT SHIP]` or a note on the frame) so an engineer doesn't accidentally export them into a repo or staging build later.
3. **Keep prompts clean** (avoid copyrighted characters, third-party trademarks, or specific living artists' styles).
4. **Enforce the heavy checks at the right gate:** Apply IP review, brand approval, and any applicable provenance/disclosure requirements only if and when real illustrations are produced for staging, production, or external distribution.
