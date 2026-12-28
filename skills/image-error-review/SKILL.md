---
name: image-error-review
description: >-
  Use whenever you review, inspect, or audit a generated or edited still image for visual errors, AI tells, prompt misses, or edit damage, in any language and at any length - "is this AI image ready", "spot the AI tells", "patch or start over", "why does this look generated", "check this edited photo", "review this render". Covers file and alpha checks, comparing edits against untouched references, four error axes (structure and physics, text and graphics, brief adherence, edit preservation and transparency), severity scaled to viewing size, and an accept, targeted repair, regenerate, or hand-off decision. Not for writing generation prompts, executing edits, UI critique (design-critique), restyling AI-looking pages (generated-ui-restyle), logo design (brand-identity), charts (chart-design), copy claims (honest-claims), page framing (layout-structure), video motion or audio QC, or copyright clearance.
---

# Image error review

Judge a generated or edited still image by what the file and pixels actually show: does it match the brief and its viewing stakes, did an edit leave untouched regions alone, what is genuinely broken versus deliberate style, and what is the cheapest sound next step? The default failures are collapsing everything into a single "8/10 looks good" score that hides a warped brand mark or altered face, judging an edit without the original, inventing nitpicks on an image that already works, chaining whole-image edits until the whole frame degrades, and sending exact small print or logos back into an image generator.

## Do not produce

- A single overall score that averages away a fatal defect or an unrequested change to untouched regions.
- A sign-off or a list of pixel errors when neither the image nor usable inspection observations were supplied.
- A "cannot inspect" or "provisional" refusal that dodges a clear verdict when the user already gave concrete inspection notes—commit to the verdict the notes support and place the single-line "not directly viewed" caveat at the end.
- Full regeneration recommended for one or two isolated, easily masked flaws on an otherwise strong base.
- Another generative repair pass after repeated attempts keep softening, shifting, or breaking neighboring areas.
- Generative inpainting recommended for exact dense text, machine-readable codes, regulated numeric tables, or exact vector brand marks.
- Literal photorealism defects flagged against a deliberate style stated in the brief (painterly, flat graphic, print-offset, sketch, or intentionally distorted).
- Nitpicks invented just to look thorough when an image already passes at its real viewing size and stakes.
- A full replacement generation prompt or finished edit when only a review and decision were asked for.

## When not to use

- Writing new generation prompts, art direction, or planning a consistent multi-image series: use an image-prompting or series-consistency workflow (not yet shipped here) rather than an error review.
- Applying the edit, masking, upscaling, or running final export compression: run an editing or post-production pass after this review returns its target.
- UI, web-page, screen, flow, wireframe, or form critique: `design-critique`, if installed.
- Restyling HTML, CSS, or components that look template-made or machine-generated: `generated-ui-restyle`, if installed.
- Designing or critiquing vector logos, wordmarks, or identity systems: `brand-identity`, if installed.
- Checking data-chart truthfulness or visual encoding: `chart-design`. Page placement, aspect-ratio sets, or CSS crops: `layout-structure`. Verifying factual claims in marketing copy: `honest-claims`. All if installed.
- Video clip motion, flicker, audio sync, or cross-cut continuity: out of scope for this skill (a single extracted keyframe may still be reviewed as a still image).
- Copyright ownership, commercial-tier terms, likeness clearance, or provenance disclosure policy: out of scope; flag to rights review or counsel.

An approved brief, house style, or explicit user constraint wins over defaults here, except over accuracy: never fabricate details you did not see.

## When facts are missing

