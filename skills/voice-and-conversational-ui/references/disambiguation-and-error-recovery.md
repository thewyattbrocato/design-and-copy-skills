# Disambiguation and error recovery

Voice recognition fails differently from tapping a button: users hesitate, speak over prompts, name items that sound nearly identical, or say something valid that sits slightly outside the grammar. This reference covers ranking ambiguous candidates, handling acoustic similarity, separating silence from misrecognition, and escalating cleanly to a person or visual fallback.

## Disambiguation across multiple matches

When a spoken request resolves to more than one plausible record:

1. **Order candidates by likelihood and context.** Lead with the strongest match using signals already available in the brief or session—recency, frequency, proximity, or active route/manifest. Do not sort randomly or alphabetically when one match is clearly likelier.
2. **Present two to three crisp spoken options at most.** Include just enough distinguishing detail so the caller can tell them apart immediately (for example, full name + last interaction, or street suffix + cross street/distance). Never read raw database UUIDs, hash strings, or long internal labels aloud.
3. **Separate near-homophones deliberately.** When two items share nearly identical sounds (same first name, same street root), stress the differing word—surname, suffix, or number—and offer an easy ordinal or spelling shortcut ("First, Alex Rivera on Cedar Avenue; second, Alex Romero on Cedar Court. Say first, second, or spell the last name").
4. **Narrow first when more than three match.** If five or more candidates collide, do not list them all. Ask one short disambiguating question ("Which city?" or "Is that a home or mobile number?") before presenting the top two or three.
5. **Confirm before acting on a close call.** If the stakes are high (money, message to an external person, schedule change) and the top match came from disambiguation, always follow selection with explicit yes/no read-back of the full resolved target.

## Separating no-input from no-match

Never collapse silence and misrecognition into the same message. They mean different things:

- **No-input (silence / timeout):** The caller may be searching for a paper, distracted, muted, or unsure it is their turn. Do not say "I didn't understand you"—nothing was spoken. Gently check in and repeat the shortest possible cue.
- **No-match (unrecognized speech / low confidence):** The caller *did* speak, and the system could not map it. Acknowledge briefly without blaming the caller, avoid echoing garbled text back, and progressively narrow the vocabulary.

Track error counters across both types so a call combining two silences and two misrecognitions still hits a safe exit rather than looping forever (for example, escalating after roughly three consecutive failures or four total turns without progress, as a starting point).

## Three-step progressive recovery ladder

Each step must differ in wording and add more support. Never repeat the exact same prompt twice in a row.

| Step | No-input (silence) | No-match (misrecognition) |
|---|---|---|
| **Step 1: Soft re-prompt** | Brief calm check + concise ask. ("Still there? Check a reservation, move a date, or reach support.") | Blame-free miss + shortened options. ("Sorry, I missed that—check, move a date, or reach support?") |
| **Step 2: Narrowed guidance + 2 examples** | Slow slightly, give two plain examples (plus keypad option if available). ("Take your time. You can say 'check my booking' or 'move my pickup'—or press 0 for staff.") | Narrow scope + offer two concrete sample phrases (or DTMF fallback). ("Let's try that simply. Say something like 'check my booking' or 'move my pickup,' or press 0 for the front desk.") |
| **Step 3: Safe exit / fallback** | Calm handoff or visual fallback without disconnecting abruptly. ("I'm not hearing anything, so I'll [send a link to your phone / connect you to staff] now. [No invented wait time.]") | Clear exit to live person, callback, or text/app link with context preserved. ("I'm still having trouble catching that. I'll connect you to our team now, or I can text you a link to finish online.") |

## Context preservation and graceful exits

- **Carry forward verified slots on retry.** If the caller already gave their branch or booking number before a no-match on the date, do not wipe progress and restart at the greeting.
- **Pass context on human handoff.** Whenever transferring to a live agent, note in the spec that verified identifiers and the reason for fallback travel with the call so the person does not repeat themselves from scratch.
- **Avoid hard hang-ups.** Disconnecting after repeated errors abandons callers who may be reporting an urgent issue or using assistive speech. Only end automatically on extended true silence after Step 3 states how to reach help directly.
- **Keep error tone calm and blame-free.** Own recognition limits ("I missed that", "I'm still having trouble catching that") rather than blaming the caller ("Invalid input", "You spoke too fast").
- **Support alternate modalities when callers struggle.** Offer keypad digits (`press 1`, `press 2`), text links, or live staff as parallel safety valves—especially for callers with accents, speech differences, hearing devices, or noisy environments.

## Global and accessibility considerations

- Expect regional accents, speaking pauses (give slightly generous end-of-speech timeouts for thoughtful or older callers), and non-standard pronunciations.
- Do not rely solely on English idioms, jokes, or slang inside recovery prompts; plain literal phrases translate and parse more reliably across regions.

## Worked example (invented scenario: community bike-repair shop phone line)

- **Disambiguation (similar item names):** "I found two open repairs under Sam. First, Sam Patel's commuter bike, ready today; second, Sam Park's road bike, awaiting a chain. Say first or second, or say 'staff' to talk with a mechanic."
- **No-input Step 1:** "Still with me? Say first for Sam Patel, second for Sam Park, or staff."
- **No-match Step 2:** "Sorry, let's narrow it down. You can say 'the first one' or 'talk to a mechanic'—or press 1 or 2."
- **Step 3 safe exit:** "I'm still having trouble hearing you, so I'm transferring you to the shop counter with your open-repair lookup ready."
