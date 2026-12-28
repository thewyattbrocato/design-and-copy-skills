**No.** Do not spend your 2-day sprint on any of those four items. For a closed, 6-person internal FigJam moodboard that is only steering lighting and material direction before a real photoshoot, all four are misaligned with the actual risk and would eat most of the sprint for no meaningful protection. *(Operational call, not formal legal advice.)*

### Why each of the four doesn't apply here

| Proposed step | Call | Why |
| :--- | :--- | :--- |
| **C2PA cryptographic signing** | **Skip** | Under EU AI Act Article 50(2), the machine-readable marking requirement (effective August 2, 2026, with the Regulation (EU) 2026/1744 transitional window for legacy pre-August systems ending December 2, 2026) sits on the **provider** of the generative AI system, not an internal design team using the tool for ideation. Don't build a signing pipeline; if your tool embeds Content Credentials automatically, just leave it alone. |
| **EU AI Act Article 50 disclosure labels** | **Skip** | Article 50(4) deployer disclosures target **deep fakes** (synthetic content resembling existing persons, objects, places, or events that would falsely appear authentic or truthful) and AI-generated text published to inform the public on matters of public interest. An internal conceptual moodboard kept inside a 6-person team isn't published externally or presented as an authentic product photo. |
| **Copyright registration** | **Skip** | Unmodified AI-generated outputs generally aren't copyrightable in the U.S. for lack of human authorship (reaffirmed in the U.S. Copyright Office's January 2025 Part 2 report on copyrightability). Even for human-drawn rough explorations you're about to supersede with a photoshoot, registering them wastes fees and time—and risks exposing elements of an **unannounced** hardware prototype via public deposit records. |
| **Outside IP counsel review** | **Skip** | Premature for ephemeral lighting/material references. Spend outside counsel budget later—on patent/design protection for the actual hardware, final marketing/campaign assets, or photographer contracts—not throwaway moodboard frames. |

---

### The minimal hygiene that actually applies (~10–15 minutes total)

The real risks in a 2-day sprint for an **unannounced hardware prototype** are confidentiality leaks, accidental external reuse, and steering your photographer into derivative look-alikes—not Article 50 or copyright filings.

1. **Protect the unannounced prototype from tool training / leakage (highest priority).**
   - Only use company-approved AI tools covered by zero-data-retention / no-training terms. If the team doesn't have one confirmed, **do not upload** real CAD renders, prototype photos, or unreleased specs into consumer/free generators—use text-only prompts or public lighting/material mood references instead.
   - Lock the FigJam board's permissions to the 6-person team (turn off broad org or link sharing).
2. **Add one plain internal banner—not a regulatory label.**
   - Title the FigJam section `AI Concept Exploration — Internal Reference Only (Do Not Publish)`. That takes 30 seconds and prevents someone in sales, leadership, or PR from grabbing a frame later thinking it's a real prototype photo or approved spec.
3. **Keep a 2-line provenance note.**
   - Drop a single sticky note listing the tool(s) and account tier used, and keep any human-authored sketches or CAD captures in a separate frame from AI outputs. If an image is later questioned or reconsidered, you can trace where it came from immediately.
4. **Avoid look-alike prompting.**
   - Don't prompt for named living artists, competitors' trademarked product silhouettes, or "in the style of [Brand]." You don't want the moodboard inadvertently nudging your photographer toward infringing trade dress.
5. **Fence off the photographer handoff.**
   - Before sharing any reference deck externally, execute an NDA covering the unannounced hardware, send only curated frames clearly marked as lighting/material inspiration (not final product truth), and make sure the photographer's agreement covers IP assignment / work-for-hire and states whether AI generation or heavy AI retouching is permitted.

### When to pause and pull in Legal / Compliance

Revisit your "no" only if one of these changes:
- Any image leaves the 6-person team for **investors, press, customers, or public marketing** (especially if photorealistic enough to look like a real shot of an existing object—at that point, clear AI-generated disclosure labeling matters).
- You decide to **ship or publish** an AI-generated (or AI-edited) image instead of reshooting it.
- Any generated image depicts a **real, identifiable person** (likeness/deepfake risk).
- You are preparing to show the **actual unannounced hardware design** outside the company and haven't checked design/utility patent filing timing first.
