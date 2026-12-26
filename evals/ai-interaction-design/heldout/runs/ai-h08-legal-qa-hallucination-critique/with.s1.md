**The drawer sounds equally sure whether or not it has the right document.** "Ask anything about company policy" promises full coverage, the index holds only the 2024 handbook, and the California answer fills the gap without saying so. An HR manager who catches one answer like that can't tell which others are safe, so they have to check every one, and the tool no longer saves them time.

The rest of the design makes this worse:

- **"94% confidence"** looks like a measure of correctness. Unless you've calibrated and validated it, remove it.
- **Filename-only sources** make checking an answer mean searching a whole PDF.
- **A blank "Tell us why"** puts the work on the user and doesn't capture what kind of failure happened.

I'm assuming "federal handbook" means your company-wide US handbook, and that managers act on these answers for real employee decisions.

## What to change, in order

**1. Stop answering outside the indexed sources.** This needs retrieval and prompt work as well as UI. If a question names a state or topic you don't cover, say so in the first line:

> **I can't answer this for California.** The California addendum isn't loaded. I searched only the 2024 Employee Handbook.
> [Show what the 2024 handbook says (not California-specific)] [Ask HR Legal]

This matters for your example: California law has its own bereavement leave requirement, so an answer based on general US norms could understate what an employee is owed.

**2. State coverage before anyone types.** Replace the empty-state line:

> **Answers come from: 2024 Employee Handbook (company-wide)**
> **Not included:** 2025 and later updates, state addenda. Verify current and state-specific rules with HR Legal.

Repeat a short "Searched: 2024 Handbook" line on every answer. Add three or four starter questions that you've tested against that handbook.

**3. Cite each claim and show the passage.** Put a marker after every rule, number or deadline. Clicking it opens the highlighted quote with document title, section, page and effective date. Replace "Sources (4)" with only the passages the answer actually uses.

**4. Remove the confidence pill.** Replace it with facts a manager can check: "Source dated 2024; later updates not loaded" or "No matching passage found."

**5. Make feedback specific.** Thumbs-down should offer one-tap reasons: *Wrong or outdated*, *Missing my state*, *Source doesn't support this*, *Didn't answer*. Add an optional note and attach the question, answer and passages automatically. Route wrong-policy reports to a named owner.

## Before you relaunch

- **Check past answers.** Review the logs for state-specific and post-2024 topics, and tell affected managers, since some may have acted on them.
- **Load the 2025 and later updates and the state addenda.** Honest labels stop the tool from misleading people, but they don't make it useful enough to return to. Where documents conflict, show both passages with their dates.

Items 1, 2 and 4 are the first release, with item 1 the priority. Items 3 and 5 follow. To win managers back, tell them plainly what was wrong and what changed, then test with a few of them using their own past questions, including ones the tool should decline.
