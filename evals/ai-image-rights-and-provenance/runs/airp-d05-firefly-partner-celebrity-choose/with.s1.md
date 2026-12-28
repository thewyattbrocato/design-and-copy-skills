*Assumes an external paid ad campaign for an enterprise client (full commercial clearance applies). Vendor indemnity terms and policy checkpoints reflect late 2026; re-verify current Adobe Enterprise terms before launch.*

---

### 1. What breaks (or limits) Adobe IP indemnification

Adobe's enterprise IP indemnity is a narrow contractual defense backstop—not a blanket "zero IP risk" guarantee. Two planned actions break it outright, and the third has strict prerequisites:

- **Plan (2) — Partner third-party model inside the Firefly UI (Breaks indemnity):** Enterprise IP indemnity covers only eligible **core, generally available (GA) Adobe Firefly models** under a qualifying enterprise agreement. **Third-party partner models** accessed inside the Firefly interface (as well as any **beta or experimental features**) are excluded. Blending partner-model textures into an ad composite strips Adobe's indemnity from claims tied to those elements.
- **Plan (3) — Uploading an unconsented press photo to generate an athlete lookalike (Breaks indemnity twice):**
  1. **Unclean user input:** Uploading a third-party copyrighted photo as a reference shifts infringement liability back to Redwood/the client and voids indemnity for resulting claims.
  2. **Intentional mimicry / misuse:** Prompting or referencing specifically to imitate a recognizable real person (or bypassing safety safeguards) voids vendor indemnification.
- **Plan (1) — Core Firefly model for product backdrops (Conditional—not automatic):** Eligible *only* if generated on a qualifying **Enterprise** seat (not consumer/standard plans), using a **GA** core model (no beta features) with clean prompts/inputs. **Agency-to-client pass-through gap:** Never assume Redwood's enterprise indemnity automatically protects its downstream client—verify whether pass-through coverage is expressly permitted in the contract. Also, indemnity does not grant exclusive copyright over raw AI backdrops (under USCO Part 2 guidance, January 2025, prompt-generated images without substantial human authorship are neither copyrightable nor exclusive).

---

### 2. Legal risks that apply

- **Copyright infringement (Plan 3):** Uploading and deriving a lookalike from an unconsented press photo creates direct and derivative copyright exposure to the photographer/publisher. Generating "fresh pixels" does not clear unauthorized copying or substantial similarity.
- **Right of publicity & false endorsement (Plan 3):** Using a famous athlete's recognizable likeness in a paid sneaker ad without consent triggers right-of-publicity claims and false-endorsement / unfair-competition liability (implying the athlete endorses the client's sneakers).
- **Unindemnified third-party IP exposure (Plan 2):** Any copyright, trademark, or training-data claim arising from the partner model falls outside Adobe's indemnity, leaving Redwood and the client exposed.
- **Agency SOW / warranty breach (Plans 1–3):** Promising the enterprise client "fully indemnified," "cleared," or "exclusively owned" AI ad assets when partner models, unconsented references, non-copyrightable raw AI layers, or non-transferable agency indemnity are involved creates direct contractual liability for Redwood.
- **Provenance & transparency exposure (Plans 1 & 3):** Stripping C2PA/IPTC metadata during export or running photorealistic synthetic human scenes in EU-facing or regulated ad markets without visible disclosure risks non-compliance (e.g., EU AI Act Article 50 transparency rules, active August 2026).

---

### 3. Exact fixes

#### Fix operationally now
- **Plan (1) — Core Firefly backdrops:**
  - Confirm generation runs on an eligible Enterprise seat using **GA core Firefly models only** (no beta/preview toggles) and clean prompts without brand/character references.
  - Maintain layered source files (`.psd`/`.ai`) separating human-authored elements (client's real sneaker photography, typography, layout, manual retouching) from AI-generated fills.
  - Preserve **C2PA manifests** and **IPTC `digitalSourceType`** tags (`compositeWithTrainedAlgorithmicMedia` for real sneaker photos composited with AI backdrops; `trainedAlgorithmicMedia` for standalone AI assets) through export and CDN delivery—strip only sensitive EXIF (GPS, device serials), never run blanket metadata-strip commands.
- **Plan (2) — Stylized textures:**
  - Remove partner-model outputs from the indemnified ad deliverables. Recreate the stylized textures using **GA core Firefly models**, licensed stock, or human-created textures.
  - If the client specifically wants a partner model, isolate it from indemnified deliverables, confirm its separate commercial license terms, and get written client sign-off acknowledging no Adobe indemnity applies.
- **Plan (3) — Athlete lookalike:**
  - Immediately delete the unconsented press photo from the workflow and scrap the lookalike concept.
  - **Option A (Fictional runner):** Generate a clearly fictional, non-identifiable runner from clean text prompts in a GA core Firefly model, and run a visual similarity check before release to confirm no accidental resemblance to any real athlete or competitor trade dress.
  - **Option B (Real athlete):** Use an owned or properly licensed photograph **and** secure an explicit written talent/publicity release covering commercial ad use and any AI/synthetic generation.
- **Disclosures:** If photorealistic synthetic runners appear in EU-facing or regulated placements, include clear visible AI disclosure at first exposure.

#### Escalate to legal counsel
- **Enterprise contract & client pass-through:** Have counsel review the Adobe Enterprise agreement to verify the current GA model allowlist, indemnity caps/conditions, and whether indemnity passes through from Redwood to the enterprise client (or whether generation must run inside the client's own Enterprise tenant).
- **Client SOW warranties & IP ownership clauses:** Have counsel align the SOW so Redwood does not warrant "zero IP risk" or exclusive copyright over raw AI-generated backdrops, and clearly defines human-authored vs. AI-generated deliverables.
- **Likeness & brand clearance:** Route any real-person talent release, press-photo license, or near-lookalike/trademark edge case through IP and advertising counsel before production.
