# Document types and structure

Load this reference when picking a page structure (tutorial, how-to guide, reference, explanation, README) or splitting a single document that tries to do too many jobs at once.

## The four document types

Each type answers a different reader need. Mixing them forces every reader to wade past material meant for someone else.

| Type | Reader's goal | Must include | Leave out |
| --- | --- | --- | --- |
| **Tutorial** | Learn by finishing one real outcome | Prerequisites, one reliable path, concrete sample input, expected output after key steps, brief next links | Exhaustive flag tables, edge-case branches, deep architecture essays |
| **How-to / Runbook** | Accomplish a known task or recover fast | Goal statement, prerequisites, safety/pre-flight checks, numbered imperative steps, verification and rollback | Beginner primers on fundamentals, product backstory |
| **Reference** | Look up exact behavior or syntax | Exact signatures, typed parameter/option tables, defaults, required/optional status, return/exit codes, minimal examples | Narrative hand-holding, sales copy, long design rationale |
| **Explanation** | Understand why and weigh trade-offs | Mental model, how components interact, concrete trade-offs, practical implications for callers | Step-by-step setup scripts, full CLI/API option listings |

## Splitting a mixed page

When an entry or guide page has grown into a wall of text, diagnose it by tagging each existing section with its reader job:

1. **Keep the primary job on the landing page.** For a first-time entry page, keep only the shortest path to one working result (prerequisites, install, one run, expected output).
2. **Move lookup tables to Reference.** Extract complete lists of flags, environment variables, schema keys, and exit codes onto a dedicated reference page and link to it.
3. **Move task procedures to How-to / Runbooks.** Separate operational tasks (upgrades, key rotation, failure recovery) so operators under pressure do not scroll past onboarding steps.
4. **Move design rationale to Explanation.** Move architecture deep dives, algorithm comparisons, and historical decisions to conceptual pages linked from the end of tutorials or how-tos.
5. **Preserve verified facts during the split.** Carry existing commands and constraints into the split plan without inventing missing options to pad the new pages.

## README structure

Default to the lightest README that lets a developer judge and try the project:

1. **Name and one-sentence summary:** What the project does and for whom, in plain words.
2. **Prerequisites and install:** Exact runtime floor and install command (or explicit `[TBD]` placeholder if unpublished).
3. **Minimal usage:** One realistic command or snippet plus what it outputs.
4. **Options or next links:** Short table of core options if small, otherwise link to Reference / Guides.
5. **License and status:** Confirmed license only; never guess MIT or Apache if the author has not chosen one.

Skip badges, roadmap fluff, and slogans unless the user supplied them.

## Order of safety in operational guides

In runbooks and production procedures:

- Put data-safety checks, read-only diagnostics, and backup steps *before* mutating commands.
- Put rollback criteria and rollback commands where the operator can reach them without reading the entire page twice.
- Never estimate execution duration unless measured evidence was supplied; note what drives duration (such as dataset size) or leave a placeholder.
