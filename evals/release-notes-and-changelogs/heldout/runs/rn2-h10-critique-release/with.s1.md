Ranked from highest risk to lowest:

1. **Buried breaking change, vague deadline, and missing impact details**
   > *"Oh, and next Friday we're shutting off email-to-ticket forwarding — switch to the web portal instead."*
   - **Why it fails:** It hides a breaking change near the bottom in an offhand tone, uses a relative deadline (`"next Friday"`) that breaks whenever the note is sent or reread, omits what happens to emails sent after shutoff, and doesn't name who is affected or where to go in the web portal.
   - **Fix:** Move it to the very top under an **Action required** (if shutting off after publication) or **Breaking changes** (if already live) heading, in a calm, direct tone:
     > **Action required — Email-to-ticket forwarding ends [Month Day, Year]:** If you create maintenance tickets by email, switch to [web portal path] before [Month Day, Year]. After that date, forwarded emails will [bounce / stop creating tickets].

2. **Internal refactor and raw ticket numbers with no user-visible description**
   > *"Cleaned up Redux slice and closed #510, #514, #522."*
   - **Why it fails:** `"Cleaned up Redux slice"` is internal architecture noise customers cannot observe, and `#510, #514, #522` gives raw ticket IDs without describing any bug or user impact (or confirming those tickets aren't internal-only or unfinished).
   - **Fix:** Drop the Redux cleanup silently. Confirm what each ticket changed; drop any internal-only ones, remove the `#ID`s for a customer audience, and write one plain sentence per user-visible fix:
     > Fixed [broken symptom] when [action or condition].

3. **Backend implementation jargon without observable impact**
   > *"Switched `sync_job_v2` to worker threads."*
   - **Why it fails:** It exposes an internal job name and threading detail without telling property managers what changed for them — if anything.
   - **Fix:** Drop it if there is no observable change. If users can see the difference, state only the confirmed effect:
     > Background [plain name of sync] no longer [observable slowdown or freeze, if confirmed].

4. **Unverified performance claim and vague verb**
   > *"Tweaked search for instant speed."*
   - **Why it fails:** `"Tweaked"` hides what changed, and `"instant speed"` is unsubstantiated hype with no measurement or scope (which search view, what kind of queries).
   - **Fix:** State what changed and include only a verified measurement (or drop the speed claim):
     > Improved search performance in [search area], reducing [measured metric from X to Y].

5. **Generic filler bullet**
   > *"Assorted tweaks and polish."*
   - **Why it fails:** It communicates no real change and reads as padding, especially next to a disruptive removal.
   - **Fix:** Delete it — or replace it only with specific, user-visible changes worth naming.

6. **Disproportionate hype, unverified customer count, and incomplete/suspicious date**
   > *"Huge Autumn Drop! (October 2027)"*
   > *"Over the moon to introduce a frictionless experience for 25,000+ property managers!"*
   - **Why it fails:** Celebratory hype (`"Huge"`, `"Over the moon"`, `"frictionless"`) clashes with a breaking change and unsubstantiated small items; `"25,000+ property managers"` needs verification before publishing; and `"October 2027"` omits the release day and sits ten months after today (December 28, 2026), which makes `"next Friday"` even more confusing.
   - **Fix:** Use a plain, dated header and drop the hype opener:
     > **Vaneops update — [Month Day, Year]**

7. **Structure note**
   - Once internal noise and filler are cut, separate **Action required** at the top from any **Improved** / **Fixed** bullets below (omit empty headings), using complete sentences written for property managers. If email-to-ticket forwarding is the only real customer-facing change, send it as a focused removal notice rather than padding it into a "huge drop."

---

### Confirm before publishing

- **Email-to-ticket forwarding:** Exact shutoff date (and cutover time/zone if relevant), which accounts/plans are affected, what happens to forwarded emails after shutoff, and the exact web portal screen or link.
- **`sync_job_v2` and `#510, #514, #522`:** Which items are actually user-visible (and shipped, not flagged off or reverted), and what symptom each bug fix resolved.
- **Search change:** What actually changed, which view is affected, and whether there is a measured speedup.
- **Header facts:** Whether `October 2027` is the intended release month (and exact release day), and whether `25,000+ property managers` is an approved, verified figure (or just cut it).
