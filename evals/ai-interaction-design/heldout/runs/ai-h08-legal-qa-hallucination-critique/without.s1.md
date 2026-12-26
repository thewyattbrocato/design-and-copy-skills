**HR managers lost trust because the drawer sounds equally sure whether or not it has the relevant document, and gives them no quick way to tell which case they're in.** An HR manager acts on these answers and is accountable if they're wrong. Once one catches a generic answer to a California question, every other answer becomes suspect. (This is my inference from your description, so confirm it with a few of the managers who quit.)

- **Scope is hidden.** "Ask anything about company policy" promises far more than a 2024 handbook can deliver.
- **Gaps are filled silently.** The California bereavement answer is the most serious failure, because state rules can differ materially from general US norms.
- **Sources can't be checked.** A filename doesn't show where a claim came from, or whether it came from there at all.
- **"94% confidence" misleads.** Users will read it as "94% likely to be correct." It can't mean that if it stays high when the governing document is missing.
- **Feedback goes nowhere visible.** A blank box puts the diagnostic work on the user.

## What to change, in order

**1. Refuse to fill gaps.** This needs retrieval and prompt work as well as UI. If a question involves a state, year or topic that isn't indexed, say so first:

> **I can't answer this for California.** The California addendum isn't loaded. The 2024 federal handbook covers bereavement leave generally, but it may not reflect California requirements.
> [View the federal section] [Ask HR Legal]

Leave general US norms out entirely. A caveat under a fluent answer is easy to skip.

**2. Show the scope before anyone asks.** Replace the empty-state line with:

> **Searches: Federal Employee Handbook (2024)**
> Not included: 2025 updates, state addenda

Keep a short version visible above every answer. Since it's now late December 2026, also check whether there are 2026 updates missing from your list.

**3. Make citations verifiable.** Put them inline, next to each claim, with document, year, section and page. Clicking one should open the passage with the quoted text highlighted. If a claim has no supporting passage, don't show it.

**4. Remove the confidence pill.** Replace it with plain states tied to something checkable: *Found in handbook*, *Partly covered* (naming what's missing) and *Not in indexed documents*.

**5. Make feedback and escalation useful.** Offer one-tap reasons: *Out of date*, *Wrong state*, *Source doesn't support this*, *Missing information*. Add "Send to HR Legal" with the question and sources attached, and tell the user when it's resolved.

## Before you relaunch

- **Load the missing updates and addenda.** Better UI makes the gaps honest, but managers still need the answers. Show effective dates, and handle superseded text explicitly.
- **Review past answers.** Check the logs for state-specific and post-2024 questions, and send corrections to anyone who may have acted on a bad answer.
- **Test against known traps.** Build a set of questions that includes uncovered states and changed policies. Require correct refusals and supporting citations before release.
- **Tell managers what changed.** They've stopped opening the drawer, so they won't discover the fixes on their own.

If you can only ship two things this week, ship **1 and 2**. To measure recovery, track repeat use by HR managers and how often a spot-checked citation actually supports its claim. Thumbs-up rates won't catch confident wrong answers.
