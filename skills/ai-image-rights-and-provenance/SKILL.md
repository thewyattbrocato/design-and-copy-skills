---
name: ai-image-rights-and-provenance
description: >-
  Use when clearing generative AI images for commercial use, publishing, client handoff, or export pipelines, in any words - "can we copyright this AI artwork", "does our plan cover commercial use", "check if our image pipeline strips C2PA", "do we need AI disclosure labels in Europe or California", "is this Firefly composite indemnified", "can we generate a mascot like a famous character or real person". Covers commercial tier thresholds and open-weight model licenses, vendor IP indemnity exclusions, human-authorship copyright limits, third-party trademark and likeness clearance, C2PA provenance manifests, IPTC digitalSourceType tags, invisible pixel watermarks, selective metadata hygiene, and EU/US transparency duties. Not for verifying factual copy claims (honest-claims), choice-architecture ethics (fair-persuasion), vector logo design (brand-identity), visual pixel defect review, or formal legal counsel.
---

# AI image rights and provenance

Clearing generative imagery for real-world distribution requires separating four questions teams routinely blur together: whether a platform license permits commercial use, whether anyone holds enforceable copyright, whether inputs or outputs infringe third-party rights, and whether provenance and public disclosures survive export. Default failures include treating a paid plan as exclusive copyright, running blanket metadata-stripping scripts that erase C2PA provenance manifests, assuming broad enterprise indemnity covers partner models or uploaded reference photos, shipping research-only model weights in commercial campaigns, and omitting visible disclosures on realistic synthetic scenes.

## Do not produce

- Blank assurances of "100% copyright ownership," "zero IP risk," or "unlimited indemnity" on generative outputs.
- Legal advice presented as binding counsel—flag legal interpretation and trademark/litigation clearance for counsel instead.
- Blanket metadata-stripping commands (`exiftool -all=`, ImageMagick `-strip`, Sharp `withMetadata(false)`) that wipe XMP, IPTC `digitalSourceType`, and C2PA manifests alongside GPS or camera data.
- Heavy public-compliance workflows (C2PA signing pipelines, public disclosure banners, registration filings, or outside counsel review) for strictly internal, throwaway brainstorming boards.
- Invented licensing exemptions, fabricated statutory dates, or unverified claims that an artistic carve-out shields realistic news or commercial deception.
- Unnecessary rework or invented blockers when an existing workflow already meets licensing, provenance, disclosure, and clearance gates.

## When to use

- Auditing whether a model, subscription tier, or open-weight checkpoint permits commercial or high-revenue use.
- Checking vendor IP indemnification boundaries before promising coverage to a client or signing an SOW.
- Explaining what can and cannot be copyrighted or registered from AI-assisted work, and what human-authorship records matter.
- Reviewing image export and CDN pipelines for C2PA manifests, IPTC `digitalSourceType` tags, zero-data-retention signing gaps, and pixel watermark retention.
- Triaging EU Article 50 transparency rules, California AI transparency rules, real-person likeness/publicity rights, trademarks, or recognizable character risks before launch.
- Drafting pre-publish clearance checklists or governance policies for design and engineering teams.

## When not to use

- Factual claims, numbers, testimonials, or scarcity assertions in written copy: `honest-claims`, if installed.
- Consent prompts, pre-checked opt-ins, or deceptive choice architecture: `fair-persuasion`, if installed.
- Designing original vector logos, wordmarks, or app icons: `brand-identity`, if installed (note here only that brand marks intended for trademark protection belong in human-authored vector work).
- Aesthetic, anatomical, or prompt-adherence pixel QA: inspect image quality separately; this skill covers rights, provenance, and disclosure only.
- Formal legal opinions, litigation clearance, or jurisdiction-specific statutory interpretation: identify the concrete risk category and escalate to legal counsel.
- Narrow word-capped questions need only the direct answer—never dump unsolicited pipeline checklists, unrelated tags, or legal-escalation boilerplate inside a short answer.
- If a proposed workflow already clears licensing, inputs, authorship scope, provenance preservation, and disclosures, confirm release readiness up front and limit follow-up to at most one to three brief, optional operational checks (for instance, verifying C2PA signature integrity downstream after export or CDN delivery) with no invented blockers and no tacked-on legal-counsel escalation.

## When facts are missing

Infer deployment context (internal draft vs. external marketing/editorial/packaging), target regions, and model tier from the brief, and state assumptions in one line. Date volatile policy and vendor checkpoints (recorded as of late 2026) and instruct teams to re-verify current vendor terms before high-stakes launches. Never invent legal exceptions or compliance sign-offs.

## Clearance gates, in order

Start at the gate the request touches, or run gates 1–5 in order for a pre-launch audit.

