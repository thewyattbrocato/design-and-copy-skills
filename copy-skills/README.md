# copy-skills

This folder holds the copywriting skills. They follow the same rules as the design skills in `skills/`: each is a short instruction set with one job, the wording is original with no excerpts from other works, and a skill is added only after its held-out eval passes its held-out eval gate (see [evals/README.md](../evals/README.md); other rules are in [CONTRIBUTING.md](../CONTRIBUTING.md)).

14 skills are here: campaign-ideas, content-strategy, editing-and-cutting, email-and-sequences, fair-persuasion, headlines-and-leads, honest-claims, landing-page-copy, offers-and-value-propositions, plain-language-and-accessible-copy, positioning-and-messaging, technical-documentation, ux-microcopy and website-copy-audit. They are listed, with their held-out results, in the [top-level README](../README.md). `plain-language-and-accessible-copy` and `technical-documentation` are Antigravity-tested (generator `agy:gemini-flash-next`, judge `agy:gpt-6.3-astra-medium`); the other twelve were tested on Claude. To install one, copy its folder to wherever your agent looks for skills; the README's Install section has the commands.

Copy tasks use the `write` eval kind, and their prompts supply a fact sheet so a judge can see when a draft invents a claim. See [evals/SCHEMA.md](../evals/SCHEMA.md).
