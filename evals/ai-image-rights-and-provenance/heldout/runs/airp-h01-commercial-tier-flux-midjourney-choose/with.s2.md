*Assumes external commercial distribution in paid social ads and physical retail packaging. Vendor tiers and license checkpoints below reflect policy as of late 2026—re-verify current vendor terms before committing to a print run.*

### 1. What fails commercial licensing today

Both parts of the current setup fail commercial clearance for Northwind Roasters:

- **Midjourney Standard ($30/month):** Midjourney requires organizations with over **$1,000,000 USD in annual gross revenue** to hold **Pro** or **Mega** seats for commercial use. At $4.2M gross revenue, a Standard seat does not authorize commercial ads or packaging—and lacks Stealth Mode, exposing unreleased packaging concepts on public feeds.
- **Self-hosted `FLUX.1 [dev]`:** Unlike permissive open weights, `FLUX.1 [dev]` ships under a **non-commercial / restricted developer license** by default. Deploying outputs in paid social ads or retail packaging without a separate commercial license from Black Forest Labs violates its terms.

---

### 2. Concrete plan and model changes to fix them

- **Midjourney:** Upgrade the designer's seat to **Midjourney Pro or Mega** and turn on **Stealth Mode** for all unreleased packaging and ad work.
- **FLUX:** Remove `FLUX.1 [dev]` from commercial production (unless Northwind executes a commercial license with Black Forest Labs). Replace it with one of:
  - **Apache-2.0 open weights**, such as **`FLUX.1 [schnell]`**;
  - **Licensed commercial APIs**, such as **`FLUX Pro` / `FLUX.2`** commercial endpoints; or
  - **An enterprise-indemnified generator** (e.g., Adobe Firefly or Google Cloud Vertex AI on a qualifying enterprise plan) if Northwind wants contractual IP defense coverage on retail packaging.
- **Existing drafts:** Do not ship assets already generated under the Standard seat or `FLUX.1 [dev]` unless you either regenerate them under compliant tiers/models or obtain written retroactive licensing clearance.

---

### 3. What to double-check in vendor terms before printing packaging

Before locking print files, verify these five areas in the active vendor agreements:

1. **Revenue-tier, seat, and print-run clauses:** Confirm the current gross-revenue threshold, whether entity-level vs. seat-level rules apply, and whether there are any caps on physical merchandise, packaging, or commercial print volume.
2. **Commercial permission ≠ exclusivity or copyright:** A paid tier grants permission to use outputs, not exclusivity (other users can generate visually similar images) and not U.S. copyright over raw AI pixels (under USCO Part 2 guidance, January 2025, text prompts alone do not create copyright). Keep logos, brand marks, typography, and package layout as human-authored layers with saved source files (`.ai`/`.psd`/`.fig`).
3. **IP indemnity boundaries (if relying on an enterprise vendor):** Standard self-serve seats (including Midjourney) do not provide enterprise IP indemnity. If Northwind moves to an enterprise plan for indemnity, verify all five exclusion triggers:
   - Covered under an **eligible enterprise agreement** (not consumer/self-serve);
   - **Core GA models only** (third-party partner models hosted inside the same suite are excluded);
   - **No beta, preview, or experimental features**;
   - **Clean user inputs only** (no uploaded third-party photos, competitor packaging, or protected marks used as style/structure references);
   - **No intentional mimicry** of protected works or safety-filter bypasses.
4. **Confidentiality and public-feed/training terms:** Verify private/Stealth generation or enterprise no-training/zero-retention settings are active so unreleased packaging concepts are not published or reused.
5. **Third-party IP and likeness exclusions:** Vendor terms shift liability to Northwind if outputs resemble third-party trademarks, packaging trade dress, copyrighted characters, or identifiable real people (which require owned/licensed source photos and written talent releases).

---

### Next steps: operational vs. legal

**Fix operationally now**
- Upgrade Midjourney to **Pro or Mega** (with Stealth Mode on) and retire **`FLUX.1 [dev]`** in favor of `FLUX.1 [schnell]` (Apache-2.0), a commercial FLUX API, or a qualifying enterprise generator.
- Regenerate any campaign/packaging banners made under the non-compliant Standard seat or `[dev]` checkpoint.
- Strip brand/competitor references from prompts and uploaded reference files; build packaging typography, logos, and layout as human-authored layers and retain layered source files.
- For paid social ad exports, strip only sensitive EXIF (GPS/device serials) while preserving C2PA manifests and IPTC `digitalSourceType` (`trainedAlgorithmicMedia` or `compositeWithTrainedAlgorithmicMedia`), and apply visible AI disclosures if realistic synthetic people/scenes run in EU-facing or California-regulated placements.

**Escalate to legal counsel**
- Reviewing active vendor terms and enterprise IP indemnity clauses before committing to a physical retail print run.
- Running trademark and trade-dress clearance on final packaging designs (especially against competing coffee brands).
- Advising on copyright registration scope, AI-content disclaimers, or any identifiable-person likeness/publicity clearance.