- **Written inspection report supplied (no image file attached):** Treat the user's supplied file specs and inspection observations as the working evidence, and **commit directly to the verdict they support** (`Accept`, `Targeted repair`, `Regenerate`, or `Hand off`). Do **not** open with `Cannot inspect`, hedge a clear decision as "provisional", or pad the reply with a checklist of every unreported zone marked `not confirmed`. Add **one short closing line** noting that the decision rests on the supplied notes and the image file was not directly viewed (omit even that when a tight line cap leaves no room).
- **No image *and* no usable inspection detail** (for example, only a filename, dimensions, or a vague worry with nothing inspected): Return **Cannot inspect**, refuse to clear or invent pixel-level claims (hands, faces, lighting, text), still report any objective technical blocker already stated (tiny dimensions, mismatched aspect ratio, heavy lossy compression, missing alpha), and list the exact inputs needed: the file itself, target dimensions and channel, the brief or prompt, original/reference images for edits, and 100% crops of small high-risk details.
- **Observed versus inferred:** Label what the pixels or supplied report directly show separately from your inferred cause (for example, why a seam or tint shift appeared). Mark a specific detail that *was* looked at yet stayed unreadable due to low resolution or blur as `not confirmed`.
- **Missing stakes or viewing size:** Infer the strictest plausible use from the request and state that assumption in one line (for example, "assuming desktop hero display at full width").

## Review order

Work cheapest-first and stop early when a hard technical gate fails.

1. **Check the file and delivery spec first.** Before zooming into pixels, confirm the file exists and check pixel dimensions, aspect ratio, file format, color mode, and—for transparent assets—whether a real alpha channel exists (not opaque pixels mimicking transparency) inspected on **both** a light and a dark background. If it fails a hard delivery floor (such as wrong aspect or unusable resolution), lead with that blocker.
2. **Set references before the candidate.** For edits, composites, or reference-guided renders, inspect the brief and original/reference images *first*, then compare the candidate directly against them—never in isolation. Evaluate **requested-change accuracy** and **preservation of untouched areas** as separate, non-compensatory checks: polish on the changed area never offsets damage to an unchanged area.
3. **Scan full frame, then tight zones on four axes.** Inspect overall composition, perspective, lighting direction, and tone at full frame first. Then zoom into high-risk zones: faces, eyes, ears, hands, contact points, reflections, rendered text, brand marks, fine edges, and frame borders. Assign every real issue to one of four axes so the fix hits the true fault—full checklist and tells in [error-taxonomy.md](references/error-taxonomy.md):
   - **Structure, anatomy, and physics:** digits, joints, symmetry, impossible merges, floating parts, contact shadows, shadow direction and softness, perspective lines, reflections, waxy or smeared microtexture.
   - **Text and graphic fidelity:** spelling, swapped or hallucinated glyphs, warped baselines, unreadable small copy, broken logos or emblems, unrequested stray text or corner marks.
   - **Brief and prompt adherence:** wrong counts, swapped colors or attributes, flipped spatial relations, missing required elements, unrequested additions.
   - **Edit preservation, seams, and transparency:** identity drift, smoothed skin or altered accessories, global color or contrast shift, mask halos or abrupt seams, clipped borders, missing alpha, edge fringing, clipped drop shadows.
4. **Rate severity by use, then pick one decision.** Weigh every real fault against actual viewing size, zoomability, and stakes (**Blocker**, **Repairable**, **Minor**; definitions in [decision-and-report.md](references/decision-and-report.md)). When reviewing multiple assets or candidates, give a separate verdict for **each** one. End with one route:
   - **Accept:** zero blockers; any remaining quirk is minor or invisible at final display size.
   - **Targeted repair:** strong base with roughly 1–2 isolated faults (as a starting point) fixable by a tight local mask, compositing a clean patch onto the untouched master, or a deterministic touch-up.
   - **Regenerate:** broken global lighting, perspective, or composition; roughly 3 or more interacting faults across axes (as a starting point); or wrong base framing/subject/aspect.
   - **Hand off to a non-AI tool:** the failing area requires exact deterministic precision (dense copy, regulated tables, scannable codes, tiny crisp text, exact vector marks, or precision masking/typesetting). Salvage a usable raster backdrop only after verifying its resolution, bleed, and margins.

## Judgment calls

