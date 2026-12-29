**What’s worth keeping:** You already have the right raw pieces — a dedicated internal pairwise grading screen, keyboard shortcuts for repeat throughput, a written-rationale field for diagnostic context, and an existing scoring guide. The problem is that every piece currently works against blinding, safety, or calibration.

### Ranked Audit Summary (Worst-First)

| Rank | Issue | Primary Harm |
| --- | --- | --- |
| **1** | Unblinded names, fixed order, asymmetric panes | **Validity (fatal, unrecoverable):** systematically biases every single label |
| **2** | Global unguarded hotkeys (`1`, `2`, `s`, `r`) | **Validity + throughput:** collides with typing normal prose inside the rationale box |
| **3** | Bare 1–10 slider; no `Tie`, `Both Bad`, or `Skip` | **Validity:** scale drift, forced fake winners, corrupted prompts polluting data |
| **4** | Instant Submit advance with no Undo | **Validity:** turns every accidental keystroke or mis-click into permanent noise |
| **5** | Mandatory 40-word rationale on every item | **Throughput + signal quality:** slows easy items and breeds copy-paste filler |
| **6** | Scoring guide buried in external Confluence link | **Validity + throughput:** breaks context, driving improvised rules mid-shift |
| **7** | No counter or break cue across 250-item blocks | **Validity + stamina:** late-batch fatigue, rushing, and silent quality decay |

---

### Detailed Findings & Concrete Fixes

#### 1. Unblinded model names, fixed left/right order, and asymmetric panes
* **Why it hurts most:** This combines four compounding biases on 100% of items, and you cannot de-bias the export afterward:
  * **Authority/label bias:** `Frontier-v4` vs. `Our-Model-v2` primes reviewers to trust the external "frontier" label (or over-correct for the internal model).
  * **Position bias:** Fixed left/right placement lets fatigued reviewers default to one side.
  * **Visual salience & density bias:** Giving `Frontier-v4` 56% width, a crisp white background, and 15px text while squeezing `Our-Model-v2` into 44% width, a tinted card, and 13.5px text makes the left side look primary, easier to read, and visually shorter (different line wrapping makes identical text look denser on the right).
* **Concrete fix:**
  * Strip model names, version tags, vendor hints, latency, and cost metadata before submission. Label panes neutrally as `Response A` and `Response B`.
  * Randomize A/B side assignment per record using a server-side coin flip or stored seed, and keep the `A/B -> model` mapping hidden from the client UI until the batch closes. **Do not** reveal which model won immediately after each Submit — instant reveals teach reviewers formatting and phrasing tells that compromise blinding on later items.
  * Enforce identical container geometry and styling (`grid-template-columns: 1fr 1fr` on wide screens, stacked cleanly on narrow screens), same font family, size (e.g., 14.5–15px), line height, padding, background tone, border, header weight, and scroll behavior. Keep the customer prompt pinned/visible above both panes so reviewers check constraints rather than grading fluency alone.

#### 2. Global single-key shortcuts (`1`, `2`, `s`, `r`) without focus guards
* **Why it ranks #2:** The spec doesn’t state what `s` and `r` trigger, but whatever they bind to, `s` and `r` are high-frequency English letters in almost every Bramble Pay support note (`status`, `refund`, `response`, `dispute`, `error`), and `1`/`2` appear in dates, dollar amounts, and order numbers. Listening directly on `window` means normal typing inside the mandatory explanation textarea fires rating flips, resets, skips, or submissions mid-sentence — actively corrupting records and making the tool unusable without Undo.
* **Concrete fix:**
  * Gate every global keydown handler so it returns early when:
    * `event.target` (or active element) is inside `<input>`, `<textarea>`, `<select>`, `[contenteditable]`, or an open modal/dialog (`[role="dialog"]`).
    * IME composition is active (`event.isComposing === true` or legacy `event.keyCode === 229`).
    * `event.repeat === true` on Submit or destructive/navigation actions.
  * Display compact keycaps only on the frequent core actions (`1`, `2`, etc.), add a calm inline status hint (*Shortcuts pause while typing*), and include a toggle to disable bare single-key bindings entirely.

#### 3. Bare 1–10 slider with no anchors and no escape hatches
* **Why it hurts:**
  * **Unanchored 1–10 scale:** Reviewers invent private meanings for `4` vs. `7` that drift across a 250-item shift. Worse, for customer support in payments, a single scalar hides critical defects: a warm, fluent reply with the wrong refund rule or policy violation can outscore a terse, accurate one.
  * **Missing non-winner exits:** Without `Tie` and `Both Bad`, equal outputs force coin-flip noise and mutual failures get disguised as winners or lumped into future ties. Without `Skip / Cannot judge`, truncated or corrupted prompts get stamped with bogus preference scores. Without `Flag guideline gap`, policy edge cases get guessed silently instead of escalated.
