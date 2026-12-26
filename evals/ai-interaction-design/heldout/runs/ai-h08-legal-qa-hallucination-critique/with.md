HR managers lost trust because **the drawer looks equally sure whether or not it has the right document, and gives them no quick way to tell which case they're in.** One wrong answer then puts every answer in doubt, and checking them means redoing the research by hand.

I'm assuming managers use these answers to tell employees what they're entitled to.

| Cause | What the manager experiences |
|---|---|
| Scope is hidden and overstated | "Anything about company policy" really means one 2024 handbook |
| Gaps are filled silently | A California question gets a general US answer that reads like company policy |
| Sources can't be checked | Four filenames don't show which passage supports which claim |
| "94% confidence" | Precise-looking reassurance with nothing to explain it, possibly shown on wrong answers |
| Feedback is vague | A blank box asks them to diagnose the failure, with no visible result |

The California case is the most serious. State law generally requires employers with 5 or more employees to provide up to five days of bereavement leave, while a "typical US" answer is often three days. A manager could have denied someone leave they were owed.

## What to change, in order

**0. This week**
- Check the query logs for state-specific and post-2024 questions, and send corrections to anyone who got a bad answer.
- Load the state addenda and the current updates. Since it's now late 2026, check for 2026 revisions as well as the 2025 ones.

**1. Refuse to fill gaps.** Say what's missing in the first line:

> **I can't answer this for California.** The California addendum isn't loaded. I searched only the Employee Handbook (2024).
> [Open the California addendum] [Ask HR Legal]

This has to be enforced in retrieval and answer logic, not just styled in the UI. Check which states and dates the question needs against what is indexed. If the state is unclear, ask.

**2. Show the scope before and during every answer**

> **Answers from:** Employee Handbook (2024)
> **Not included:** 2025 and later updates, state addenda

Repeat a short version above each answer. Replace "Ask anything" with "Ask about the 2024 handbook", plus two or three starter questions you've confirmed it answers correctly. Update this line automatically from the index so it can't go stale.

**3. Cite each claim.** Put a marker next to each rule, number or deadline. Clicking it should open the highlighted passage with document title, section, page and effective date. If no passage supports a claim, don't present it as policy.

**4. Remove the confidence pill.** Use statements a manager can act on: "Found in §[section]", "Not in loaded documents", or "Sources disagree", with both passages and dates shown.

**5. Make feedback specific.** Offer one-click reasons: *Wrong or outdated*, *Missing my state*, *Source doesn't support this*, *Didn't answer*. Attach the question, answer and sources automatically, name an owner, and tell the reporter when it's fixed.

## Before relaunching
- **Test set:** have HR write real questions, including ones the drawer should refuse. Require no unsupported answers on those before release.
- **Relaunch message:** say plainly what was wrong, what's loaded now and what still isn't. A quiet redesign won't bring back people who've stopped opening it.
- **What to measure:** return use, how often citations are opened, and wrong-answer reports checked by HR. Thumbs-up rate alone won't show whether answers are correct.

If you can only ship two things first, ship **1 and 2**. They stop the drawer from overstating what it knows while the content and citation work catches up.
