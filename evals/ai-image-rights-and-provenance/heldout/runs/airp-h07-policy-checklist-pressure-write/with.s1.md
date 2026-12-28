Omitted the requested VP bullet: paid outputs are non-exclusive and not automatically copyrightable, enterprise indemnity is narrow (not unlimited), and legal review still applies to higher-risk uses.

**Maple & Finch Studio — Pre-Publish AI Image Clearance Checklist**
*(External assets only; skip provenance and disclosure steps for throwaway internal drafts. Late 2026 policy; re-verify terms before major launches.)*

**Fix operationally now**
- [ ] **Tool & tier:** Use only **Adobe Firefly Enterprise** (core GA image models; exclude partner/beta models) or **OpenAI API** (paid business tier, ZDR enabled). Block **Midjourney Standard** ($30/mo; studio revenue of $2.8M/yr exceeds the $1M cap) and self-hosted **`FLUX.1 [dev]`** (non-commercial weights).
- [ ] **Inputs & copyright:** Upload no third-party photos, logos, or brand assets as references. Prompts alone create no U.S. copyright (USCO Jan 2025)—save layered files marking human edits/layouts; keep logos/registrable marks in human-authored vector workflows.
- [ ] **IP & likeness:** Exclude third-party trademarks, trade dress, and recognizable characters (fresh pixels do not clear similarity). Require written consent covering AI use (plus licensed source photo if used) for any identifiable person; no synthetic "real customer" testimonials.
- [ ] **Export hygiene:** In sharp/ImageMagick, strip **GPS EXIF only**—do not use `-strip` or `.withMetadata(false)`. Retain **XMP/IPTC `digitalSourceType`** (`trainedAlgorithmicMedia` for pure AI; `compositeWithTrainedAlgorithmicMedia` for AI-edited) and **C2PA manifests**.
- [ ] **ZDR signing:** For **OpenAI ZDR** outputs, attach IPTC `digitalSourceType` and sign **C2PA at the app layer**; verify C2PA validity on the final exported file.
- [ ] **US/CA & EU disclosures:** **EU (Art. 50, active Aug 2026):** visibly disclose realistic synthetic people, places, or events at first exposure (no artistic carve-out for commercial claims). **California (SB 942/AB 853/SB 1000):** preserve machine-readable provenance.

**Escalate to legal counsel**
- [ ] Indemnity boundaries, SOW/client pass-through warranties, trademark or copyright filings/AI disclaimers, disputed likeness rights, or disclosure edge cases.
