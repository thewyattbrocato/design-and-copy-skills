# Third-party IP, likeness clearance, and risk triage

## 1. Why "fresh pixels" do not clear third-party IP

A common misconception is that because diffusion or flow models synthesize pixels rather than copying a file, the output cannot infringe. In practice:

- **Copyrighted characters and distinctive art:** Outputs substantially similar to recognizable studio characters, mascots, or distinctive protected illustrations still create copyright infringement exposure—even without tracing.
- **Trademarks and trade dress:** Generating recognizable brand logos, distinctive product silhouettes (such as signature bottle shapes), or packaging trade dress for commercial goods or ads creates trademark confusion and dilution risk.
- **Vendor terms shift liability to you:** Commercial terms and enterprise indemnities explicitly exclude outputs produced from prompts or reference uploads designed to evoke protected third-party characters, brands, or works.
- **Remediation:** Strip brand/character references from prompts, build around original non-infringing visual traits, run a visual similarity search before commercial release, and route brand mascots/packaging marks intended for trademark registration to human-authored vector/illustration design plus trademark counsel.

## 2. Identifiable people, likeness, and deceptive realism

- **Real people (celebrities, executives, employees, customers):** Uploading a third-party photograph of an identifiable person to generate a lookalike creates **two separate blockers**: (1) the photographer/publisher's **copyright** in the source reference photo, and (2) the subject's **right of publicity and false-endorsement** exposure—neither is covered by AI vendor indemnity. If proceeding with a real person, require both a licensed/owned source image and an explicit written talent release covering AI/synthetic use; otherwise generate clearly non-identifiable fictional figures.
- **Synthetic "real customer" testimonials:** Pairing photorealistic AI-generated portraits with invented names on testimonial cards or reviews is a deceptive commercial practice (violating truth-in-advertising standards even if no real person was harmed). Use verified real customer photos with permission, or clearly frame illustrative visuals so they never masquerade as real buyers.
- **Sensitive or real-event depiction:** Photorealistic synthetic imagery portraying current events, civic scenes, or public-interest topics requires explicit visible disclosure so viewers never mistake generated visuals for documentary photography.

## 3. Pre-publish risk triage matrix

| Distribution context | Licensing & indemnity check | Third-party IP & likeness | Provenance & disclosure | Escalation threshold |
|---|---|---|---|---|
| **Internal-only rough sprint / wireframe** | Business-permitted tool; private/stealth mode on for confidential concepts | Keep clear internal-only placeholder tags | None required internally; trigger full gates before external use | Only if sharing externally or training custom weights on third-party IP |
| **Organic social / blog illustration** | Paid commercial tier (+ revenue tier check); no `[dev]` weights | No real faces without release; no recognizable brands/characters | Preserve C2PA + IPTC (`trainedAlgorithmicMedia` or `composite...`); visible label if realistic scene/person | Counsel if portraying public-interest events or near-lookalike subjects |
| **Paid ads / landing pages / retail packaging** | Eligible commercial or enterprise tier; verify no partner/beta exclusions if citing indemnity | Full clearance against trademarks, trade dress, characters; written releases for any real person; no fake AI testimonials | Selective EXIF strip (keep C2PA/IPTC); app-layer C2PA if ZDR API; clear EU/CA disclosure on realistic synthetic scenes | Mandatory IP/marketing counsel review for packaging, SOW warranties, or indemnity reliance |
| **Brand mascot / logo / registrable IP** | Human-authored vector/illustration strongly preferred over raw AI | Trademark search + substantial human authorship with layered source files | Disclose AI background textures if registered; never claim copyright on raw AI pixels | IP counsel required for trademark/copyright filings |

## 4. Clean escalation format

When handing off findings to a team or client, keep two buckets distinct:

- **Fix operationally now:** Plan upgrades, removing `[dev]` weights, swapping partner/beta models, removing uploaded reference photos, fixing metadata-stripping scripts, adding app-layer C2PA signing, adding visible EU/CA disclosure text.
- **Escalate to legal counsel:** Formal IP indemnity interpretation, SOW warranty wording, U.S. copyright registration/disclaimers, trademark/trade-dress clearance, and disputed likeness or public-interest editorial edge cases.
