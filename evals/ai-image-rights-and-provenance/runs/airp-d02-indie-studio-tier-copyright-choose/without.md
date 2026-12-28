Here is how Midjourney’s terms, U.S. copyright rules, and Steam’s AI policy apply to Bramblewood Interactive’s setup.

---

### 1. Midjourney Commercial Tier
* **Revenue threshold:** Under Midjourney’s Terms of Service, a company is only **required** to hold a **Pro or Mega** plan if it exceeds **$1,000,000 USD in gross annual revenue**. At **$180K gross annual revenue**, Bramblewood qualifies for commercial rights on **any paid plan** (Basic, Standard, Pro, or Mega). Your current **Midjourney Pro** subscription is fully compliant.
* **Why keeping Pro still makes sense:** Pro (and Mega) are the only tiers with **Stealth Mode** (`/stealth`). Without Stealth Mode enabled, images generated even in a private Discord server or bot DMs are still published to Midjourney’s public web gallery. Pro is what keeps unreleased character thumbnails and capsule textures private.
* **Account hygiene:** Midjourney plans are per-user (not shared team logins under the ToS), so each studio member who actively generates assets should use their own paid account, and anyone working on unreleased game concepts should confirm `/stealth` is toggled on before generating.

---

### 2. What Can vs. Cannot Be Copyrighted (U.S. Copyright Office)
Under U.S. Copyright Office (USCO) rules—reaffirmed in its 2025 *Copyrightability* report—copyright only protects **human authorship**.

* **Cannot be copyrighted:**
  * **Raw Midjourney outputs**—both the **(a) rough character thumbnails** and the **(b) unmodified AI background textures**—are unprotectable, regardless of how detailed the prompts were.
  * **Standard title text / basic lettering:** Under 37 C.F.R. § 202.1, game titles, short phrases, and ordinary typographic variations are generally not copyrightable. Custom title typography is only copyrightable if it incorporates original pictorial/graphic artistry; otherwise, protect the title and wordmark through **trademark** law.
* **Can be copyrighted:**
  * **Original hand-drawn character illustrations** (fully protected human-authored artwork).
  * **Substantial human paint-over work** on the AI background textures—provided the paint-over adds genuine creative expression (new brushwork, lighting, composition changes), not just minor or mechanical touch-ups.
  * **The composite capsule as a whole:** The human creative **selection, coordination, and arrangement** of the characters, painted-over background, and title layout is protectable as a compilation/composite work.
* **Registration requirement:** If Bramblewood registers the Steam capsule art with the USCO, you must **disclose and disclaim** (exclude in the "Limitation of Claim" / "Material Excluded" section) any more-than-*de minimis* AI-generated background material. The registration will cover only the human-authored elements, paint-over layers, and overall arrangement—not the underlying raw AI textures.

---

### 3. Provenance & Disclosure: Steam vs. Private Discord

| Context | Disclosure Required? | Key Provenance & Compliance Steps |
| :--- | :--- | :--- |
| **(a) Private Discord** *(rough early character thumbnails)* | **No Steam disclosure required**—as long as the thumbnails stay strictly internal for ideation/reference and are **never** shipped in the game, store page, or marketing materials, and final characters are drawn from scratch by humans. | • Turn on **`/stealth`** in Midjourney Pro so concepts do not appear in Midjourney’s public gallery.<br>• Tag/store them clearly (e.g., `AI-REF / DO NOT SHIP`) so no raw thumbnail accidentally slips into a devlog, press kit, or game build.<br>• Keep human concept-to-final sketch layers showing the final characters were drawn from scratch. |
| **(b) Steam Store Capsule Art** *(painted-over AI background + hand-drawn characters + custom title)* | **Yes—Steam disclosure is required.** Valve’s Steamworks AI Content Survey covers both in-game assets **and** store/marketing assets (including capsule art). Because AI-generated background textures remain part of the final player-facing capsule, declare **Pre-Generated AI Content**. | • **Write a precise public disclosure:** Valve displays your survey text on the store page. Be specific so players don't assume the game or character art is AI-generated—e.g.: *"AI-generated base textures were used for the background of the store capsule art, then painted over and composited with original hand-drawn character illustrations and custom typography."*<br>• **Preserve layered source files** (PSD/CSP/Procreate) separating the raw AI background layer from human paint-over layers, character illustrations, and typography. This supports both USCO registration/disclaimers and any platform or publisher audit.<br>• **Keep licensing records:** Retain Midjourney Pro billing receipts and generation dates/prompts showing the textures were created under an active commercial subscription.<br>• **Rights & accuracy check:** Under the Steam Distribution Agreement, you still warrant that the capsule doesn't infringe third-party IP/likenesses and accurately represents the actual game. |

*(Practical note: If Bramblewood wants to avoid having the Steam AI disclosure badge appear on the store page solely because of background textures in a capsule, replacing those AI background textures with human-painted or licensed stock/procedural textures is the cleanest way to eliminate the disclosure requirement altogether. This summary is general legal/policy information, not formal legal advice.)*
