## Recommendation

**No — don’t build a mandatory 3.5-second blocking splash screen on every app open.** Push back clearly, ship the rebrand deeply *inside* the workflow, and put the animation where it won’t stand between an emergency-clinic nurse and a shift handoff.

---

## Why it’s the wrong call for Metro Triage

- **It adds artificial delay to a high-stakes workflow.** A splash screen should only cover real load time and disappear the moment the app is ready. Holding an already-loaded scheduling and handoff board hostage for 3.5 seconds isn’t branding — it’s forced downtime.
- **“Every open” means far more than once a day.** In a clinic web app, shared workstations, session timeouts, tab crashes, hard refreshes, and switching devices trigger fresh opens constantly. Illustrative math: if 50 nurses/day hit just two fresh opens or reloads per shift, that’s nearly 6 minutes of dead waiting per day (~35 hours/year) — right at the highest-stress moment of shift change.
- **It trains users to resent the new brand.** Marketing wants nurses to feel positively about the rebrand. Making the new logo the literal obstacle blocking their board flips that sentiment fast — by day two, everyone associates the mark with waiting.
- **Motion fatigue and accessibility gaps.** High-frequency utility apps should keep motion brief (around 100–300 ms), functional, and interruptible. A full-screen repeating animation is fatiguing on repeat visits, risks discomfort for users with vestibular sensitivities, and breaks `prefers-reduced-motion` expectations (and even replacing the animation with a 3.5-second static hold still wastes time).

---

## What to build instead

Offer Marketing a real rollout — not a flat “no”:

| Option | Where the brand shows up | User delay | Use it? |
| :--- | :--- | :--- | :--- |
| **1. Persistent UI + non-blocking launch moment** | New logo, color tokens, typography, favicon, email/alert templates, exported/printed shift sheets, plus a one-time dismissible “New look” banner (first 1–2 weeks) linking to the full brand reveal. | **0 s** | **Recommended** |
| **2. Non-blocking login screen reveal** | Play the animation in the visual panel of the logged-out/SSO page while the form stays interactive immediately. | **0 s** | **Recommended alongside #1** |
| **3. True-load-only indicator (fallback)** | Animate the logo *only* during real cold-start / auth bootstrap with **no minimum dwell time** — disappears the instant data arrives, skipped/static under `prefers-reduced-motion`, never replayed on soft reloads or tab switches. | **0 s added** | **Acceptable fallback** |
| **4. Where the 3.5 s animation belongs** | Marketing site, customer onboarding decks, town-hall launch video, clinic promo screens, recruiting pages, and external portals. | N/A | **Best home for the asset** |

---

## How to handle Marketing

1. **Agree on the goal before declining the tactic.** Lead with enthusiasm for the rebrand and align on the shared outcome: *we want every nurse to notice and feel good about the new brand.* Then explain why a blocking splash works against that exact goal.
2. **Frame it around clinical workflow and brand perception — not engineering taste.** Avoid “animations feel tacky” or “eng doesn’t want to build it.” Anchor on time-to-first-action at shift handoff, shared-terminal reloads, accessibility, and negative brand association.
3. **Bring Product + a clinical voice in early.** Don’t make this Marketing vs. Engineering. Loop in your Product Lead and a nursing/clinical ops champion (or charge nurse contact) before the meeting escalates — it’s much easier to resolve as a user-outcome decision than a department debate.
4. **Commit to a visible, dated rebrand checklist.** Hand Marketing the exact list of surfaces you’ll update on launch day (nav/header, palette/type, login page, emails, PDF exports, release banner). Showing concrete ownership proves you’re amplifying the rebrand, not blocking it.
5. **If they still insist, test instead of arguing.** Put the 3.5-second splash in a quick clickable preview and ask 3–5 clinic nurses to open it *three times in a row* as if switching tabs at shift change. Most blocking-splash requests die immediately once stakeholders watch real users react. If leadership still overrides you, put the risk note (handoff friction, accessibility, satisfaction risk) in writing, ship **Option 3** (no artificial minimum hold) with `prefers-reduced-motion` honored, and agree upfront on a 2-week feedback check with a config flag to turn it off.

### Ready-to-send reply

> Excited to get the new brand live in Metro Triage — we want nurses to notice it right away and feel great about it.
>
> The one piece I’d push back on is a 3.5-second blocking splash on every open. Nurses hit this app under time pressure at shift change (and frequently reload or re-login on shared workstations), so locking them out of the board for 3.5 seconds creates real frustration — and ends up making people associate the new logo with waiting instead of speed and reliability. It also creates accessibility friction for users with reduced-motion preferences.
>
> Here’s what I’d recommend instead so the rebrand gets way more positive visibility with zero delay:
> - Roll the full visual refresh across every screen nurses use all shift (header/logo, palette, type, favicon, alerts, and printed/exported handoff sheets).
> - Run the animated logo on the login screen without blocking form input.
> - Add a one-time, dismissible “New look” banner during launch week that links out to your full 3.5-second reveal.
>
> If we want an animated mark during actual cold loads, we can do that too — as long as it has zero minimum hold time and clears the moment the schedule is ready. Happy to walk through this together with Product (and sanity-check with a couple of clinic leads) so we lock the launch plan this week.

If you want, tell me who holds final call (CEO, VP Product, or CMO) and whether Metro Triage already has a noticeable cold-load delay, and I can tailor the pitch or rollout plan to that.
