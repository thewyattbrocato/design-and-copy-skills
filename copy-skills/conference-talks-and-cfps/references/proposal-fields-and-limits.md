# Proposal fields and limits

Load this file when drafting a full CFP submission pack, writing individual form fields (title, abstract, takeaways, bio, reviewer notes), proposing a hands-on workshop, or tightening text to a strict character or word limit.

## Field anatomy (attendee vs reviewer)

Include **only** the fields the form or user asks for. When a full submission pack is requested, keep public fields strictly separate from reviewer-only fields:

### Public / attendee-facing fields

- **Title** (plus 2–3 distinct options only when drafting a full proposal or asked): Promise a specific problem, trade-off or method. Favor concrete nouns and tensions over broad labels. Never promise five topics or clickbait outcomes.
- **Abstract**: Aim for a tight opening hook (the real pain or surprising failure), the concrete core of the talk (what actually happens, what trade-off is unpacked), and the closing promise (what attendees can do afterward). Match the audience level in plain language; name prerequisites inside the abstract or dedicated field so newcomers and veterans self-select honestly.
- **Takeaways** (starting point: 3–4 items for a standard session, 3–5 for a workshop, 1 for a lightning talk): Begin every item with an observable verb (*spot*, *compare*, *design*, *measure*, *avoid*, *configure*). Reject noun-list topics ("History of...", "Introduction to...", "Best practices").
- **Audience & prerequisites**: Name the role, experience band and exact prior familiarity required (e.g., "comfortable writing basic SQL and reading query plans"). Do not write "everyone".

### Reviewer-only fields

