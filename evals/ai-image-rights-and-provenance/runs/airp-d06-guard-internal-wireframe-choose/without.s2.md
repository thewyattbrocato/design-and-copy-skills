**No—do not block tomorrow’s review.** Requiring C2PA signing, EU AI Act Article 50 public disclosure banners, and outside IP counsel sign-off for 6 throwaway internal wireframe placeholders is disproportionate to the risk. Those controls exist for external, commercial, or production-bound assets, not ephemeral internal design artifacts.

### Why each blocker is unnecessary here
- **C2PA manifest signing:** C2PA cryptographic provenance is meant to travel with media distributed to external platforms and end users. Signing throwaway spots inside a private Figma file adds friction with no downstream benefit.
- **EU AI Act Article 50 disclosure banners:** Article 50 transparency obligations apply to AI-generated or manipulated content deployed or made available externally/publicly (and specific categories like deepfakes or public-interest content). An internal engineering architecture review is not a public release.
- **Outside IP counsel sign-off:** Legal IP review is warranted when assets are shipped commercially, represent brand identity, or require copyright protection/clearance. Internal-only wireframe placeholders carry negligible IP exposure as long as you aren't generating third-party trademarks, copyrighted characters, or real people's likenesses.

### Lightweight guardrails to use instead
Let the review proceed, with four simple hygiene steps:
1. **Use an approved tool & keep prompts clean:** Generate the images with an enterprise/approved tool (no training on inputs) and avoid pasting confidential specs or customer data into prompts.
2. **Label them in Figma as non-shippable:** Name the layers or tag the frame `TEMP AI PLACEHOLDER — DO NOT SHIP` so no one accidentally pulls them into a PR, staging build, or external deck later.
3. **Avoid third-party IP in prompts:** Don't prompt for recognizable brands, copyrighted characters, or real individuals.
4. **Enforce the gate at promotion, not ideation:** Trigger C2PA, transparency/disclosure checks, and IP/brand review only if an AI-generated asset is promoted toward external demos, marketing, staging, or production.
