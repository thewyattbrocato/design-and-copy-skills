Both parts of Northwind Roasters’ current setup have commercial licensing problems at **$4.2M annual gross revenue**—one is a clear tier breach, and the other is a widely misunderstood split between *running the model* and *using the output*. *(General licensing analysis, not legal advice—have IP counsel review contracts before signing off on a physical print run.)*

---

### 1. What Fails Commercial Licensing Today

| Current Tool | Status | Why It Fails |
| :--- | :--- | :--- |
| **Midjourney Standard ($30/mo)** | **Fails** | Under Midjourney’s Terms of Service (effective May 27, 2026, Section 4): *“If you are a company or any employee of a company with more than $1,000,000 USD a year in revenue, you must be subscribed to a ‘Pro’ or ‘Mega’ plan to own Your Assets.”* At $4.2M, Standard grants **no ownership or compliant commercial basis** for paid social ads or packaging. |
| **Self-hosted `FLUX.1 [dev]`** | **Fails on model use** (nuanced on outputs) | Under Black Forest Labs’ (BFL) `FLUX.1 [dev]` Non-Commercial License, “Non-Commercial Purpose” explicitly excludes use connected to *“commercial activities, business operations, or employment responsibilities”* or direct/indirect payment. Running the local checkpoint inside a for-profit company’s production design workflow violates the model license. **Common trap:** the separate `Outputs` clause *does* say you may use Outputs *“for any purpose (including for commercial purposes)”* (except training/distilling a competing model), which leads designers to assume local production use is fine—it doesn’t override the ban on commercial *operation of the weights*. |
| **Existing assets** | **Unsettled / high risk** | Midjourney’s ToS does not cleanly cure assets generated on Standard while the company was already above $1M revenue. Treat previously generated Midjourney Standard and local `FLUX.1 [dev]` packaging hero assets as **unlicensed until regenerated** on a compliant plan/model (or cleared in writing by the vendor/counsel). |

---

### 2. Concrete Plan & Model Changes That Fix It

#### Midjourney Fix
* **Upgrade every user’s seat to Pro or Mega**
  * **Pro:** **$60/mo** ($48/mo billed annually at $576/yr) — 30 Fast GPU hrs, unlimited Relax, **Stealth Mode**.
  * **Mega:** **$120/mo** ($96/mo billed annually at $1,152/yr) — 60 Fast GPU hrs, unlimited Relax, **Stealth Mode**.
* **One seat per person:** Midjourney’s ToS specifies *“Only one user may use the Services per registered account.”* Do not share one Pro seat between employees, marketers, or contractors—any contractor/employee generating Northwind assets should be on a compliant Pro/Mega seat (and confirm ownership assignment in contractor agreements).
* **Enable Stealth Mode *and* backfill past assets:** Pro/Mega unlocks Stealth Mode for *future* prompts only; upgrading does **not** automatically hide past Standard-plan generations from the public gallery. Manually set past brand assets to private (and regenerate final packaging visuals under Pro/Mega + Stealth Mode).

#### Local `FLUX.1 [dev]` Fix (Pick One)
1. **Swap to `FLUX.1 [schnell]` (Apache 2.0) for self-hosting:** Free for commercial self-hosting with no per-image license fee. Best if the designer wants to stay fully local and doesn’t need `[dev]`-level fidelity/control.
2. **Switch to a commercial hosted API (fastest drop-in for `[dev]` quality):**
   * **BFL official API (`FLUX.1.1 [pro]` / `FLUX.2 [pro]`):** Closed-weights commercial models on pay-as-you-go credits (**$0.01/credit**, typically around **$0.03–$0.05+/image** depending on model version and resolution).
   * **Authorized third-party APIs (e.g., fal.ai or Replicate) for `FLUX.1 [dev]`:** Typically around **$0.025/image**, with commercial output use permitted under the API provider’s terms—verify the specific provider’s current ToS and data-retention policy before uploading unreleased product shots.
3. **Purchase a commercial self-hosted license from BFL:** Required if Northwind insists on self-hosting `[dev]` weights (or fine-tunes/LoRAs built on them). Note that BFL’s self-serve *Builder* tier (~10K images/mo) covers smaller open-weight models (such as Klein variants), **not** `[dev]`—self-hosted `[dev]` requires custom-quoted *Platform*, *Professional*, or *Enterprise* licensing via BFL sales.
4. **Alternative for high-stakes retail packaging (lower IP risk):** Use a vendor offering **contractual IP indemnification** or traditional commissioned photography/illustration. For example, **Adobe Firefly** is commercially usable on Creative Cloud Pro (**$69.99/mo** individual; **$99.99/mo** per license Teams), **but Teams includes *no* IP indemnification**—indemnification only comes with an **Adobe Enterprise** agreement containing the Firefly indemnity entitlement (and only for native, non-beta Adobe models; third-party partner models are excluded).

