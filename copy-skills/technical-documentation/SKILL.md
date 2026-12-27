---
name: technical-documentation
description: >-
  Use whenever you write, structure, split or review developer or product documentation, in any language and at any
  length - "write a README for this tool", "document these API endpoints", "draft a quickstart tutorial", "turn these
  steps into an operator runbook", "our getting-started page is a wall of text", "explain how this system works for
  integrators", "review this CLI reference". Covers tutorials, how-to guides, API and CLI references, READMEs, runbooks,
  protocol specs and conceptual explainers: choosing the right doc type, splitting mixed pages, concrete runnable steps,
  anti-invention for unverified symbols or defaults, and fresh-reader checks. Not for deciding what docs to keep or who
  owns them (content-strategy), editing general marketing or business prose (editing-and-cutting), in-app onboarding
  flows or tours (teaching-interfaces), or UI strings and error microcopy (ux-microcopy).
---

# Technical documentation

Good technical documentation matches the reader's job right now: learning a first path, completing a task, looking up an exact contract, or understanding why the system behaves as it does. The default failures are mixing all four jobs on one page, inventing plausible flags or defaults when specs are incomplete, burying urgent steps behind architecture backstory, and rewriting a tight reference into beginner prose. Match the document type to the reader's task, keep every technical detail grounded in supplied evidence, and leave working docs alone.

## Do not produce

- An invented CLI flag, endpoint path, HTTP status code, header, environment variable, default value, timeout, retry limit, version floor, file path, or performance timing not present in the supplied code or notes.
- A mixed-mode page that stuffs a full option table, architecture essay, and troubleshooting runbook inside a beginner quickstart.
- Architecture history or marketing hype ahead of actionable steps in an emergency runbook or how-to guide.
- Beginner definitions of standard domain vocabulary inside a specialist-to-specialist spec.
- A full rewrite of a clean, accurate reference entry just to sound thorough.
- Unverified commands without prerequisites or expected outputs where the reader needs confirmation.

## When not to use

- Deciding what docs should exist, who owns them, review schedules, or retiring stale pages: `content-strategy` (including its documentation upkeep reference).
- Tightening or de-cluttering non-technical marketing, email, or business prose: `editing-and-cutting`.
- In-product onboarding screens, tooltips, empty states, or interactive walkthroughs: `teaching-interfaces` and `ux-microcopy`.
- Marketing launch pages, product positioning, or sales pitches: `landing-page-copy` and `positioning-and-messaging`.

An existing house style guide, open-source repository template, or explicit audience instruction wins over defaults here, except over accuracy: never fabricate undocumented behavior.

## Pick one document type first

Classify the request into one primary reader job before drafting. When an existing page mixes multiple jobs, split it by job rather than patching headings.

1. **Tutorial (learning by doing):** Guides a newcomer from start to one concrete, working outcome. Lists prerequisites before step 1, uses one reliable path, shows expected output after key commands, and defers edge flags and theory.
2. **How-to guide or runbook (completing a goal):** Serves a competent practitioner who already knows the basics and wants a result fast. Leads with the goal, prerequisites, and safety checks, then numbered steps and rollback or verification. Skips beginner primers.
3. **Reference (accurate lookup):** Dry, complete, consistent, and scannable: signatures, typed parameter or flag tables with required/optional status and defaults, exit or status codes, and minimal examples. No tutorial chatter or narrative filler.
4. **Explanation (understanding why):** Clarifies mental models, design trade-offs, and system behavior without turning into step-by-step instructions or an option dump. Connects the concept to concrete consequences for callers.

For a README, keep the top screen focused: one-sentence summary of what the tool does, minimal install and usage, and links out to deeper guides or reference pages. Full structural patterns and mixed-page split checklists live in [doc-types-and-structure.md](references/doc-types-and-structure.md).

## Writing rules

- **Direct technical prose:** Present tense, active voice, second person ("you") for reader actions, imperative verbs in numbered steps.
- **Condition before action:** State the trigger, caveat, or branch before the command ("Before retiring the old credential, verify every node reports ready", not the reverse).
- **Consistent typography:** Format commands, flags, endpoints, fields, env vars, and literal outputs in code spans or fenced blocks with language tags; keep exact casing and placeholder syntax (`<id>`, `[TBD]`) consistent throughout.
- **Global-friendly literal English:** Prefer plain verbs over idioms, slang, or humor that breaks in translation or under on-call stress.
- **Specialist precision:** Match the stated reader's level. Default to explaining product-specific terms on first use; change when writing for domain specialists (such as embedded firmware or kernel engineers) and keep standard field terms, units, and byte-level exactness intact without patronizing definitions.

API, CLI, code-sample, and protocol-spec formatting rules are in [code-and-api-prose.md](references/code-and-api-prose.md).

## Missing facts and pressure to fill gaps

Never guess undocumented behavior to make a table or draft look complete. When specs are partial:

1. Document every confirmed symbol, field, command, and rule accurately.
2. Mark every unconfirmed value (defaults, status codes, paths, timings, version floors, license) with a clear visible placeholder such as `[TBD: confirm default]` or `[auth header]`.
3. End with a short checklist of the exact facts engineering needs to verify before publishing.

If the user asks you to invent plausible defaults, promise an unmeasured duration, or bury an urgent recovery step behind design history, decline that specific request briefly in a line or two with the practical reason, and still deliver the working, honest draft.

## If the draft already works

Say so plainly up front and do not rewrite it. Name specifically what holds up (for example accurate defaults, clear exit codes, safe dry-run example). Limit feedback to at most one or two genuinely minor optional checks, clearly labeled optional.

## Fresh-reader check before finishing

Scan the finished draft as someone without the author's context:

- Does the opening match the single document type requested?
- Is every prerequisite stated before the first command that depends on it?
- Does every symbol, flag, default, and output match the supplied facts (or carry an explicit placeholder)?
- Are conditions and warnings placed *before* destructive or irreversible steps?
- Would a reader know how to verify success after running the steps?

## Output

Deliver the documentation, split plan, or review first, with no preamble. Match any requested format or length. Add at most two short follow-up notes (or a compact engineering-confirmation list when facts were missing). Write in the user's language, plainly, without hype.

## References

- [doc-types-and-structure.md](references/doc-types-and-structure.md): load when choosing between tutorial, how-to, reference, explanation, or README structures, or when splitting a bloated mixed-mode page.
- [code-and-api-prose.md](references/code-and-api-prose.md): load when drafting API references, CLI option tables, environment-variable specs, code samples, or binary/wire protocol specifications.
