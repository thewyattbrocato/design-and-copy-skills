# Turn-taking, barge-in, and confirmation

Spoken interfaces move in one direction along a timeline. Listeners cannot hold a full options table in working memory, scan backward over a paragraph, or see a disabled button. This reference covers shaping spoken turns, deciding when callers may interrupt, calibrating confirmation to stakes, and protecting privacy in open rooms or vehicles.

## Ear-first prompt sizing

- **Front-load the answer or route.** Give the urgent status, outcome, or highest-demand task first; push secondary policies and reminders later or off-channel. Do not open with long greetings, company history, or promotional blurbs before letting callers act.
- **Cap spoken menus around three to four concise options** as a starting point. If a product has eight or ten intents, group them into a shallow two-step tree or open with the top three intents plus a plain fallback ("or tell me briefly what you need").
- **Prefer short clauses and everyday words.** Write one thought per breath, contractions where the brand voice stays calm, and concrete verbs callers naturally speak ("check status", "change pickup day", "talk to staff"). Avoid visual-only markers like slash pairs, dense parentheticals, or colons inside spoken sentences.
- **Never dump visual artifacts into audio.** Tables, multi-field filter lists, long street directions, and raw URLs belong on a screen, SMS link, email, or companion app—say briefly that the details are being sent instead of reading them aloud.
- **Respect one-way vs two-way intent.** If a request is a linear recorded demo or explainer with no listener turn, switch to a one-way video or audio scripting approach instead of adding turn cues or barge-in policies.

## Natural turn-end cues

Every prompt that expects input needs a clear closing cue so callers know the microphone is open and roughly what to say:

- **Direct choice prompt:** State options in parallel shape, putting the trigger phrase near the end of each item so it stays fresh in memory ("Check an order, change a pickup time, or speak with the desk. Which would you like?").
- **One question per turn:** Do not bundle two unrelated asks ("What's your pickup day, your name, and whether you want text alerts?"). Split high-error slots into separate short turns.
- **Confirm the handoff silently or gently.** In phone/IVR channels, a brief natural pause or subtle earcon cues turn handoff without robotic "Please speak after the beep" repetition on every turn.
- **Do not over-explain syntax.** Give one brief hint only when input format matters ("Say your four-digit order number"). Save extra examples for error recovery Step 2.

## Barge-in policy matrix

Barge-in lets a caller speak or press a key to interrupt the prompt mid-sentence. Deciding turn by turn prevents both caller rage and legal exposure:

| Turn type | Default barge-in | Why |
|---|---|---|
| Greeting, welcome, branding line | **Allow** | Repeat callers know the flow and jump straight to their intent. |
| Routine menus and navigation | **Allow** | Lets experienced callers interrupt as soon as they hear their option. |
| Long informational readouts or hours | **Allow** | Lets callers stop once they have the fact they needed. |
| Help text or Step 2 example utterances | **Allow** | Encourages fast correction the moment the right phrase clicks. |
| Legally mandated disclosure (recording, privacy, fee/cancellation terms, consent) | **Disable / restrict** | Interrupting risks skipping required terms or invalidating consent. |
| Safety warning (driving distraction, hazard alert) | **Disable / restrict** | Skipping a safety warning creates physical risk. |
| Critical authorization read-back (exact payment amount, recipient, account change) | **Disable / restrict on the core commitment sentence** | Ensures the caller hears exact stakes before answering yes or no. |

When disabling barge-in on a turn, keep that turn as tight as legal requirements allow, and re-enable barge-in on the next routine prompt. On DTMF-capable phone lines, **explicitly ignore and discard early keypad presses** during legally mandated disclosures and critical authorization read-backs—never buffer an early press as consent before the caller hears the full terms.

## Confirmation depth spectrum

Match confirmation friction to **consequence if wrong** and **ease of reversing**:

1. **No confirmation (immediate action + feedback):** Harmless, instantly obvious, reversible actions (pausing audio, skipping a song, turning display brightness down). The state change itself confirms success; adding "Would you like me to pause?" wastes turns.
2. **Implicit echo:** Low-risk slot capture, read-only lookups, or easily undone settings (setting a short kitchen timer, reading a weather city, echoing a chosen pickup branch). Fold the recognized detail smoothly into the response ("Eight-minute tea timer started" or "Checking Thursday morning at the West Side branch") so the caller catches any mistake immediately and can correct it without an extra yes/no turn.
3. **Explicit yes/no confirmation with key-detail read-back:** Any action that moves money, incurs a fee, alters an appointment with penalties, changes a mailing/delivery address, deletes data, sends an external message, or commits legal consent. Read back the exact stakes—amount, target, timing, and fee/consequence—then ask a crisp binary question with a plain cancel/change route ("Change the address" / "Cancel").

Never stack explicit confirmation on every trivial turn (callers tune out and start saying "yes" blindly), and never downgrade a costly or irreversible turn to implicit echo just to sound sleek.

## Acoustic privacy and hands-free safety

- In smart speakers, car cabins, or open offices, bystanders may overhear replies. Default to withholding full account numbers, private messages, or sensitive health details until the caller confirms context or moves to a private screen/phone.
- While driving or operating equipment, keep turns extra short, avoid asking listeners to memorize multi-character codes while moving, and route detailed notes to the parked companion screen.

## Worked example (invented scenario: municipal library hold-shelf line)

- **Opening (barge-in allowed):** "Oakwood Library holds line. Check ready holds, extend a pickup deadline, or reach the front desk. What would you like?"
- **Low-risk lookup (implicit echo, barge-in allowed):** "I see two holds waiting at Central Branch. Want me to list their titles or extend your pickup window?"
- **Low-risk reversible hold-off notice vs fee/loss action (explicit yes/no, core sentence non-interruptible):** "Canceling your hold on the field guide gives your spot to the next patron and cannot be undone. Should I cancel this hold? Say yes to cancel, or no to keep it."
- **Visual fallback for catalog details:** "I can text you the full list of shelf locations and branch hours instead of reading them out. Should I send that to your number on file?"
