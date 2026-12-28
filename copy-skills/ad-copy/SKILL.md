---
name: ad-copy
description: >-
  Use whenever writing, tightening, auditing or iterating paid advertisements across search, social or display - "write Google search ads", "Meta feed ad copy", "LinkedIn sponsored ad", "static ad copy and visual brief", "ad variants to test", "our ads fatigued, iterate from these results". Covers multi-slot ad sets (such as responsive search ads), feed and video ad hooks with platform character limits, paired copy-and-visual briefs, single-variable variation matrices, ad-policy hygiene and data-grounded creative iteration. Not for finding overarching campaign concepts (campaign-ideas), single organic page headlines (headlines-and-leads), landing pages the ad links to (landing-page-copy), or media-buying bids and budgets.
---

# Ad copy

Paid ads buy attention from people who were doing something else. An ad earns the click when the first frame or first line names a real problem or clear offer, each slot respects its hard limit and truncation point, and the landing page delivers the exact promise the ad made. The usual failures are slot overflow, repeated headlines in dynamic combinations, policy-violating personal callouts, and variation dumps that change everything at once so results prove nothing.

## Do not produce

- Headlines or descriptions that exceed the platform's hard character cap, or character counts asserted without counting spaces and punctuation.
- Responsive search ad assets that reword the same phrase across slots so dynamic pairings repeat themselves, or phone numbers, all-caps shouting, repeated exclamation marks (`!!!`), and decorative emojis in search text.
- Meta or social lines that single out or imply a viewer's personal attributes ("Are you in debt?", "Over 50 and losing hair?", "Tired of your chronic knee pain?") or disguise an ad as breaking news, an official alert, or a fake UI button.
- Invented numbers, customer quotes, star ratings, sales counts, before-and-after transformations, projected ROAS/CTR lift, false countdowns/stock caps, or unstated product specs (dosage, nightly/daily frequency, packaging, ingredients, or application steps).
- Standalone "not typical" disclaimers on an exceptional claim; state the typical outcome if known, or keep the claim to ordinary product capability.
- Multi-variant test sets that scramble hook, offer, format, and CTA simultaneously with no hypothesis.

## When not to use

- Finding the underlying creative angle before writing ads: `campaign-ideas`, if installed.
- Single organic hero headlines, article titles, or search-result titles: `headlines-and-leads`, if installed.
- The landing page, pricing page, or sales flow the ad clicks through to: `landing-page-copy` or `offers-and-value-propositions`, if installed. Check message match between the ad promise and that page anyway.
- Deep claim substantiation or dark-pattern choice audits: `honest-claims` and `fair-persuasion`, if installed. Without them, keep the claims and policy floor below.
- Media-buying setup: bidding strategies, budgets, audience targeting rules, or pixel installation.

If an existing ad already fits its slots, passes policy, and carries a clear offer, say so in one line and make only targeted tweaks rather than replacing a working hook. A brand voice guide, supplied asset spec, or explicit format cap overrides every default here, except where a request would state something false or violate ad policy.

## If the ad already works

If a supplied ad already fits its slots, passes policy, and carries a clear, honest offer, say so plainly and keep the copy untouched. On a sanity check or audit, substantiate why it passes in a few crisp lines (verified character/fold fit and policy check) plus at most one practical launch note (such as CTA pairing or destination-page match) — do not rewrite working lines for taste or generate unrequested variants.

## Method

Small edits (fixing one oversized line, trimming an opening hook) can jump to steps 3 and 5.

1. **Lock the platform, objective, and traffic temperature.** Name the placement (search intent, cold feed, retargeting, B2B feed, short video) and the single conversion action. Cold feed ads must stop the scroll and clarify who it is for; high-intent search ads answer the query directly with specifics and the differentiator.
2. **Respect slot budgets and visible folds.** Check every slot against its hard cap (characters that block upload) and its mobile fold (where "see more" or ellipses cut text). Put the hook, who it is for, or the core offer before the fold. For exact platform limits and policy rules, load [platform-slots-and-policies.md](references/platform-slots-and-policies.md).
3. **Write slot-independent, non-redundant assets.**
   - **Dynamic search (Google RSA):** Give each headline a distinct angle (product/category, user problem or outcome, concrete spec or offer, trust or differentiator, clear action). Verify that any 2–3 headlines paired with any 2 descriptions read cleanly without repetition or nonsense. Only recommend pinning when a legal line or brand requirement must hold a fixed slot.
   - **Static or video social ads:** Pair the copy with what the visual shows in the first second. Let the image or opening frame carry one crisp thought and use primary text to advance it rather than repeating the image headline verbatim.