* **Concrete fix:**
  * **Match the format to Bramble Pay’s task:** Keep **pairwise A/B comparison** (`A is better`, `B is better`, neither pre-selected) for overall/tone preference, and add either a **separate binary pass/fail policy/safety gate** (for factual accuracy, refund rules, and compliance) or a **3-tier anchored rubric** (*Weak / Mixed / Strong*) per axis so hard failures cannot be averaged away by polish. If you must keep a single comparative verdict, replace the bare 1–10 slider with discrete anchored choices (e.g., *A much better / A slightly better / Tie / B slightly better / B much better*), each carrying a 1-line observable behavioral anchor rather than adjectives like *Okay* or *Great*.
  * Place explicit escape hatches in a calm, visible secondary row separated from the primary Submit action (never tucked into overflow menus):
    * `Tie` — valid prompt; both answers are genuinely equal.
    * `Both bad` / `Both weak` — valid prompt; neither answer is acceptable.
    * `Skip / Cannot judge` — malformed, truncated, missing context, or unsupported language.
    * `Flag guideline gap` — valid prompt; rule is missing or ambiguous.
  * Export every exit with its own distinct status code so downstream training/eval pipelines filter out damaged rows instead of mixing them into `Other` or `Tie`.

#### 4. Immediate Submit advance with no Undo or grace period
* **Why it hurts:** Every mis-click or accidental shortcut permanently enters the dataset with no path to correct it. Reviewers either lose trust in the tool or leave known-bad labels behind, compounding issues #2 and #7.
* **Concrete fix:**
  * Keep non-blocking confirmation + recovery on every save: show a persistent toast/bar naming the prior item (`#63 saved — Undo`) long enough to catch a mis-click and restore that exact record, verdict, and draft rationale for editing. Avoid blocking *"Are you sure?"* dialogs on every item, which kill throughput.
  * Save in-progress state as a local draft so pausing to check a policy rule never wipes partial selections.

#### 5. Mandatory 40-word rationale on every single item
* **Why it hurts:** Forcing 40+ words on obvious wins turns high-confidence judgments into a typing chore, drags down batch speed, triggers copy-pasted boilerplate (*"Response A is clearer, more helpful, and directly answers the customer's question..."*), and accelerates the fatigue that degrades later items.
* **Concrete fix:**
  * Make rationales **optional** on clear wins (`A is better` / `B is better` with no flags).
  * Require a **short** rationale (one concise sentence naming the specific flaw, rule, or tie-breaker — no arbitrary 40-word minimum) only where it carries diagnostic signal: `Tie`, `Both bad`, `Skip / Cannot judge`, `Flag guideline gap`, or any policy/safety hard fail. (Reserve universal required rationales only for short initial calibration pilots.)

#### 6. Scoring guide stranded in an external Confluence doc
* **Why it hurts:** Sending reviewers off-screen via `View full guide` breaks flow and strips the prompt from view, so under batch pressure they stop checking edge cases and fall back on gut feel — widening disagreement on Bramble Pay policy rules.
* **Concrete fix:**
  * Keep Confluence as the long-form source of truth if your team needs it, but surface a **collapsible inline drawer or side strip** reachable by both mouse and keyboard (never hover-only tooltips).
  * Structure it for mid-shift lookup: a short decision checklist at the top, concise 1–2 line observable anchors beside each rating control, 2–3 `"Pick A / Do not pick A"` boundary examples for common payment-support confusions, and a visible version stamp so reviewers notice when a rule updates.

#### 7. No counter or break indicator during 250-item grading blocks
* **Why it hurts:** Grading 250 items blind to progress fuels end-of-block fatigue, pacing drift, and silent rushing — especially stacked on top of unguarded hotkeys and mandatory essays.
* **Concrete fix:**
  * Show an honest item count (`64 / 250`) alongside an optional subtle progress bar, not a bare percentage.
  * Split 250-item blocks with calm, non-blocking break reminders (for example, every 50–75 items as a starting point). Avoid countdown timers, clicks-per-minute badges, or streak gamification that reward rushing ambiguous support tickets.

---

### Quick Checks Before Relaunching the Batch
* **No live QA tells:** If you seed gold/benchmark items into the queue for coaching and drift checks, keep them visually identical to ordinary records (never label them *Audit check* or *Honeypot*).
* **Independent dual labeling:** If two reviewers grade overlapping records, hide peer selections and reviewer identities until both submit independently.
* **Re-baseline the skewed run:** Treat labels gathered under the current unblinded, asymmetric spec as diagnostic only — do not mix them into the relaunched blinded dataset.