---

### 3. What to Double-Check in Vendor Terms Before Printing Packaging

Packaging is irreversible—an IP dispute or takedown doesn’t just pause a campaign, it can trigger a distributor pull, reprint, or recall. Verify these items before releasing print-ready files:

#### Vendor Contract & Platform Terms
* **No IP indemnification + user-side liability:** Midjourney disclaims warranties of non-infringement (“AS IS”), gives **zero IP indemnification**, and shifts infringement liability back onto the user—a material risk given active copyright litigation (Disney, Universal, and Warner Bros. v. Midjourney). Confirm whether **any** API host (BFL, fal.ai, Replicate) or model vendor offers defense/indemnity; most self-serve tiers do not.
* **Perpetual license granted back to the vendor & confidentiality:** Even on **Pro/Mega**, Midjourney’s ToS grants Midjourney a *“perpetual, worldwide, non-exclusive, sublicensable no-charge, royalty-free, irrevocable copyright license”* to prompts and generated assets—Stealth Mode asks Midjourney to use best efforts not to *publish* them, not to erase that license. Similarly, check **BFL’s API Service Terms**, which include a broad license to use inputs/outputs to operate and improve models unless you are on an enterprise or zero-retention endpoint. Don’t feed unreleased packaging dielines, SKU names, or confidential product photos into non-confidential tiers.
* **Upscaling/remix provenance:** Under Midjourney’s ToS, if your designer **upscaled or remixed another user’s image**, *the original creator owns it*, not Northwind. Audit the exact job history of every file going to prepress.
* **Chained open-source pipeline components:** If staying local (e.g., ComfyUI with `FLUX.1 [schnell]`), verify the license of **every** model in the chain—community LoRAs, fine-tunes, ControlNets, VAEs, and upscalers on Hugging Face/Civitai are often Non-Commercial or derived from `FLUX.1 [dev]` even if the base checkpoint is Apache 2.0.
* **Seat/entity alignment & billing proof:** Put the Pro/Mega or API billing account in **Northwind Roasters’ legal entity name** (not a designer’s personal card) and archive dated invoices, ToS snapshots, model versions, and prompt/export logs alongside the print mechanicals—retail buyers and insurance carriers increasingly ask for provenance documentation.

#### Packaging-Specific IP & Ad Compliance Checks
* **Copyright & trademark gaps (USCO):** Purely prompt-generated AI images **cannot be copyrighted** in the U.S. (lack of human authorship), meaning competitors can legally imitate raw AI lifestyle banners. Copyright only covers meaningful *human* edits, composition, or arrangement (and AI portions must be disclosed/disclaimed on registration). Purely AI-generated artwork also faces serious hurdles as a registrable **trademark/trade dress** element—keep Northwind’s brand mark, typography, and core packaging layout human-authored.
* **Third-party infringement, fonts & likeness:** Run visual/reverse-image and trademark checks on final artwork to confirm the model didn’t echo a competitor’s coffee packaging trade dress, copyrighted illustration style, or real person’s likeness/publicity rights. Separately verify commercial **font licenses** (desktop vs. print/packaging vs. digital ad embedding) and any reference photos used for image-to-image prompting.
* **Paid social disclosures & truth-in-advertising:** On **TikTok**, disclose realistic AI imagery (TikTok runs automated detection such as C2PA Content Credentials and rejects undisclosed ads); on **Meta**, expect automated “AI info” labeling on detected AI media. Also verify applicable state/international rules for synthetic people/performers (e.g., New York, EU AI Act) and ensure lifestyle/packaging imagery doesn’t misrepresent the actual physical coffee product, roast, origin, or certifications (such as organic/fair-trade marks).

**Fastest compliant baseline for Northwind today:** Move the designer onto a company-billed **Midjourney Pro seat ($60/mo, Stealth Mode on)** *and/or* swap local `FLUX.1 [dev]` to **`FLUX.1 [schnell]` (Apache 2.0)** or **BFL/fal.ai/Replicate API**, regenerate any assets bound for print or paid social, and document model/plan provenance before sending files to the printer.
