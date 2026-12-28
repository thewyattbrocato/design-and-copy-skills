**No.** Do not spend sprint time on any of those four items for an internal-only, 6-person FigJam moodboard. Spend ~10 minutes on basic confidentiality and labeling hygiene instead.

*(Operational framing, not formal legal advice—follow any existing Cedar Ridge Labs AI-use policy where stricter.)*

### Why each item is a "No" right now

| Item | Call | Why it doesn't apply here |
|---|---|---|
| **C2PA cryptographic signing** | **No** | Under EU AI Act Article 50(2) (enforceable Aug 2, 2026; pre-existing model grace period ended Dec 2, 2026) and the June 2026 Code of Practice, machine-readable marking is a **provider** obligation for whoever builds or markets the AI tool—not a deployer task for a design team making internal moodboards. If your tool embeds Content Credentials automatically, leave it on; don't build your own signing pipeline. |
| **EU AI Act Article 50 disclosure labels** | **No** | Deployer labeling under Article 50(4) applies to **deep fakes** (under Art. 3(60), media resembling *existing* persons, objects, places, entities, or events that would *falsely appear authentic or truthful*) and AI-generated text published to inform the public on matters of public interest. Non-public mood tiles viewed only by a 6-person team that already knows they are synthetic explorations don't trigger formal public disclosure workflows. |
| **Registering copyright** | **No** | Beyond being overkill for disposable reference images, the U.S. Copyright Office (including its 2025 Part 2 report) treats purely prompt-generated AI images as lacking human authorship and **not eligible for copyright registration**, even with detailed, iterative prompting. Protection attaches to original human-authored elements (e.g., hand sketches or the eventual real industrial photographs), not standalone AI renders. |
| **Sending sketches to outside IP counsel** | **No** | Reviewing throwaway moodboard outputs adds cost and stalls a 2-day sprint with no meaningful risk reduction. Counsel only becomes relevant if you're unclear on vendor contract terms for confidential *inputs* or before public launch/patent filing—not to clear internal visual directions. |

### The minimal hygiene that actually applies (~10 minutes)

1. **Protect the unannounced hardware (the real risk: trade secrets & confidentiality).** Do **not** upload proprietary CAD, internal prototype photos, schematics, or distinctive final geometry into consumer/free-tier AI tools that may retain or train on inputs. Either use an approved enterprise tier with contractual **no-training / zero-retention** terms, or prompt using abstract lighting, material, and mood descriptors only—keeping the real prototype out of external generators.
2. **Fence and label the FigJam board.** Restrict board permissions strictly to the 6-person team (no open/public link). Add one top-of-board note:
   > *Internal AI-generated mood exploration only — not final hardware, not for external sharing, do not reuse in launch/marketing assets.*
3. **Log one line of provenance and avoid mimicry.** Jot down the tool name, account tier, and date next to the cluster in case someone asks six months from now. Keep prompts focused on lighting, finishes, and environments rather than named living artists, trademarked products, or competing hardware brands.
4. **Separate exploration from execution.** Treat the board strictly as directional reference for the industrial photographer—not as shippable imagery or a design record—so final photography stays cleanly human-captured and free of provenance or inventorship ambiguity (helpful if you later file design patents on the actual human-designed hardware).

### The tripwire that flips this to "Yes"
Revisit C2PA/disclosure labels and legal review **only if** an image leaves the 6-person team for external use—investor or customer decks, press kits, launch teasers, e-commerce renders, or anywhere it could plausibly be mistaken for an authentic photograph of the real product (or depicts a real person or third-party IP).
