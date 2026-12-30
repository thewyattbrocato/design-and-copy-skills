Don't write a word-for-word script to memorize or read. For 10 minutes and 5 slides to engineers, speak from a short outline and rehearse it aloud. A memorized script tends to collapse when you lose a line, and a read one sounds read. A two-column A/V script is for video, where narration has to sync with shots.

**Script only two things:** your first two or three sentences and your closing line. Learn those cold. For everything else, write 3–4 bullets per slide in the speaker notes, plus the transition sentence into the next slide.

**A possible shape:**

| Slide | Content | Time |
|---|---|---|
| 1 | The pain: one concrete cron failure, told as a story | 1.5 min |
| 2 | Why cron couldn't fix it (overlapping runs, silent failures, no retries, or whatever was true for you) | 2 min |
| 3 | The new design: one diagram, following one job through it | 2.5 min |
| 4 | What it cost: migration pain, new failure modes like duplicate delivery and dead letters, operational overhead | 2 min |
| 5 | Results, and when you'd still use cron | 1.5 min |

That totals 9.5 minutes, leaving a little slack. If it's a strict lightning slot with auto-cutoff, aim for 9.

**Rehearsal:**
1. Talk through it once, roughly, with a timer. Don't stop to fix wording.
2. Cut whatever ran long. It's usually the background.
3. Do 3–4 more full run-throughs out loud, at least one in front of a colleague. Ask them what they think your main point was.
4. Set a checkpoint, such as "starting slide 3 by 3:30," and decide in advance what to skip if you're behind.

It's fine for the wording to differ each run. You're memorizing the order of ideas, not the sentences.

Engineers will likely ask "why not just add locking and retries to cron?" or "how do you handle idempotency?" Have an answer ready, or a backup slide.

If you send me the incident that triggered the move and what changed afterward, I can draft the bullets and your opening lines.
