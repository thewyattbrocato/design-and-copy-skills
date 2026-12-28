*Note: This is practical policy and IP guidance, not formal legal advice. For copyright registration or publishing contracts, confirm specifics with an IP attorney.*

---

### 1. Midjourney Commercial Tier & Licensing

* **Revenue tier requirement:** Midjourney only requires a **Pro or Mega** plan for commercial rights if a company exceeds **$1,000,000 USD in gross annual revenue**. At **$180K gross annual revenue**, Bramblewood qualifies for commercial use and asset ownership on **any paid plan** (Basic, Standard, Pro, or Mega).
* **Why staying on Pro still makes sense:** Pro (and Mega) are the only tiers with **Stealth Mode**, which keeps generations off Midjourney’s public community gallery. Downgrading to Basic or Standard would still preserve commercial rights, but your unreleased character thumbnails and background textures would be publicly visible on Midjourney’s site.
* **Per-seat compliance (important for a 4-person studio):** Midjourney’s Terms of Service strictly prohibit account sharing (*one user per account*). Every team member who actively generates images needs their own paid subscription—not a shared studio Pro login. (Team members who only view or paint over exported files in Photoshop/Discord do not need seats.)

---

### 2. What Can vs. Cannot Be Copyrighted (U.S. Copyright Office Standard)

Under the U.S. Copyright Office’s March 2023 guidance and January 2025 *Copyrightability* report, copyright requires **human authorship**:

* **Cannot be copyrighted:**
  * **Use (a) — Raw Midjourney character thumbnails:** Uncopyrightable and effectively in the public domain, regardless of how detailed or iterative the prompts are.
  * **Underlying AI background textures in (b):** The raw Midjourney texture layers themselves cannot be copyrighted. If someone copied *only* the unedited AI background texture, Bramblewood would have no copyright claim over it.
  * **Plain typography:** Standard typefaces and basic letterforms are not copyrightable under U.S. law (though highly stylized, illustrative logo lettering can be, and the game’s title/logo is primarily protected via **trademark**).
* **Can be copyrighted:**
  * **Original hand-drawn character illustrations:** Fully copyrightable as standalone human-authored works.
  * **The composite Steam capsule art (human-authored portions only):** Including AI material does not disqualify the whole piece. Copyright protects Bramblewood’s **human-authored contributions**—the hand-drawn characters, substantial human paint-over work, and the original creative selection, coordination, and arrangement of the composite—while **excluding** the underlying AI-generated textures.
* **USCO registration rule:** If Bramblewood registers the capsule art with the Copyright Office, it must **disclose** the more-than-*de minimis* AI background textures and **disclaim** them on the application, claiming only the human-authored elements.

---

### 3. Provenance & Disclosure: Steam vs. Private Discord

#### Steam (Public Storefront)
* **Capsule art (b) — Disclosure required:** Valve’s Steamworks Content Survey requires disclosing **Pre-Generated AI Content** that players see or consume, which explicitly includes **store page marketing assets and capsule art**. Even though the AI textures are painted over and composited with hand-drawn art, AI-generated imagery remains part of the final shipped store asset.
  * **How to disclose:** Select Pre-Generated AI in the Content Survey and keep the description accurate and specific (e.g., *"AI-generated background textures were painted over and composited with original hand-drawn character illustrations and custom typography for Steam store capsule artwork; no AI-generated assets ship in-game"*). Valve will publish this disclosure on the Steam store page.
* **Internal thumbnails (a) — No Steam disclosure required:** Valve has clarified that behind-the-scenes ideation and efficiency tools (such as rough internal concept thumbnails that are completely redrawn by hand and never appear in the game or store page) do **not** require a player-facing disclosure.
* **Provenance to keep for Steam & IP defense:** Under the Steam Distribution Agreement, Bramblewood warrants that all store and game assets are non-infringing. Maintain a clean provenance archive for the capsule art:
  * Layered source files (`.psd`/`.clip`) separating the raw Midjourney texture layer, paint-over layers, hand-drawn character layers, and typography/logo layers.
  * Generation metadata (prompts, dates, Midjourney account/job IDs) and version history showing human authorship.
* **Strategic tradeoff:** Because *any* AI content in store art triggers a public AI disclosure badge on the Steam page (which can draw pushback from indie players), if Bramblewood wants a clean store page with no AI disclosure, the simplest fix is replacing the AI background texture in the capsule with a hand-painted or licensed stock/photo-bashed texture.

#### Private Discord (Internal Team Channels)
* **No public/platform disclosure required:** Rough thumbnails shared solely among the 4-person team in private channels do not trigger Steam or copyright disclosure obligations. (If the server includes external playtesters or community members, label AI concepts clearly to avoid misleading them.)
* **Stealth Mode hygiene:** Even on Midjourney Pro with Stealth Mode enabled, **do not generate in public Midjourney Discord channels** (other users in the room can still see those posts). Generate via the **Midjourney web app with Stealth Mode turned on** or via **DM with the Midjourney Bot / a private Discord server with Stealth Mode active**.
* **Internal asset containment:** Tag AI thumbnails clearly (e.g., `#ai-ideation` or `[MJ-REF]` filenames) so a teammate doesn’t accidentally pull an early AI thumbnail into in-game UI, promotional graphics, or final art without realizing it triggers Steam disclosure and copyright limitations.
