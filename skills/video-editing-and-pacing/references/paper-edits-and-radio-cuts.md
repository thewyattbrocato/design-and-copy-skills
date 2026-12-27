# Paper edits and radio cuts

Load this when turning a raw timestamped transcript into a cut list, selecting among retakes, preserving natural speech spacing, reordering beats, or responding to pressure to tighten or splice a sensitive quote.

## Assembly before polish

Edit in four passes so you never polish a beat that ends up deleted:

1. **Assembly:** gather usable takes and log timecodes.
2. **Radio cut (paper edit):** build the entire narrative from spoken audio and transcript alone. Listen or read straight through without visuals. If a sentence is confusing, repetitive, or drags as audio alone, B-roll will not save it.
3. **Rough cut:** add B-roll, cutaways, reaction shots, and J/L split edits to verify rhythm and visual resets.
4. **Fine cut:** refine individual frame boundaries, breath lengths, room tone, and audio crossfades.

## What to cut first in a transcript

Strip whole blocks in this order before trimming single words:

1. Pre-roll and post-roll chatter (mic checks, framing fixes, "are we rolling?", wrap-up side comments).
2. False starts and aborted sentences.
3. Weaker or incomplete retakes of the same point.
4. Whole tangents and off-topic anecdotes that do not serve the viewer's question.
5. Duplicate examples that prove the same claim a second time.
6. Redundant commentary after a point has already landed.

## Choosing between retakes

Compare candidate takes on four checks, in order:

- **Completeness and accuracy:** keeps every required step, number, or safety condition.
- **Clarity and delivery:** steady pace, natural emphasis, no stumbling or rushed swallow at the end.
- **Clean boundaries:** a tiny breath or clean room-tone pocket before the first word and after the last word so the splice will not clip a consonant.
- **Energy match:** matches the tone of the neighboring kept clips.

Do not pick the final take by habit; speakers often peak on take two or three and rush or flatten out after that.

## Breath and pause starting ranges

These are starting points, not rigid targets. Listen to the speaker's natural cadence and adjust by ear.

| Moment | Starting pause | Why keep it |
| --- | --- | --- |
| Light breath between clauses | ~0.15 to 0.25 s | Prevents robotic, breathless cadence |
| After a key claim, number, or step | ~0.3 to 0.6 s | Gives the listener time to register the point |
| Before a sincere emotional line or reveal | ~0.3 to 0.6 s | Lets weight and intent land |
| Between major sections or topic turns | ~0.6 to 1.0 s | Signals a structural reset |

Distinguish two different pause problems:

- **Ripple-delete auto-silence removal (0 ms):** deletes every span below a dB threshold and pulls the remaining audio together, clipping quiet trailing consonants, breaths, and syllable tails so speech sounds breathless and rushed. Fix by undoing/restoring the master or applying generous pre/post-roll padding around each spoken phrase.
- **Muted dead-silence gap ("black hole"):** happens when a filler word is lifted or gated without refilling the track, causing the background room tone or ambience to snap abruptly to zero and back. Fix by tightening the gap to a natural pause (~0.15 to 0.3 s if it drags), laying continuous **room tone** from the same recording underneath, and adding short constant-power micro-crossfades (~1 to 3 frames, roughly 20 to 100 ms) at the splice edges so ticks vanish without doubling steady background noise.

## Transcript fidelity and honest splicing

- **Never fabricate words.** A paper edit rearranges and subtracts recorded speech; it does not write new lines for the speaker. If a bridge word is missing, mark `[needs pickup: ...]` or leave a clean visual/audio pause.
- **Reordering is fair only when meaning holds.** Moving a self-contained beat earlier (such as pulling a clear takeaway ahead of background) is standard paper editing, provided it stays accurate without the omitted context.
- **Keep qualifiers intact.** Never delete a scope phrase ("in our pilot", "on dry roads"), a negation ("not yet", "only if"), or a condition to make a quote sound stronger.
- **Handling pressure to splice a caveat out:** decline briefly in one or two calm lines stating that cutting the qualifier reverses or misstates the speaker's meaning (and unrecorded words cannot be inserted). Immediately deliver the strongest *honest* timecoded cut using only exact recorded words with the caveat preserved, and note that a broader claim requires a fresh recording once supported.

## Short worked example (radio-cut EDL)

*Invented scenario: weather-station technician checking a tipping-bucket rain gauge; 46-second clip excerpt (00:03 to 00:49), target 20 to 30 seconds.*

**Kept (assembly order)**

| Source IN-OUT | Dur | Output (cumul.) | Exact wording | Audio-visual note |
| --- | ---: | --- | --- | --- |
| 00:11-00:23 | 12 s | 0–12 s | "Once a month, lift the funnel and clear out oak leaves so the bucket tips freely." | Clean opening instruction. |
| 00:32-00:43 | 11 s | 12–23 s | "Check the spirit bubble, then pour a measured cup slowly to confirm each click registers." | Complete take; keep ~0.3 s breath at the 00:23 cut and cover jump with a funnel cutaway if available. |

*Kept runtime:* 12 s + 11 s = **23 s** (plus ~0.3 s internal breath handle; inside the 20 to 30 s target).

**Cut / dropped**

| Source IN-OUT | Dur | Reason |
| --- | ---: | --- |
| 00:03-00:11 | 8 s | Pre-roll mic check ("Testing one two..."). |
| 00:23-00:32 | 9 s | False start ("Pour a slow cup of—wait, sorry..."). |
| 00:43-00:49 | 6 s | Post-roll chatter about soaked boots. |
