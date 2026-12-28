*Policy checkpoints below reflect terms recorded as of late 2026; re-verify current official vendor terms before locking print files.*

### 1. What fails commercial licensing today

**Both** tools in the current setup fail commercial licensing for Northwind Roasters' paid social ads and retail packaging:

- **$30/month Midjourney Standard seat:** Fails Midjourney's revenue-tier requirement. Organizations exceeding **$1,000,000 USD in annual gross revenue** must hold **Pro** or **Mega** seats for commercial use. At **$4.2M**, Standard is out of compliance—and it lacks Stealth Mode, exposing pre-launch packaging prompts and concepts on public feeds.
- **Self-hosted `FLUX.1 [dev]` checkpoint:** Fails commercial licensing by default. Unlike `FLUX.1 [schnell]`, `FLUX.1 [dev]` is distributed under a **non-commercial / restricted developer license** and cannot be used for commercial ads or retail packaging without a separate commercial license from Black Forest Labs.

---

### 2. Concrete plan and model changes to fix them

- **Midjourney:** Upgrade every seat generating assets for Northwind Roasters to **Pro** or **Mega**, and turn on **Stealth Mode** for unreleased packaging and campaign work. Regenerate (or confirm retroactive commercial coverage for) any banners created while on Standard.
- **Local / FLUX workflow:** Stop using `FLUX.1 [dev]` for commercial output and switch to one of:
  1. **Apache-2.0 open weights** (e.g., **`FLUX.1 [schnell]`**) for local self-hosted generation;
  2. **A licensed commercial API** (e.g., Black Forest Labs **`FLUX Pro` / `FLUX.2`** commercial endpoints); or
  3. **A separate commercial license agreement** with Black Forest Labs specifically authorizing `FLUX.1 [dev]` weights.
- **If Northwind wants contractual IP indemnity for packaging:** Neither Midjourney Pro/Mega nor Apache-2.0 self-hosted weights include vendor IP indemnification. If risk tolerance requires an indemnity backstop, move packaging imagery to an eligible enterprise-indemnified core GA model (e.g., Adobe Firefly Enterprise or Google Cloud Vertex AI) and restrict generation strictly to covered core GA models.

---

### 3. What to double-check in vendor terms before printing packaging

Before committing to a physical print run (which is expensive to recall), verify these items against the current published terms:

1. **Current revenue tiers, print-run caps, and retroactive use:** Confirm Midjourney's current revenue threshold and whether any selected API or commercial weight license imposes physical-goods/merchandise caps or excludes assets generated prior to upgrading.
2. **No automatic copyright or exclusivity:** Paid commercial plans grant *permission to use*, not exclusive ownership or U.S. copyright over raw AI pixels. Under USCO Part 2 guidance (January 2025), text prompts alone do not establish human authorship, and commercial APIs routinely disclaim output uniqueness. Keep Northwind's logo, wordmark, typography, and package layout in **human-authored vector/layered files** (`.ai`, `.psd`, `.fig`) rather than relying on raw AI imagery for protectable brand marks.
3. **IP indemnity exclusions (if switching to an enterprise vendor):** Verify the five common carve-outs: (a) an eligible enterprise contract is in place, (b) **core GA models only** (no third-party partner models hosted inside the same UI), (c) **no beta/preview features**, (d) **clean inputs only** (no uploaded third-party reference photos, competitor packaging, or protected marks), and (e) no intentional mimicry or safety-filter bypass.
4. **Public gallery & training opt-outs:** Confirm Stealth Mode / private API endpoints and training opt-outs are enabled so unreleased retail packaging concepts do not appear in public feeds or training sets.
5. **Third-party trade dress, trademarks, and likeness:** Generating "fresh pixels" does not clear substantial similarity to competitor packaging trade dress, recognizable artwork, or real people's likenesses. Remove brand/artist names from prompts, avoid uploading third-party reference photos, run a visual similarity check on final packaging banners, and ensure any identifiable person in a lifestyle banner is either clearly fictional or covered by a written release.

---

### Next steps split

- **Fix operationally now:**
  - Upgrade Midjourney to **Pro** or **Mega** with **Stealth Mode** enabled, and replace `FLUX.1 [dev]` with `FLUX.1 [schnell]` (Apache-2.0), a licensed `FLUX Pro`/`FLUX.2` commercial API, or an enterprise-indemnified core GA model.
  - Keep layered source files separating human-authored packaging layout/typography from AI lifestyle backgrounds.
  - For the **paid social ads**, preserve C2PA and IPTC `digitalSourceType` metadata on export (strip only GPS/device EXIF, not XMP/C2PA) and add visible AI disclosure if realistic synthetic people or scenes run in EU-facing or regulated jurisdictions.
- **Escalate to legal counsel:**
  - Final interpretation of vendor commercial terms, print-run/retroactive-use clauses, or any enterprise IP indemnity agreement before approving the print run.
  - Trademark and trade-dress clearance on the final retail packaging layout, plus any U.S. copyright registration or AI-material disclaimers.