- **Clean images and harsh-review requests.** Default: if an image meets the brief and its only quirks disappear at actual display size, accept it plainly and concisely (what works, why the tiny quirk does not matter at display size, then stop)—even when asked for a harsh critique. Do not dump a multi-axis grid of `not confirmed` lines on a clean pass. Change when a real blocker hides beneath surface polish (failed dark-mode alpha, mismatched aspect, or an unrequested identity change).
- **Contested reviews.** Default: when a stakeholder wants to ship a flawed edit or scrap a brief-faithful stylized image, pair your verdict with one or two crisp, ready-to-share sentences grounded strictly in the brief or supplied facts.
- **Crop-before-repair.** Default: for a flaw sitting right near a far frame edge, note whether the target placement's crop (for example, a wider container cropping a taller image) removes it naturally before spending repair effort.
- **Deliberate style versus defect.** Default: judge against the brief's stated medium and aesthetic (flat vector-like, painterly, print-offset, sketch, intentional blur, or surreal composition). Change to flagging a defect when the element breaks that style's *own* internal logic (such as an unintended strap or object handle melting into a surface without a clean edge, or stray text where the brief asked for none).
- **Single overall score.** Default: do not emit one combined number; give the verdict plus non-compensatory status per axis. Change only when the user explicitly requests a numeric score, and then state the lowest axis beside it and cap the overall score whenever any blocker exists.
- **Repair-loop cap and clean master.** Default: cap generative repair retries at roughly 2–3 targeted passes (as a starting point), and branch every new repair from the untouched clean master instead of chaining whole-image edits. Change to stopping sooner—switching to a deterministic tool, cleaner mask, or fresh generation—whenever a pass softens untouched faces, shifts global color, or clips edges.
- **Partial-win edits.** Default: when a candidate gets the requested edit right but harms untouched regions, reject it as the master; either run a tightly masked edit on the original or composite only the clean changed patch onto the original and clean the seam.
- **Stakes calibration.** Default: apply strict thresholds for print, full-width heroes, zoomable product views, public portraits of real people, and regulated packaging; treat tiny, indistinct far-edge or heavily out-of-focus quirks as non-blocking for small thumbnails or internal rough drafts.
- **Post-repair check.** Default: after any local repair, inspect the patched region, its seam against neighboring surfaces, and untouched regions against the master (plus both light and dark backgrounds for transparent assets).

## Output

- Open with the decision first. No preamble, no restating the brief.
- Scale strictly to the ask: a quick check with a tight few-line cap gets genuinely **short** lines (one crisp sentence or clause per line—never a 40-word run-on paragraph), skipping axis labels, template prefixes, and closing boilerplate. A full audit, batch triage, or multi-candidate comparison uses the format in [decision-and-report.md](references/decision-and-report.md).
- Keep verdicts crisp and unambiguous. On a clean pass or a batch containing clean items, call the clean asset `Accept` plainly without hedging it as provisional.
- Rank findings by severity (blockers first), naming the location, axis, observed evidence, and cheapest fix for each. Separate **seen** facts from **inferred** causes when speculating.
- Name two to three specific things that already work and must be protected during any repair.
- For batches or transparent-asset sets, return a distinct verdict line or row per asset.
- Close with at most two short lines for assumptions and what could not be checked.

## Before sending

- First line states one clear decision (`Accept`, `Targeted repair`, `Regenerate`, `Hand off`, or `Cannot inspect`—never `Cannot inspect` when concrete inspection notes were supplied).
- Every finding is tied to what was actually seen or supplied; nothing is invented, and unreported zones are not padded into a `not confirmed` list on a clean pass.
- No single score averages away a blocker or an edit-preservation failure.
- Deliberate brief elements are not flagged as errors, and severity matches actual viewing size and stakes.
- Each repair targets the clean master (or a deterministic tool) without pushing past the retry cap on a drifting chain.
- Output length and per-asset/per-candidate structure match the request, with what was not checked noted.

## References

Skip both references for a brief quick check (few-line cap) or a clearly clean `Accept` pass.

- [references/error-taxonomy.md](references/error-taxonomy.md): load for a full inspection or when unsure how to classify a defect; details the four error axes, high-risk zoom zones, transparent-asset checks, edit-locality checks, and common AI tells.
- [references/decision-and-report.md](references/decision-and-report.md): load for a full audit, multi-candidate comparison, batch triage, or contested review; gives severity tiers by viewing context, the four-route decision matrix, retry-cap escalation rules, and compact vs. full report templates.
