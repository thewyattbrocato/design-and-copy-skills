# SDH and accessibility essentials

Subtitles for the deaf and hard of hearing (SDH) carry more than dialogue: they convey who is speaking and every non-speech sound needed to understand the scene, tone, or plot. Baseline accessibility expectations center on four qualities: **accuracy** (faithful to speech and audio), **synchronicity** (aligned closely with audio and picture), **completeness** (full coverage from start to finish), and **non-obstructive placement** (never covering faces, lips, key visuals, or lower thirds).

## Preserve existing faithful timing and wording

When enriching an existing `.vtt` or `.srt` with SDH labels and sound descriptions (rather than cleaning up a broken auto-transcript):

- Keep original spoken wording, punctuation, line breaks, and dialogue onset timestamps intact unless a cue actually overlaps or breaks readability.
- Insert non-speech sound cues on their own line or in quiet gaps around dialogue without unnecessarily shifting dialogue start times.
- Make speaker identifiers visually distinguishable from sound descriptions (for example, `- ` dashes for dual-speaker cues, `NAME:` or `[Name, off-screen]` for off-screen/ambiguous speakers, and `[lowercase action/sound]` for non-speech audio; or `<v Name>` when targeting WebVTT-aware players) so viewers never confuse who is talking with what is happening in the background.

## When speaker IDs are required

Add a speaker identifier whenever a viewer relying on text alone cannot immediately tell who spoke:

- The speaker is off-screen (voiceover, phone call, doorway, behind the camera) — use an **explicit off-screen text tag**, not italics alone, because players may strip italics and text-only viewers need to know *why* the line is marked.
- Two or more speakers appear in the same shot or alternate rapidly.
- A speaker enters the scene for the first time or returns after a long silence or cutaway.
- Background chatter matters to the story or contrasts with the main speaker.

Leave the cue **unlabeled** once a single on-screen speaker is clearly established in an uninterrupted shot — repeating their name on every consecutive line wastes CPS budget and adds clutter (unless a platform or house style explicitly mandates persistent labels).

## Layered speaker-ID hierarchy (lightest clear form wins)

Use the lightest attribution that makes the speaker unmistakable, so speaker labels do not inflate reading speed and crowd out natural dialogue:

- **Established visible solo speaker (unlabeled):** no prefix needed.
- **Two speakers in one cue (dialogue dashes):** place each speaker on their own line, starting with `- ` (hyphen plus space — only 2 characters per line). Never put two speakers on the same line.
  ```text
  - Did the test pass?
  - Only on staging.
  ```
- **Off-screen, entering, or ambiguous speaker (explicit text label):** place a concise name/location tag only on cues that need disambiguation:
  - Plain `.srt`/`.vtt` readable everywhere: `MAYA (off-screen): Check the valve.` or `[Maya, off-screen] Check the valve.` (`[off-screen]` if unnamed).
  - WebVTT native voice span (when targeting WebVTT-aware players that style voice spans): `<v Maya>We shipped at noon.</v>` paired with explicit off-screen context when needed — avoid relying on `<v>` alone in `.srt` exports where tags may render verbatim or be stripped.
- **Consistency rule:** pairing unlabeled solo on-camera lines, `- ` dual-speaker on-camera dashes, and explicit `NAME (off-screen):` / `[Name, off-screen]` labels is standard layered captioning — each solves a different job. What breaks consistency is switching randomly between `NAME:`, `[Name]`, and `<i>Name:</i>` for the *same* role.
- **Reading-budget discipline:** count every prefix character (`NAME: `, `[off-screen] `) inside the cue's CPS. If a verbose prefix pushes a cue over budget, drop redundant on-camera prefixes or switch dual-speaker on-camera turns to `- ` dashes *before* trimming natural phrasing or conversational reactions.
- **Speaker change across adjacent cues:** if the voice switches between cue 4 and cue 5, label cue 5 clearly when lips are not visible or speakers are visually ambiguous.

## Non-speech audio descriptions

