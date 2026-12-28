**No launch blockers.** As described, Harborline Transit’s workflow is already sound and ready to ship. It addresses the real commercial, copyright, privacy, and transparency risks without over-claiming or creating unnecessary friction.

### Why each pillar holds up
- **Generation & licensing:** Using an eligible enterprise paid tier whose commercial terms cover your org size—and excluding third-party partner models and non-commercial weights—avoids the most common licensing traps (partner-model carve-outs, revenue/headcount thresholds, and non-commercial restrictions).
- **Input & depiction clearance:** Brief-driven prompts with zero third-party logos, copyrighted characters, or real people’s faces steer clear of the main trademark, derivative-input, right-of-publicity, and deepfake risks.
- **Authorship & records:** Keeping key art original and human-authored in-house, limiting AI to background texture fills, archiving layered source files, and not claiming exclusive copyright on the AI fills aligns cleanly with U.S. Copyright Office guidance (Part 2, Jan 2025): the human-authored vector art, selection, and layout remain protectable while raw AI fills are excluded.
- **Provenance & disclosure:**
  - `compositeWithTrainedAlgorithmicMedia` is the right IPTC controlled-vocabulary choice for a hybrid human + generative-AI image (rather than `trainedAlgorithmicMedia`, which implies purely AI-generated).
  - Stripping only GPS/camera EXIF while preserving valid C2PA Content Credentials balances privacy and provenance properly.
  - The visible **“AI-assisted background”** note beside the credits meets—and generally exceeds—current deployer requirements:
    - **EU AI Act Article 50** (in force Aug 2, 2026) targets deepfakes (realistic depictions falsely appearing authentic) and certain public-interest text. Non-realistic vector illustrations with AI texture fills typically fall outside the deepfake trigger, and even where the artistic/creative disclosure rule applies, an unobtrusive note beside the credits satisfies the requirement not to hamper display or enjoyment.
    - **California AI Transparency Act (SB 942, as amended by AB 853 and SB 1000)** places its latent-disclosure and verification-tool duties on *covered providers* of generative AI systems, not commercial deployers using an enterprise tool. Keeping the provider’s metadata intact and displaying a credit note goes beyond baseline deployer duties.
    - **California SB 1050** (effective Jan 1, 2027) applies to ads featuring *realistic* AI-generated human “synthetic performers,” so stylized vector illustrations with AI background textures don’t trigger it—just keep that boundary in mind if Q4/2027 creative ever moves toward realistic human figures.

### Quick non-blocking checks (worth confirming, not launch blockers)
1. **Validate the *final* exported file:** Confirm the C2PA signature validates *after* EXIF stripping and compression (post-signing byte changes break hard-binding hashes). Expect some third-party social platforms or CDNs to strip JUMBF/C2PA blocks on ingest—that’s a platform limitation, not a defect in your export.
2. **Confirm full IPTC URI format:** Verify your pipeline writes the canonical URI (`http://cv.iptc.org/newscodes/digitalsourcetype/compositeWithTrainedAlgorithmicMedia`) where downstream tools expect it.
3. **Spot-check accuracy & paper trail:** Quickly eyeball final background fills for accidental lookalike signage/marks, confirm no single asset used AI beyond the background (so the “AI-assisted background” label stays strictly accurate), and stash the active enterprise tier/model-version record with the archived layered files (plus verify contractor IP assignments if any non-employees contributed key art, and confirm IP indemnity terms if Harborline relies on them).
4. **If you register copyright later:** In any future U.S. copyright filing covering the key art, explicitly disclose the AI-generated elements (if more than *de minimis*) and disclaim the background fills.

*(Workflow and standards review only—not formal legal advice; have counsel sign off if your campaign includes realistic human depictions or regulated transit claims.)*