- **Timed outline**: Break the slot into blocks whose minutes add up exactly to the allotted length (note explicitly whether Q&A is inside the slot or separate). Each block states *what* is covered and *why* it earns those minutes — not vague labels like "Main content (20 min)".
- **Notes to organizers / pitch**: Answer what reviewers cannot deduce from the public blurb: *why this matters now*, *what makes this distinct from a generic intro*, *what evidence or experience grounds it*, and *any honest trade-offs or limitations* (including confirming it is not a product pitch when relevant). Keep it concise and factual.
- **Speaker bio** (only when requested or part of a full pack): Lead with current role/hands-on work directly relevant to the topic. Use third person when requested or standard for conference programs, varying pronouns/sentence openings naturally (and using the speaker's name or neutral phrasing if pronouns are not given). Skip buzzwords, filler superlatives and inflated labels. Keep the *public* bio confident and grounded in concrete systems maintained, migrations completed, failures analyzed or internal workshops led — do not awkwardly announce "first-time external speaker" in the public bio when honest role phrasing already stands on its own.
- **First-time speaker framing (reviewer-only note)**: Lead with direct operational ownership of the problem this talk covers, briefly note relevant internal sessions or work as honest context, **do not volunteer unrequested lists of absent papers, repos or prior conferences**, and proactively lower committee risk (for example, offering a detailed outline, draft walkthrough or short dry run).
- **Supplemental links**: List only URLs supplied by the user; otherwise place a clear `[link]` item in the pre-submit verification list instead of fabricating repo, slide or video URLs.

## Hard caps and counting rules

Program-committee forms silently truncate or reject submissions that exceed limits by a single character.

- **Characters vs words**: Confirm which limit the form enforces. Character limits normally count letters, spaces, punctuation and line breaks.
- **Verify rather than guess**: If a shell or counting tool is available, run an exact count silently on the raw field text. If counting by hand, recount tightly and label the count as *approximate* — never leak failed tool/command errors into the reply.
- **Keep metadata out of paste-ready copy**: Put `(612 / 650 chars)` or `(74 words)` in the heading or a clean line *outside* the copy-paste block so the author never accidentally pastes a counter into the form.
- **How to trim without losing voice**: Cut meta-framing ("In this talk we will explore..."), duplicate setup clauses, weak adverbs and stacked adjectives before touching concrete specifics or voice. Stop trimming once you sit cleanly under the cap — over-trimming flattens cadence and cuts phrasing the limit had room to keep. Never delete a required fact, scope qualifier or prerequisite just to hit a shorter cap. For a pure trim ask, return *only* the trimmed text and its concise count label (zero extra headings, praise lines, edit logs or disclaimers).

## Starting-point slot budgets

All figures below are starting points; follow the conference's exact instructions first.

| Format | Typical slot | Scope ceiling | Suggested structure |
|---|---|---|---|
| Lightning | 5 min | 1 idea, 1 takeaway | ~30s hook -> ~3.5m single example/trade-off -> ~1m takeaway |
| Short talk | 15–20 min | 1 core arc, 2 points | ~2m setup -> ~11–14m core -> ~2–4m takeaway/wrap |
| Standard talk | 25–40 min | 1 core arc, 2–3 points + optional tight demo | ~3–4m context -> ~18–26m substance/trade-offs -> ~4–10m wrap/Q&A |
| Workshop | 90–180 min | 2–4 hands-on labs with clear checkpoints | Short intro -> alternating short briefings & labs -> explicit break(s) -> recap/troubleshooting buffer |

For **hands-on workshops**, reviewers look specifically for logistical credibility:
- Explicit **break timing** (e.g., 10–15 min midpoint break for 180-min sessions).
- Clear **setup and offline expectations** (pre-installed tools, local/offline dataset option if venue Wi-Fi stalls, backup repo/checkpoint branch — using `[placeholder]` if not yet confirmed).
- **Lab checkpoints** showing what every participant produces by the end of each block, plus time buffered for stuck attendees.
- **Exact benchmark scope** if citing dataset size or timing (state clearly when a benchmark ran on synthetic local data or a specific laptop class rather than generalizing).

## Pre-submit verification checklist (when facts are missing)

When drafting from rough or incomplete notes, keep all gaps out of polished claims and collect them beneath a horizontal rule at the end:

- Unconfirmed metrics, savings, traffic scale or dates to measure or remove before submitting.
- Real scope check: verify staging vs production, synthetic vs live data, and internal vs external talks.
- Missing URLs, tool versions, co-speaker approvals or employer sign-offs required by the form.
- Note whether each strict character/word cap was counted exactly or should be checked in the submission box.

## Invented worked example (domain unrelated to evals)

Scenario: rough notes from a baker's software engineer pitching a 30-minute talk on keeping regional bakery cash registers running during short internet outages. No metrics supplied; internal lunch-and-learn only.

- **Public title options** (note: only include multiples for full proposal drafts):
  1. *Selling Bread When the Router Dies: Conflict Rules for Offline Point-of-Sale*
  2. *Syncing 200 Cash Registers Without Losing Receipts or Double-Charging* *(only valid if "200" was in the brief — omit any unstated count)*
- **Better grounded title**: *Selling Bread When the Router Dies: Practical Offline Sync Trade-offs*
- **Abstract fragment (public)**: "When a morning Wi-Fi drop freezes a bakery register, the line walks out in minutes. This talk walks through how we redesigned local receipt queues and conflict rules so staff kept ringing sales offline, then reconciled orders without silent duplicates. Attendees should know basic relational SQL and REST APIs. You will leave able to map which state transitions are safe offline, spot silent retry bugs, and pick reconciliation defaults before an outage hits."
- **Reviewer-only note fragment**: "Pat directly built and maintains the offline receipt queue described here, and previously ran this walkthrough for our internal engineering team. This is Pat's first external conference talk; I am happy to share a full section outline or record a short dry run if helpful. No vendor affiliation. Outline fits the 30-minute slot, with the final five minutes reserved for Q&A."
- **Bio fragment (honest, no inflation)**: "Pat Rivera is a backend engineer working on retail checkout reliability. Previously, Pat shared this offline-sync architecture in an internal engineering session."
