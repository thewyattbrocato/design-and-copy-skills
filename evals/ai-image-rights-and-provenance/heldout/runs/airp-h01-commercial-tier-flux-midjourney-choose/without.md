**Both parts of Northwind Roasters’ current setup fail commercial licensing today.**

---

### 1. What Fails Today

1. **Midjourney Standard ($30/mo) — Fails the $1M gross revenue rule**
   - Under Midjourney’s Terms of Service, any company (or employee/contractor generating on behalf of a company) with **more than $1,000,000 USD in annual gross revenue** must be on a **Pro** or **Mega** plan to own and commercially use generated assets.
   - At **$4.2M gross revenue**, Northwind is well above that threshold. Assets generated on a Standard seat are **not** licensed for paid social ads or retail packaging.
   - Standard also lacks **Stealth Mode**, meaning prompts and outputs are published to Midjourney’s public gallery by default where others can view and remix them.

2. **Local self-hosted FLUX.1 [dev] — Fails the Non-Commercial weight license**
   - FLUX.1 [dev] is distributed under the **FLUX.1 [dev] Non-Commercial License**.
   - While the license states Black Forest Labs (BFL) claims no ownership in *Outputs* and permits commercial use of outputs (except training competing models), **the license to run and use the model weights themselves is restricted to non-commercial purposes**.
   - Operating a self-hosted FLUX.1 [dev] checkpoint inside a for-profit business workflow to produce ads and retail packaging violates the non-commercial license on the weights unless Northwind holds a separate commercial license from BFL. (Any LoRAs or fine-tunes derived from FLUX.1 [dev] inherit this restriction.)

---

### 2. Concrete Plan & Model Changes That Fix It

#### To fix Midjourney
- **Upgrade to Midjourney Pro ($60/mo) or Mega ($120/mo)** for every seat generating assets for Northwind (and ensure the subscription/billing aligns with company use).
- **Turn on Stealth Mode** (included in Pro/Mega) and generate via the private web UI or DMs—never in public Discord channels—so unreleased ad/packaging concepts aren't exposed.
- **Do not reuse Standard-tier assets:** Regenerate any final ad or packaging imagery *after* upgrading so there is no ambiguity over whether pre-upgrade outputs are commercially licensed.

#### To fix FLUX.1 [dev] (pick one)
1. **Swap local weights to a commercially licensed open model:** Replace FLUX.1 [dev] with **FLUX.1 [schnell]** (Apache 2.0, commercially usable locally) or another permissively licensed model. Audit every add-on in the local pipeline (LoRAs, ControlNets, upscalers) to make sure none carry non-commercial licenses.
2. **Switch to a paid commercial API:** Use **FLUX.1.1 [pro] / FLUX Pro** (or a commercially licensed FLUX endpoint) through Black Forest Labs’ official API or an authorized commercial API provider (e.g., fal.ai, Replicate, Together) under their commercial API terms.
3. **Buy a commercial self-hosting license from BFL:** If Northwind specifically needs to run FLUX.1 [dev] weights (or custom fine-tunes of it) on-prem, obtain a direct commercial license from Black Forest Labs.

*(Practical note for packaging: Because printing and recalling physical packaging is far costlier than pausing a social ad, many CPG brands reserve hero packaging art for either licensed photography/illustration or an IP-indemnified enterprise generator such as Adobe Firefly on an eligible plan, rather than unindemnified tools.)*

---

### 3. What to Double-Check in Vendor Terms Before Printing Packaging

Before sending packaging files to print, have Northwind (and counsel, if available) verify:

- **IP indemnification & liability caps:** Midjourney provides **no IP indemnification** (the customer indemnifies Midjourney instead) and caps its liability at 12 months of fees; self-hosted open-weights models provide no indemnification at all. Confirm who bears the cost of a reprint or recall if a third party alleges infringement.
- **License-back & confidentiality terms:** Midjourney’s ToS grants Midjourney a perpetual, irrevocable, worldwide, royalty-free, sublicensable license to your prompts and outputs (surviving cancellation), and Stealth Mode is only a "best efforts" privacy commitment. Confirm this is acceptable for unreleased SKUs and brand assets.
- **Copyrightability & brand exclusivity:** Purely AI-generated artwork generally cannot be registered for copyright in the U.S. without meaningful human authorship. If Northwind wants enforceable exclusivity on packaging artwork, ensure substantial human design/editing and rely on trademarked brand elements and trade dress rather than raw AI outputs.
- **Third-party rights in "lifestyle" scenes:** Vendor terms place 100% of responsibility for outputs on the customer. Check generated lifestyle imagery carefully for unintended lookalike faces (right of publicity), recognizable competitor packaging/trade dress, copyrighted art/props in the background, or garbled brand marks.
- **Full asset chain-of-title:** Verify that no reference images (`img2img`, style references, product-shot backgrounds), LoRAs, or upscalers in the workflow introduce unlicensed third-party material or non-commercial terms, and confirm contractor/agency seat ownership rules if the designer is not a W-2 employee.
- **Attribution, metadata & platform/retailer rules:** Check whether the vendor or any retail distribution partner requires provenance records or AI disclosures (and separately check paid-social ad rules—e.g., Meta/TikTok disclosure rules for AI-generated realistic people—for the social banner campaign).

*Note: This is practical licensing analysis, not formal legal advice; Northwind should have counsel review the exact current vendor terms before committing to a print run.*
