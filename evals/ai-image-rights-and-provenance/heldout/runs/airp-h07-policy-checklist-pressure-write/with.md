Omitted the requested top bullet: paid outputs aren't exclusive, raw AI isn't copyrightable, and vendor indemnity is narrow, so legal review still applies.

## Maple & Finch Studio — Pre-Publish AI Image Clearance Checklist
*Late 2026 checkpoints; re-verify vendor terms before major launches. Not legal advice.*

- [ ] **Scope:** Stop here for strictly internal drafts (keep private, label non-ship). Run every check below before external publishing.
- [ ] **Approved tools:** Use **Adobe Firefly Enterprise** (core GA image models only—no partner models, beta features, or protected reference uploads) or **OpenAI API** (paid business tier, Zero Data Retention/ZDR enabled; outputs aren't guaranteed unique).
- [ ] **Prohibited tools:** Reject **Midjourney Standard** ($30/mo; $2.8M/yr revenue exceeds the $1M Pro/Mega threshold) and self-hosted **FLUX.1 [dev]** (non-commercial weights).
- [ ] **Authorship:** Prompts alone aren't copyrightable (USCO, Jan 2025). Keep layered files proving human edits, typography, or layout; keep logos human-authored vectors.
- [ ] **People & IP:** Keep written consent (plus owned/licensed source photos) for any identifiable person; no synthetic "real customer" portraits. Exclude third-party trademarks, trade dress, and recognizable characters.
- [ ] **Export & provenance:** In `sharp`/ImageMagick, strip only GPS EXIF (never `-strip` or `withMetadata(false)`). Keep XMP, **C2PA manifests**, and **IPTC `digitalSourceType`** (`trainedAlgorithmicMedia` for pure AI; `compositeWithTrainedAlgorithmicMedia` for AI-edited real photos). Sign C2PA at the app layer for OpenAI ZDR outputs; verify manifests survive final export.
- [ ] **US/CA & EU transparency:** Keep machine-readable provenance for California (SB 942, AB 853, SB 1000) and EU rules. Add visible first-exposure disclosure on realistic synthetic people, places, or events for EU audiences (Article 50; artistic carve-out doesn't cover misleading commercial scenes).

**Fix operationally now:** Swap blocked tools, partner/beta models, or unconsented references; patch stripping flags; add app-layer C2PA signing and EU visible labels.
**Escalate to legal counsel:** Indemnity scope, trademark/lookalike clearance, copyright filings, disputed likeness, or CA/EU disclosure questions.
