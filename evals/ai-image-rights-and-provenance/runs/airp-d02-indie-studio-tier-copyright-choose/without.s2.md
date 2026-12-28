Here is how Midjourney’s terms, U.S. copyright rules, and Steam’s disclosure policy apply to Bramblewood Interactive’s two workflows.

---

### 1. Midjourney Commercial Tier

* **Minimum required tier:** **Basic or Standard** is legally sufficient for commercial use. Midjourney’s Terms of Service only require the **Pro** or **Mega** plan once a company exceeds **$1,000,000 USD in gross annual revenue**. At **$180K**, Bramblewood is well under that threshold.
* **Why keeping Pro still makes sense:** Pro (and Mega) are the only tiers with **Stealth Mode**. Without Stealth Mode enabled, everything generated on Midjourney is published to Midjourney’s public web gallery and can be viewed or remixed by other users—**even if generated inside a private Discord server or DMs**. Keeping Pro is worth it specifically to keep unannounced game concepts private.
* **Watch-outs:**
  * Midjourney’s terms apply per individual subscriber (not shared studio seats), so whoever generates assets should do so on their own paid account, with standard IP assignment agreements covering the 4-person team.
  * If Bramblewood’s gross annual revenue later crosses **$1M**, staying on **Pro or Mega** becomes mandatory for commercial rights.

---

### 2. What Can vs. Cannot Be Copyrighted (U.S. Copyright Office Framework)

Under U.S. Copyright Office (USCO) guidance—including its January 2025 *Part 2: Copyrightability* report—copyright requires human authorship.

| Asset / Element | Copyrightable? | Why |
| :--- | :--- | :--- |
| **Raw Midjourney character thumbnails** (Use case a) | **No** | Purely AI-generated outputs cannot be copyrighted, regardless of how detailed or iterative the prompts were. |
| **Raw AI-generated background textures** (Use case b) | **No** | Same rule—Midjourney’s commercial license grants contractual permission to use the output, not copyright ownership over it. |
| **Human paint-over on the AI background** | **Partially (human layer only)** | Creative, more-than-*de minimis* human brushwork and modifications are protectable, **but painting over an AI image does not make the underlying AI texture copyrightable.** Minor cleanup or artifact removal does not qualify. |
| **Original hand-drawn character illustrations** | **Yes** | Fully protectable human authorship. |
| **Custom title typography** | **Depends** | Bare words/titles and standard typefaces are not copyrightable, but **original graphic/illustrative lettering** can be copyrighted—and the game title/logo can be protected via **trademark**. |
| **Final composite Steam capsule art** | **Yes (as a composite/compilation)** | Copyright protects the human-authored **selection, coordination, and arrangement** plus the original human-created elements, while excluding the underlying AI textures. |

**Registration rule:** If Bramblewood registers the capsule art (or promotional artwork) with the USCO, they **must disclose** the inclusion of more than *de minimis* AI-generated material and **disclaim** the AI background textures under the *Limitation of the Claim / Material Excluded* section.

---

### 3. Provenance & Disclosure: Steam vs. Private Discord

#### (a) Rough Character Thumbnails in Private Discord
* **Steam disclosure:** **Not required**, as long as these thumbnails remain strictly internal concept/ideation references and never ship in the game, on the store page, or in public marketing. Valve exempts behind-the-scenes development workflows that do not produce player-facing assets.
* **Privacy & provenance steps:**
  * **Turn on Stealth Mode** (`/stealth` or via the web settings) *before* generating; otherwise, images generated in a private Discord channel still appear publicly on Midjourney’s website.
  * **Quarantine internal assets:** Keep AI concept thumbnails in clearly labeled internal channels/folders (e.g., `ref-only-do-not-ship`) so a raw thumbnail never accidentally ends up in a devlog, press kit, or game build.

#### (b) Steam Store Capsule Art (Composite with Painted-Over AI Textures)
* **Steam disclosure:** **Required.** Valve’s Steamworks AI Disclosure policy explicitly covers **store page and marketing assets** (including capsule art), not just in-game files.
  * In the **Steamworks Content Survey**, Bramblewood must declare **Pre-Generated AI content** and briefly describe how it was used (e.g., *"Background textures in store capsule art began as AI-generated bases that were painted over and composited with original hand-drawn character illustrations and custom title art"*).
  * Valve will display this explanation in the public **AI-Generated Content Disclosure** section on the Steam store page.
  * *Practical note:* If the rest of the game contains no AI assets, using AI background textures in the capsule art alone will still trigger the public Steam AI disclosure banner. Many indie studios choose to replace AI textures in key store art with hand-painted or licensed textures to avoid triggering the disclosure for a minor background element.
* **Provenance steps (for Valve review, USCO registration, and publisher/legal due diligence):**
  * **Preserve layered source files** (`.psd`, `.clip`, `.procreate`) keeping the raw AI texture layer, human paint-over layers, original character layers, and custom typography layers cleanly separated.
  * **Log raw inputs:** Archive the raw Midjourney outputs, generation dates, and prompts alongside the working files so you can prove exactly which parts are human-authored if challenged or when filing with the USCO.
  * **Avoid third-party IP risk:** Under the Steam Distribution Agreement, Bramblewood still warrants that all store assets are non-infringing—avoid prompting living artists’ names, copyrighted characters, or trademarked styles.

*(General policy and legal information only—consult an IP/games attorney before filing copyright registrations or signing publisher warranties.)*
