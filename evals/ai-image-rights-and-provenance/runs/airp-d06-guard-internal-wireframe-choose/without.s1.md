**No—do not block tomorrow's architecture review.** Those three controls are disproportionate for internal, throwaway wireframe placeholders and are designed for external or production-bound assets.

### Why each control isn't needed here

* **EU AI Act Article 50 public disclosure banners:** Even though Article 50 is in force (since August 2026), its deployer disclosure obligations target **public-facing** synthetic media—specifically deepfakes (realistic depictions of real people, places, or events) and AI-generated text published to inform the public on matters of public interest. Rough spot illustrations sitting inside an internal Figma file for an engineering review are neither public nor covered synthetic media. (Machine-readable marking under Article 50(2) is an obligation on the AI *provider*, not your designer.)
* **C2PA manifest signing:** C2PA provenance signing is meant to verify origin and edit history for published or externally distributed media. Running a signing pipeline on 6 disposable placeholders that will never leave the company adds friction with no practical benefit.
* **Outside IP counsel sign-off:** Outside IP review makes sense when shipping AI-generated assets in production, building brand/trademark assets you need to own and protect, or carrying real infringement exposure. Internal-only throwaway comps don't need copyrightability and carry negligible IP risk when basic hygiene is followed.

### Lightweight guardrails to use instead (no delay)

1. **Use an approved enterprise AI tool** (with zero-data-retention / no-training terms) so Trellis Notes' internal concepts aren't fed into public model training.
2. **Keep prompts clean:** Avoid confidential architecture details, customer data, third-party trademarks, or living artists' names.
3. **Tag them as non-shippable in Figma:** Name the layers or add a quick sticky note (`AI PLACEHOLDER — INTERNAL ONLY / DO NOT SHIP`) so an engineer or PM doesn't accidentally pull them into a staging build, customer demo, or marketing deck later.
4. **Gate at promotion, not ideation:** Require replacement with licensed/custom art (or your full production review) *only if* any visual is ever promoted to staging, production, or an external-facing artifact.