1. **Confirm distribution scope before imposing overhead.** Default: separate strictly internal, ephemeral exploration (moodboards, early wireframes) from external publication, packaging, paid ads, or client delivery. Internal-only drafts need only business-permitted tools, private/stealth generation settings for confidential work, and clear non-ship labeling; trigger gates 2–5 only when assets move toward external use.
2. **Verify commercial license, weight terms, and indemnity boundaries.** Default: confirm the plan covers commercial use and organizational revenue thresholds (such as requiring pro or mega seats above $1M gross annual revenue on Midjourney), reject non-commercial/research-only open weights (such as `FLUX.1 [dev]` without a separate commercial license vs. Apache-2.0 `FLUX.1 [schnell]` or licensed commercial APIs), treat raw outputs as non-unique across users (even when provider rights are assigned), and verify strict indemnity exclusions (enterprise IP indemnity typically covers only core GA vendor models under qualifying contracts—never third-party partner models, beta features, or user-supplied protected inputs). See [platform terms and copyright](references/platform-terms-and-copyright.md).
3. **Establish honest copyrightability and human-authorship records.** Default: under USCO Part 2 guidance (January 2025), text prompts—regardless of length or iteration count—do not establish human authorship over raw generated images. Protectable scope requires recognizable human-authored base work, substantial human creative modification/overpainting, original human typography/layout, or creative compilation arrangement, backed by layered source files and honest AI disclosure/disclaimer on registration.
4. **Clear third-party IP, likeness, and deceptive framing.** Default: generating "fresh pixels" does not protect against substantial similarity to copyrighted characters, trademarks, or trade dress, nor does vendor indemnity cover intentional mimicry. Require explicit written consent for any identifiable real person's likeness or endorsement, and block synthetic portraits presented as real named customers. See [IP, likeness and triage](references/ip-likeness-and-triage.md).
5. **Preserve dual-layer provenance and apply required disclosures.** Default: pair signed **C2PA manifests** and **IPTC `digitalSourceType`** metadata (`trainedAlgorithmicMedia` for purely generated images; `compositeWithTrainedAlgorithmicMedia` for real photos edited with generative AI) with an imperceptible pixel watermark (such as SynthID) when available so provenance survives social/CDN recompression. Strip only sensitive EXIF (GPS, device serials) while preserving XMP/IPTC and C2PA blocks, sign C2PA at the application layer if a zero-data-retention API omits manifests, and add clear visible disclosure at first exposure for realistic synthetic depictions of people, places, or events in EU-facing or regulated public-interest contexts (EU Article 50 transparency rules, active August 2026). See [provenance and disclosure](references/provenance-and-disclosure.md).

## Judgment calls

- **Internal exploration vs. external release.** Default: skip C2PA pipelines, public EU disclosures, and legal review for throwaway internal exploration. Change to full clearance the moment an asset (or close derivative) enters staging, investor/public decks, ads, or product UI.
- **Enterprise indemnity reliance.** Default: treat indemnity as a narrow contractual backstop on eligible core GA models only. Change only after legal counsel verifies exact contract terms, model allowlists, and zero third-party/beta mixing.
- **Exclusive brand assets (logos, mascots, packaging marks).** Default: route mark creation to human-authored vector/illustration workflows when exclusivity, trademark registration, or copyright enforcement matters.
- **Already-compliant pipelines.** Default: if licensing, clean inputs, authorship scope, selective EXIF stripping, C2PA/IPTC retention, and visible disclosures are all sound, approve for release cleanly and limit notes to at most one to three brief, optional operational checks (such as verifying C2PA signature validity on the final exported/CDN-served file). Do not add an unsolicited legal-escalation section or overstate contractual indemnity beyond the stated terms.
- **Scale and materiality calibration.** Default: match compliance overhead to the actual distribution risk and organization scale—do not bury a small team's localized platform decision under disproportionate global regulatory boilerplate when only specific marketplace disclosures and human-layer records apply.
- **Agency-to-client indemnity transfer.** Default: never assume a vendor's enterprise indemnity protects an agency's downstream client automatically—verify whether pass-through coverage is expressly permitted in the enterprise agreement.

## Output

- Answer in the requested format first (ranked critique, clear go/block split, concise checklist, or direct explanation).
- Strictly respect any word or length cap with zero preamble and zero unsolicited side-advice.
- When unresolved legal or contractual risk exists (indemnity reliance, client pass-through terms, trademark/trade-dress clearance, copyright registration filings, disputed likeness, or regulatory interpretation), separate **Fix operationally now** from **Escalate to legal counsel**; omit the escalation block on narrow factual lookups, strictly internal drafts, and already-compliant workflows.

## Quick checks

- Did you separate internal-only drafts from external publication instead of over-blocking early exploration?
- Did you distinguish commercial permission, IP indemnity exclusions, and U.S. copyrightability rather than conflating them?
- Are non-commercial weights, revenue-tier thresholds, partner models, beta features, and uploaded third-party references explicitly flagged?
- Does metadata cleanup strip GPS/device EXIF selectively without erasing XMP, IPTC `digitalSourceType`, or C2PA manifests?
- Are zero-data-retention API signing gaps and visible EU/California disclosure triggers checked without misapplying artistic exemptions?
- Are already-compliant workflows approved cleanly without invented blockers?

## References

- [platform-terms-and-copyright.md](references/platform-terms-and-copyright.md): load when auditing subscription/revenue tiers, open-weight model licenses, vendor IP indemnity exclusions, non-exclusivity, or USCO human-authorship rules.
- [provenance-and-disclosure.md](references/provenance-and-disclosure.md): load when designing or auditing export/CDN pipelines, C2PA manifests, IPTC `digitalSourceType` tags, pixel watermarks, zero-data-retention signing, or EU Article 50 and California transparency disclosures.
- [ip-likeness-and-triage.md](references/ip-likeness-and-triage.md): load when reviewing third-party characters, trademarks/trade dress, identifiable people/publicity rights, deceptive synthetic testimonials, or running a pre-publish risk triage.
