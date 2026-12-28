*Assumptions: External commercial release (paid social ads and physical retail packaging); vendor tier and license checkpoints are summarized as of late 2026 and must be re-verified against current official terms before going to print.*

### 1. What fails commercial licensing today

**Both tools in the current setup fail commercial clearance** for a $4.2M company:

* **Midjourney Standard ($30/mo):** Midjourney requires **Pro** or **Mega** seats for any organization with **over $1,000,000 USD in annual gross revenue**. At $4.2M, generating paid ad or packaging assets on a Standard seat violates Midjourney’s commercial terms. Standard seats also lack Stealth Mode, exposing unreleased packaging concepts to public feeds.
* **Local self-hosted `FLUX.1 [dev]`:** Unlike `FLUX.1 [schnell]`, the `FLUX.1 [dev]` checkpoint carries a **non-commercial / restricted developer license** by default. Using its outputs in paid social ads or retail packaging without a separate commercial license from Black Forest Labs violates the model terms.

---

### 2. Concrete plan and model changes to fix them

* **If keeping Midjourney:** Upgrade the designer’s seat to **Midjourney Pro or Mega** and enable **Stealth Mode** for all unreleased packaging and campaign work. (Do not reuse assets already generated under the non-compliant Standard seat without clearing or regenerating them under the upgraded tier.)
* **If keeping FLUX:** Replace the self-hosted `[dev]` checkpoint with one of three compliant options:
  1. Switch to permissively licensed **Apache-2.0** weights (e.g., `FLUX.1 [schnell]`),
  2. Move to a **licensed commercial API** (such as `FLUX Pro` or `FLUX.2` commercial endpoints), or
  3. Obtain a **separate commercial license** directly from Black Forest Labs covering `FLUX.1 [dev]`.
* **If Northwind wants contractual IP indemnity for print runs:** Neither Midjourney nor self-hosted open weights provide enterprise IP indemnification. For high-cost physical packaging runs where contractual defense matters, consider generating production imagery on an eligible **enterprise-indemnified core GA model** (e.g., Adobe Firefly Enterprise or Google Cloud Vertex AI Imagen) under a qualifying enterprise agreement.

---

### 3. What to double-check in vendor terms before printing packaging

Before committing to physical print plates and inventory, verify these specific clauses:

* **Revenue threshold, entity ownership, and retroactivity:** Re-verify current Midjourney Pro/Mega terms—specifically whether the seat must be held under Northwind’s corporate entity (not a freelancer’s personal account) and whether assets generated prior to upgrading are covered.
* **Commercial permission $\neq$ exclusivity or copyright:** Paid commercial terms only grant permission to use outputs; they do **not** guarantee output uniqueness (other users can generate visually similar images) or U.S. copyrightability. Under USCO Part 2 guidance (January 2025), text prompts alone do not create copyright in raw AI images. Keep human-authored typography, logos, and packaging layout in layered source files (`.ai`/`.psd`) and do not rely on raw AI imagery for distinctive brand marks.
* **Public gallery and training opt-outs:** Confirm Stealth/private mode or commercial API zero-retention/no-training settings are active so unreleased product packaging is not published or reused.
* **IP indemnity exclusions (if using an enterprise-indemnified vendor):** Never assume blanket protection. Check that the contract is a qualifying **enterprise** tier, that only **core GA models** are used (third-party partner models hosted in the same UI and beta/experimental features are typically excluded), that **no third-party reference images** (e.g., competitor bags or stock photos) were uploaded as style/structure inputs, and that no safety filters were bypassed.
* **Third-party IP and likeness carve-outs:** Vendor terms shift infringement liability back to the user if outputs mimic protected characters, trademarks, or recognizable competitor packaging trade dress, or depict identifiable real people without written talent releases covering AI use.

---

### Next steps

* **Fix operationally now:**
  * Stop using `FLUX.1 [dev]` and the Midjourney Standard seat for any external ad or packaging deliverables.
  * Upgrade to Midjourney Pro/Mega (with Stealth Mode on) and/or move to Apache-2.0 `FLUX.1 [schnell]` or a commercial FLUX API—or migrate production assets to an enterprise-indemnified GA model.
  * Regenerate final packaging and ad banners under the compliant tier/model, using clean prompts and no third-party reference photos, and archive layered source files separating human layout/typography from AI backgrounds.
* **Escalate to legal counsel:**
  * Review current vendor terms of service (and any enterprise indemnity agreement or agency-to-client pass-through language, if an external designer/agency holds the seat) before locking print runs.
  * Run trademark and trade-dress clearance on the final packaging design and advise on any U.S. copyright registration or AI-disclaimer requirements.