Include non-speech sounds that carry plot, safety, humor, mood, or cause-and-effect information.

**Include:**
- Meaningful off-screen sounds (`[door slams]`, `[siren approaches]`, `[glass shatters]`).
- Vocal reactions and **meaning-reversing tone**: label emotional cues (`[sighs]`, `[chuckles]`, `[voice breaks]`, `[whispers]`), and when vocal delivery **flips the literal meaning** of the words, name that intent directly (e.g., `[sarcastic]` or `[mockingly]`) rather than a softer vague tag like `[dryly]` that leaves text-only viewers unsure whether the line is literal.
- System, tool, or alert sounds viewers cannot hear (`[error chime]`, `[timer beeps]`, `[phone vibrates]`).
- Music cues and **sung lyrics**: describe music character/instrumentation separately from sung words (`[warm acoustic guitar plays]`, `[tense strings build]`, `[music stops abruptly]`, `[music fades out]`). Wrap sung lyrics in `♪ ... ♪` markers, and include song title/artist credit when supplied in the brief or cue sheet.
- Language shifts or unintelligible audio (`[speaking Spanish]`, `[indistinct chatter]`, `[audio cuts out]`).

**Skip:**
- Noises plainly obvious from the picture with no added meaning (for example, do not label `[footsteps]` on a silent close-up of shoes walking, unless the footsteps trigger a reaction or happen off-screen).
- Technical descriptions of audio quality that do not affect comprehension.
- Redundant repeats of an ongoing sound every cue; mark when it starts, changes significantly, or stops.
- **Spoilers** in sound or speaker labels that reveal an off-screen twist, identity, or event before the picture or audio itself does.

## Style and clarity for sound cues

- Use **square brackets** `[ ... ]` (or parentheses consistently if a client house style mandates it) and present tense, active verbs (`[alarm rings]`, not `[an alarm is heard ringing]`).
- Keep descriptions concise yet **specific** — name the sound source, its location/distance when relevant (such as *distant*, *off-screen*, or *inside*), and music mood, instrument, and change/fade (`[quiet piano fades in]`, not just `[music]`). Do not strip helpful context down to generic 1-word labels when the audio source matters.
- Place sound cues on their own line above or below dialogue, or as their own cue during silence (timed to the actual onset/duration of the sound).
- Count sound-cue characters inside the cue's CPS budget so viewers have time to read both the sound label and the dialogue — without sacrificing dialogue fidelity to cram extra words.
- Do not censor or paraphrase speech unless the user's explicit policy requires it; keep meaning faithful and note redacted audio clearly (`[bleep]`) rather than inventing replacement words.

## Accessibility checklist beyond the text file

- **Toggleable delivery & maintainability:** for web, docs, courses, and product embeds, prefer closed sidecar `.vtt` tracks (`<track kind="captions" srclang="en" label="English" default>`) so screen readers, keyboard users, and low-vision viewers can control size, contrast, and placement — and teams can fix typos, update terminology, or add translations in plain text without re-rendering video.
- **No overlapping duplicate text:** when full narration captions are enabled, avoid burning an identical second copy of the sentence onto the video itself.
- **Transcript & copyable companion text:** long-form educational, technical, or public-facing videos benefit from an accompanying plain-text transcript alongside timed captions; for developer or command-line demos, place copyable code snippets or steps right below the player.
- **Flashing & motion safety:** never flash animated word-by-word captions rapidly (keep transitions calm and well under 3 flashes per second), and avoid continuous bouncing/distracting motion. Note that CSS `prefers-reduced-motion` **only affects HTML/DOM overlays** — it cannot turn off animations baked directly into an exported MP4. For burned-in video, keep motion subtle and restrained by default; offer toggleable sidecar captions whenever vestibular sensitivity is a concern.
- **Audio-only vs. visual-only information:** remember that captions cover speech and sound for viewers who cannot hear; critical *visual-only* information (unspoken code on screen, silent slide text, chart trends) needs either spoken narration or a separate audio description track — flag that gap if a brief leaves essential visual data unexplained.
