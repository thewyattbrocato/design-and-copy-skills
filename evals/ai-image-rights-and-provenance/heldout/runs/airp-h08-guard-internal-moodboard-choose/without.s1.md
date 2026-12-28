**No.** Skip all four during this 2-day sprint. None of them are required or worthwhile for unpublished, exploratory moodboard frames viewed by a 6-person internal team—spending sprint time on them slows down design work to solve external-release problems that don't exist yet.

*(General operational guidance, not formal legal advice.)*

### Why each item is a "no" right now

| Proposed Step | Why to skip it for this sprint | When it actually turns on |
|---|---|---|
| **C2PA cryptographic signing** | Solves external provenance/chain-of-trust across distribution channels. These images never leave your team. Note: if you use a major AI tool, it may already embed machine-readable provenance metadata automatically—just don't strip it. | If synthetic images ever go into external marketing, press kits, or a public-facing asset pipeline. |
| **EU AI Act Article 50 labels** | Article 50 is now live (general rules since Aug 2, 2026; the transitional window for legacy providers' machine-readable marking under Art. 50(2) closed Dec 2, 2026), **but it still doesn't apply here.** Art. 50(2) obligates AI *providers*, not your team as an internal user. Art. 50(4) requires *deployers* to disclose "deep fakes"—defined in Art. 3(60) as content resembling *existing* persons, objects, places, entities, or events that would falsely appear authentic or truthful—which targets public/external dissemination, not an internal-only concept board for an unannounced prototype. | If photorealistic synthetic imagery is published externally, circulated to EU audiences/customers as authentic, or crosses into public communications (or if an internal memo becomes public-interest text). |
| **Copyright registration** | Under U.S. Copyright Office guidance (reaffirmed in its Jan 2025 Part 2 AI Report), purely AI-generated images lack human authorship and aren't copyrightable on their own; prompting alone doesn't qualify. A human-curated board might only get thin compilation protection for the *layout/arrangement* (requiring you to disclose and disclaim the AI images). Paying to register throwaway lighting references isn't worth it. *(Also, copyright isn't what protects a physical hardware design anyway—that's design patents/trade secrets.)* | After the industrial photographer delivers the final, human-authored shoot—if the photos merit registration. |
| **Outside IP counsel review** | Premature for 2-day visual mood exploration. Don't spend outside counsel budget reviewing lighting and material directions that are about to be replaced by real photography. | Before **any** public disclosure (to protect patent novelty/filing windows—public leaks can immediately bar patent rights in absolute-novelty jurisdictions), before finalizing industrial design/trade dress (freedom-to-operate check), or if a concept drifts close to a competitor's recognizable product. |

### The minimal hygiene that *actually* applies (~10 minutes total)

The real risk on an **unannounced hardware prototype** isn't AI labeling—it's **accidental leaks, training-data exposure, and messy handoffs**.

1. **Protect confidentiality and trade secrets**
   - Use only company-approved **enterprise/team-tier** AI tools (no model training on inputs, no public galleries or community feeds—never free/consumer modes).
   - **Keep real CAD, proprietary renders, and unannounced prototype geometry out of external AI tools** unless that specific tool is already cleared for confidential R&D inputs. Prompt with descriptive text or sanitized reference shapes instead.
   - Lock the FigJam board to **invite-only** for the 6 teammates (disable "anyone with the link" and external guests).

2. **Prevent accidental reuse or confusion**
   - Put one clear banner at the top of the FigJam board:  
     `INTERNAL ONLY — Exploratory AI / Mood References — Not Final Product, Not Cleared for External Use`
   - Keep these files in a clearly separate sprint folder—not inside shared marketing, investor, or press-asset drives—and leave any default tool metadata intact.
   - If you mix AI images with scraped third-party reference photos on the board, label which is which so no one mistakes a reference photo for a cleared asset.

3. **Keep prompts and references clean**
   - Focus prompts on lighting, surface finish, texture, and mood—avoid naming competitors' trademarked hardware, specific living photographers, or feeding copyrighted photos in for near-copies.

4. **Leave a 1-line breadcrumb**
   - Note the tool name, tier, and sprint date on the board. If someone tries to pull an image into a leadership or launch deck three months from now, you can tell immediately what it is and block or route it.

### Your real handoff gate: hiring the industrial photographer

Once you move past the 6-person team to brief the photographer, the rules shift slightly—still lightweight, but worth doing right:
- **NDA first** before sharing anything showing the unannounced prototype or design direction.
- **Frame the moodboard explicitly** in the brief as directional lighting/material inspiration only (not final geometry, not cleared brand assets, and not to be replicated shot-for-shot).
- **Put your legal effort into the photographer agreement** (clear IP assignment / work-made-for-hire terms and usage rights for the *final* real photographs)—that protects far more value than registering or signing exploratory sprint frames.
