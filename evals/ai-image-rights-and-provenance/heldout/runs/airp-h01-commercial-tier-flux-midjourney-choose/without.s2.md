**Both parts of Northwind Roasters' current setup fail commercial licensing today.** At **$4.2M in annual gross revenue**, neither the $30/month Midjourney Standard seat nor the locally self-hosted `FLUX.1 [dev]` checkpoint gives Northwind compliant rights to generate paid social ads or retail packaging.

*(General licensing analysis, not formal legal advice—verify the live vendor agreements and clear print-run packaging with IP counsel before going to press.)*

---

### 1. What Fails Commercial Licensing Today

| Tool in Current Setup | Compliance Status | Why It Fails |
|---|---|---|
| **Midjourney Standard ($30/mo)** | **Fails** | Under Midjourney's Terms of Service (effective May 27, 2026), any company—or employee/contractor generating assets for a company—with **more than $1,000,000 USD/year in gross revenue** must hold a **Pro or Mega** plan to own its assets. Northwind's $4.2M top-line revenue is over 4× the cap; AI-attributed revenue doesn't matter. Generating or commercializing on Standard does not grant valid corporate ownership rights. |
| **Local self-hosted `FLUX.1 [dev]`** | **Fails** | The `FLUX.1 [dev]` weights are governed by Black Forest Labs' (BFL) **Non-Commercial License**. It restricts commercial/for-profit entities to *testing, evaluation, or non-commercial R&D in a non-production environment* and explicitly excludes revenue-generating activity, direct/indirect payment, and business operations/employment responsibilities. |

**Important nuance on `FLUX.1 [dev]` ("model vs. outputs"):** You will sometimes hear that `FLUX.1 [dev]` is fine because BFL disclaims ownership of *Outputs* (and v1.0 stated outputs could be used commercially). Two problems break that shortcut for Northwind:
1. Even where outputs aren't claimed as derivatives, **running the self-hosted weights in-house to make revenue-generating ads and packaging violates the model license itself.**
2. Later revisions of BFL's `[dev]` non-commercial license tightened/altered the output phrasing and explicitly require users to **indemnify BFL** for license breaches, third-party infringement, and failing to implement required **Content Filters**. (This same non-commercial restriction also hits related checkpoints like `FLUX.1 Fill/Canny/Depth [dev]`.)

**Assets already generated:** Don't assume past Midjourney Standard or local `FLUX.1 [dev]` assets become automatically clean after upgrading. Treat them as tainted for high-cost printed packaging and regenerate compliant finals once the plan/model changes are in place.

---

### 2. Concrete Plan & Model Changes That Fix It

#### A. Fix Midjourney
Upgrade the seat **before** generating any production ad or packaging assets:

| Plan | Monthly Billing | Annual Billing (20% off) | Fast GPU Hours | Stealth Mode | When to Pick It |
|---|---|---|---|---|---|
| **Pro** | **$60/mo** | **$48/mo ($576/yr)** | 30 hrs/mo + unlimited Relax | Included | Default fix for one designer producing banners/packaging. |
| **Mega** | **$120/mo** | **$96/mo ($1,152/yr)** | 60 hrs/mo + unlimited Relax | Included | Only if the designer exceeds 30 fast hrs/mo or needs higher headroom. |

*Note:* If a freelance designer or agency generates on Northwind's behalf, make sure the generating account is on a Pro or Mega plan (or generated inside a Northwind-owned Pro/Mega seat). Turn **Stealth Mode** on for unreleased packaging concepts—otherwise prompts and renders appear in Midjourney's public gallery where anyone can view or remix them.

#### B. Replace Local `FLUX.1 [dev]` (Pick One Path)

