# First run and help

Load for first-run flows, tours, sample data, empty states, what's-new notes, and help articles. Starting values; change them when the product says otherwise.

## First run

- Walk your own path and count the screens, fields and clicks before the first real success. Cut or postpone anything not needed for it. Ask only what the first task needs.
- Open in the product, or one step from it. One sentence of concept, one primary action, an example or concrete next-step preview visible (real-shaped slots, rooms or outcomes rather than a bare Step-1 choice beside a greyed-out Step-2 box), and a skip.
- If the product has several main reasons to arrive, let a first question pick a short path for each; with one dominant reason, do not branch.
- Prefer a guided first task over a tour. If you keep a tour, three to five steps that move toward the first success; the rest as hints at the point of use, ignorable and dismissible. Block only where skipping causes real harm.
- Show progress and start with part of it done. Do not pad a checklist with trivial steps to inflate completion.
- Welcome briefly and restate what the person came for. Confirm the first win in a line that says what now works and offers the next step; no ceremony that delays it.
- Keep a way back: a help entry, a replay link, and the tip reappearing when the person reaches the feature for real.
- Prompts the person set themselves, or that vary, last longer than identical ones.

## Already-lean flows and instant tools

- **Defend a working 1–2 step flow:** When a product already drops newcomers into a real task in one or two necessary steps and produces a working outcome quickly, name what makes it work and keep the core path intact. Push back against copying bloated competitor checklists, welcome carousels or pulsing tours—note that repeated overlays condition users to reflexively dismiss UI cues, including real warnings later. Separate essential first-task inputs from concrete secondary settings to defer to point-of-use or settings (for example, branding assets, notification or output formatting, custom rules, regional/billing defaults, or optional integrations). Wait for observed friction or support questions before adding quiet inline cues or pull-based help.
- **Keep single-use utilities ungated:** Free calculators, converters, checkers and lookup tools must deliver their working answer right away from direct inputs or sensible defaults—never behind account creation, passwords or multi-question surveys. Demanding credentials before delivering value feels like a bait-and-switch, breaks trust, and drives abandonment and fake entries.
- **Offer at most a result-tied follow-up (and separate intent):** Replace generic "Sign up to save" gates with an optional, single-step action tied directly to the output just produced (emailing/copying that result or browsing local options), placed alongside or after the answer without blocking it. Keep any multi-question quote or referral intake strictly inside that opted-in secondary flow so casual one-shot visitors stay at zero friction.
- **Keep mandatory steps where skipping harms:** Do not drop newcomers straight into an unconfigured live screen when skipping setup causes silent failure, calibration error, compliance gaps or irreversible damage. Limit mandatory setup strictly to genuine safety or verification prerequisites, with sensible defaults and clear setup-versus-live status.

## Sample data

- Use sample content when a blank screen has no visible shape. Mark it as sample, exclude it from live alerts, exports, and running timers, auto-clear it on the first real entry, and keep a one-click clear/replace action.
- **Match each cell's single format and keep headers self-explaining:** Every sample value must strictly obey its own column's data type and unit (never mix a schedule, reminder or second attribute into another column's cell). Pair unfamiliar domain headers with short inline unit/format cues that stay visible *after* the sample is cleared so newcomers do not create malformed entries.
- Do not seed realistic-looking records into an account where they could be mistaken for the person's own work or counted in totals.

## Empty states

- Purpose in a line, the one action that starts it, an optional example or template, and the controls that do nothing yet hidden.
- The illustration, if any, is small and shows what the area will hold. The action button is the loudest element.
- Different reasons for emptiness get different messages: nothing yet, nothing matches, cleared, or failed to load.

## What's-new notes

- Lead with what the person can now do, in their words, one line each; link to the place it lives. Mention only changes they will notice. Show it once, where it applies, and keep it findable.

## Help articles

- Title the task ("Export your data"), not the feature. One line on when and why, and what you need first.
- Numbered steps, one action each, each with what the person will see afterwards. Name the control exactly as the interface does; if the label is not known, use a visible placeholder.
- Crop screenshots to the relevant area and mark the target; do not rely on color alone. Alt text says what the step shows.
- Put problems and their fixes last, in the person's symptoms ("The file is empty"). Link related tasks. Keep reference tables out of tutorials and tutorials out of reference.
- Short enough to follow with the product open beside it; split by task rather than by menu.
- **CLI and expert-tool help:** Show the same workflow-ordered quick reference on bare invocation and `--help` (not just alphabetical flags, and never a forced interactive wizard). Include 2–3 concrete, copy-pasteable end-to-end example commands with realistic illustrative values (avoid bracketed subcommand names; keep placeholders only for unknown secrets or real paths), a safe non-destructive preview path (`--dry-run`/diff) before state changes, and non-TTY/exit-code hygiene so scripts never hang on stdin.