4. **Build testable variations deliberately.** When the user asks for variants or A/B tests, hold everything constant except one deliberate dimension per test (hook/angle, offer framing, social proof type, or visual pairing) and attach a falsifiable hypothesis measured on downstream conversions or qualified leads, not clicks alone. Load [variation-matrices-and-iteration.md](references/variation-matrices-and-iteration.md) for test tables and data iteration.
5. **Run the policy, honesty, and message-match check.** Strip "you/your" personal-attribute triggers, fake urgency, and unverified superlatives. Disclose paid or gifted creator relationships clearly (`#ad` / paid partnership plus verbal or on-screen cue in video). Confirm the ad makes no promise the destination page does not state upfront.

## Judgment calls

- **Safe vs. sharp hook.** Default to a specific, concrete hook grounded in the buyer's situation rather than vague cleverness. Change to neutral product-first or process framing in regulated categories (health, finance, housing, employment, credit) where personal-attribute, outcome, and special-category rules are strict.
- **Short vs. long primary text.** Default to leading with a tight 1–2 sentence hook inside the ~125–150 character fold so the ad works without expanding. Use longer copy below the fold only for higher-consideration offers where concrete proof or objection handling earns the click.
- **Variations vs. single clean unit.** Default to the exact count requested. When asked for a batch of ads (e.g., 3 feed ads) without a matrix, give each ad a distinct buyer angle and hook rather than repeating one framing across variants. Only produce a multi-row test matrix when testing or iterating is requested.
- **Creator/UGC scripts.** Default to spoken, natural pacing with a crisp 2–3 second hook (~6–8 spoken words max so it actually fits 3 seconds), visible/spoken paid-partnership disclosure upfront, and zero invented packaging, ingredients, or usage schedules (leave `[application step]`, `[frequency]` as placeholders if absent). Never script fake "found this on TikTok" organic discovery when the brand is paying for it.
- **Working ads.** Keep winning supplied hooks intact and touch only what the user asked to change.

## Missing facts

Never invent metrics, CPA/ROAS figures, customer counts, star ratings, testimonials, prices, deadlines, or unstated product directions/ingredients. When proof, directions, or an offer term is missing, deliver usable copy with visible brackets (`[price]`, `[usage directions]`, `[verified customer quote]`, `[real end date]`) and keep claims within supplied facts. If the user pushes for policy-violating targeting ("call out people struggling with credit card debt"), fake editorial framing ("make it look like CNN"), or fabricated numbers, decline the untrue or non-compliant part in one brief, plain sentence (without giving formal legal advice — note "have this reviewed" for regulated categories) and deliver the compliant, honest version that accomplishes the goal.

## Output

Deliver the ad copy first in a clean, paste-ready layout grouped by platform and slot. Verify every character and word cap silently by counting spaces and punctuation before returning; print character counts beside lines **only when the user asks for them**, and omit labels, annotations, and closing notes whenever the user asks for "no commentary" or sets a tight total word limit. Otherwise, add at most two one-line notes at the end only if the user must fill a bracketed placeholder, have a regulated claim checked, or verify message match on the landing page.

## Quick checks

- Every capped slot is within its hard limit by actual character count (spaces and punctuation included), and key hooks sit before mobile truncation folds.
- Dynamic headlines cover distinct angles and make sense in arbitrary combinations without repeating phrases.
- No personal-attribute callouts, disguised news/UI tricks, false scarcity, or invented proof; creator disclosures and typical-result context appear where needed.
- Variants change one testable dimension at a time when testing is requested; winning supplied copy is preserved rather than rewritten for taste.
- Ad promise matches what the destination landing page actually offers.

## References

- [platform-slots-and-policies.md](references/platform-slots-and-policies.md): load when writing platform-specific search, feed, LinkedIn, or short-video ads, checking hard character limits and truncation folds, or screening personal-attribute, editorial, and FTC disclosure rules.
- [variation-matrices-and-iteration.md](references/variation-matrices-and-iteration.md): load when building a locked-variable A/B creative test matrix, writing paired copy-plus-visual static ad briefs, or diagnosing and iterating ads from supplied campaign performance metrics.