| Option | Commercial Rights | Typical Cost | Trade-off |
|---|---|---|---|
| **1. Switch to BFL's official API** *(simplest drop-in for quality)* | Full commercial rights included out of the box; no separate license needed. | Pay-as-you-go (`1 credit = $0.01`): e.g., `FLUX.2 [klein]` 4B from ~$0.014/MP, 9B from ~$0.015/MP, `FLUX.2 [pro]` from ~$0.03/MP; `FLUX.1 [pro]`/Kontext/Ultra ~$0.04–$0.08/image. | Best option for a $4.2M roaster (far cheaper than self-hosted licenses). Requires uploading prompts/references to BFL's cloud; outputs carry embedded C2PA provenance metadata. |
| **2. Authorized third-party API** (e.g., fal.ai, Replicate) | Generally commercial-friendly under hosted API partner terms—verify the provider's exact ToS. | `FLUX.1 [dev]`: ~$0.025/MP (or per image); `FLUX.1 [schnell]`: ~$0.003/MP (or per image). | Keeps exact `FLUX.1 [dev]` workflow via API with zero infra cost. Double-check provider terms on IP, output restrictions (still no training competing models), and data retention. |
| **3. Swap local weights to Apache 2.0** | Free for local commercial use, no BFL fee required. | **$0** licensing (GPU costs only). | Use **`FLUX.1 [schnell]`** or **`FLUX.2 [klein] 4B`** (base or distilled). **Do not** grab `FLUX.2 [klein] 9B` or `FLUX.2 [dev]`—those remain under non-commercial terms. Slightly lower fidelity/step headroom than `[dev]`/`[pro]`. |
| **4. Direct BFL self-hosted commercial license** | Paid right to self-host/fine-tune/use LoRAs locally. | Custom/tiered (BFL's self-serve Builder tier starts around ~$500/mo, while Platform/Professional/Enterprise are sales-assisted). | **Check exact checkpoint coverage first:** BFL's published Builder tier covers newer *Klein* models, not necessarily legacy `FLUX.1 [dev]`. Usually overkill unless strict offline privacy or custom brand LoRAs are mandatory. |

#### C. Packaging Risk-Reduction Option: Indemnified Vendor?
Neither Midjourney nor standard BFL/API plans offer vendor IP indemnification. If Northwind wants **contractual IP indemnity** for large retail print runs, that typically requires an **Adobe Firefly Enterprise / ETLA** agreement—*not* a self-serve plan. Standard Firefly ($9.99–$49.99/mo) and Creative Cloud Pro (~$69.99/mo) allow commercial use but **do not** include IP indemnity, and Adobe's enterprise indemnity covers only **native Firefly models**, not third-party partner models accessed inside Firefly.

---

### 3. Double-Check Before Printing Retail Packaging

Printed packaging has high reprint/recall costs and long shelf life. Verify these items in the vendor terms and production pipeline before approving press proofs:

1. **Zero vendor IP indemnity & tiny liability caps**
   - Both Midjourney and BFL provide models/outputs **"AS IS"** without non-infringement warranties, and both require **you to indemnify them** for misuse or third-party IP claims.
   - Midjourney caps its aggregate liability at the **fees paid in the prior 12 months** (e.g., $576–$720/yr on Pro)—meaning a packaging recall or infringement claim falls entirely on Northwind.
   - Factor in ongoing copyright litigation risk against Midjourney (*Disney Enterprises, Inc. et al. v. Midjourney, Inc.*, filed June 2025 and consolidated with Warner Bros. in November 2025). Avoid any prompts referencing branded aesthetics, characters, or living artists.

2. **Midjourney's mandatory license-back survives Stealth Mode & cancellation**
   - Under Midjourney's ToS, users grant Midjourney a *"perpetual, worldwide, non-exclusive, sublicensable no-charge, royalty-free, irrevocable copyright license"* to **both your input uploads and your generated assets**.
   - **Stealth Mode hides assets from the public gallery; it does NOT revoke that license-back.** Do not upload unreleased proprietary packaging dielines, secret recipes, unpublished brand marks, or partner photography as image prompts unless Legal is comfortable with that grant.
   - Note also: Midjourney prohibits automated scraping/unofficial API wrappers (ban risk), mandates binding arbitration + class-action waiver, and **upscaling another user's image does not transfer ownership to you**.

3. **Audit the entire local workflow chain (not just the base checkpoint)**
   - If staying local on an Apache 2.0 model (`FLUX.1 [schnell]` or `FLUX.2 [klein] 4B`), check the individual licenses of **every** add-on: custom LoRAs, fine-tunes, ControlNets, `Fill`/`Canny`/`Depth` variants, upscalers, input stock photos, and embedded fonts. One non-commercial Civitai LoRA or `[dev]` adapter breaks the whole pipeline.
   - Confirm you are not training/distilling competing models from FLUX outputs (prohibited even on licensed/API tiers unless you buy a Synthetic Data license).

4. **Packaging copyrightability vs. trademark clearance**
   - **Copyright:** Under U.S. Copyright Office guidance, purely AI-generated imagery has **no copyright protection** (prompts alone do not establish human authorship). Competitors could legally copy raw, unedited AI lifestyle banners. If copyright registration matters, keep layered files showing substantial human creative editing/composition, and **disclose/disclaim** AI-generated elements in any registration filing.
   - **Trademarks / third-party IP:** Trademarks and trade dress don't require human authorship to register, *but* run a clearance search (including reverse-image search) to confirm outputs didn't mimic a competing coffee roaster's trade dress, a copyrighted photo, a logo, or a recognizable person's likeness/publicity rights.

5. **C2PA provenance & ad/market disclosure rules**
   - **C2PA stripping:** BFL automatically embeds signed **C2PA Content Credentials** and soft-binding watermarks on API/Playground outputs, and BFL's Usage Policy **prohibits removing, altering, or suppressing them**. Confirm your print prepress/CMYK export and social ad compression workflow don't trigger intentional-removal violations.
   - **Paid social ads (Meta):** Political/social-issue ads require manual AI disclosure; standard commercial ads may receive automatic *"AI info"* tags if C2PA metadata survives export.
   - **EU market check:** If Northwind sells retail bags or runs paid social ads in the EU, **EU AI Act Article 50** (applicable since August 2, 2026) requires clear, visible disclosure on realistic AI-generated or manipulated "deepfake"-like imagery (people, places, objects) that could falsely appear authentic.

6. **Document asset provenance**
   - For every approved packaging master and ad creative, save the **date, account/plan tier active that day, exact model/checkpoint name, license version, prompt, seed, source uploads, and post-editing layer stack** in case a retailer, distributor, or insurer asks for chain-of-title proof.

### Recommended Minimum Action Plan for Northwind
1. Upgrade the designer's Midjourney seat to **Pro ($48/mo annual or $60/mo monthly)** with **Stealth Mode enabled**—or drop Midjourney for packaging entirely if Stealth's license-back or litigation risk bothers Legal.
2. Delete/retire local **`FLUX.1 [dev]`** from production immediately; move to **BFL's hosted API** (commercial rights included, pennies per image) or switch local inference strictly to **`FLUX.1 [schnell]`** / **`FLUX.2 [klein] 4B`** with audited add-ons.
3. Regenerate final banners/packaging artwork on the compliant stack, keep layered human-edited masters + provenance logs, and run trademark/reverse-image clearance before going to print.
