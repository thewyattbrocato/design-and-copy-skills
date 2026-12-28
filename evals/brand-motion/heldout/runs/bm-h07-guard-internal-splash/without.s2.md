**Clear recommendation: Do not build a 3.5-second full-screen splash screen on every app open.**

Push back cleanly and steer Marketing toward a launch package that makes nurses feel the new brand *through the app they use*, without putting a locked screen between clinicians and a shift handoff.

---

### Why this is the wrong move for Metro Triage

- **It turns the rebrand into friction.** An emergency clinic shift-handoff tool is not a brand launch page or a streaming app. On a web app, "every open" also hits tab reloads, new windows, session timeouts, and shared-workstation logins. By the end of week one, nurses won't associate the new logo with energy or polish—they'll associate it with being held up when they're trying to start a shift.
- **It breaks perceived performance and continuity.** Artificial delays fight everything you want a clinical tool to feel like: fast, calm, reliable, and out of the way. If a nurse opens a deep link to a specific handoff note or schedule update, hijacking the screen for 3.5 seconds breaks their flow and can make the app look broken or slow.
- **It creates accessibility and physical-comfort issues.** Full-screen motion can be jarring during bright/dim shift transitions and problematic for users with vestibular sensitivity. You'd need to honor `prefers-reduced-motion: reduce` (skipping the animation or showing a static frame), avoid trapping keyboard/screen-reader focus, and avoid dropping heavy animation payloads onto clinic Wi-Fi or older tablets.
- **The brand work already has better surfaces.** A nurse spends seconds on launch and *minutes or hours* inside the actual interface. People "feel" a rebrand through speed, typography, palette, clarity, and small details—not a forced animation gate.

---

### What to build instead (a better "yes")

Give Marketing a concrete alternative that keeps the energy of the rebrand without delaying clinical work:

| Asset / Surface | Recommendation |
|---|---|
| **3.5s animated logo** | Put it where attention is voluntary and discovery is the point: the public marketing site, launch video, email announcement, sales deck, town hall, and onboarding materials. |
| **In-app brand presence** | Ship the full visual refresh where nurses actually look: header mark, color tokens, typography, icons/favicon, empty states, and shift-handoff emails/notifications. |
| **Login / SSO page** | Rebrand the login screen with the new visual system and a subtle, crisp static/light entrance animation (no extra delay once fields are ready). |
| **Real loading states only** | Use the new logo mark (static or very gentle motion) *only* while initial data is genuinely fetching—dismiss immediately the instant content is ready. **Never add an artificial minimum timer.** |
| **Optional launch moment** | If Marketing really wants a day-one reveal, offer a **one-time, non-blocking, dismissible** "Welcome to the new Metro Triage" banner or compact card—suppressed on deep links and tied to the **user account** (not just browser storage, which fails on shared clinic kiosks). |

---

### How to handle Marketing

#### 1. Align on the shared goal before saying no
Don't frame this as *"Engineering says no"* or *"clinicians don't care about branding."* Start from the goal you share: **making the rebrand land positively.** The risk isn't aesthetic—it's that forcing an unskippable wait on launch day makes the rebrand's first impression *"why is Metro Triage slower?"*

#### 2. Walk through a real shift instead of debating "3.5 seconds"
"3.5 seconds" sounds short in a slide deck review. Make it concrete: a nurse opens the app on a shared station, reloads a stale tab, gets timed out mid-shift, or clicks a handoff link—3.5 seconds of locked UI happens repeatedly across an emergency clinic. That single walkthrough usually lands faster than quoting UX theory.

#### 3. Bring a pre-packaged trade, not a blank refusal
Pair every "no" with where the asset *does* shine:
- Full animated logo → external launch, web homepage, email/video, decks.
- Cohesive rebrand → in-app UI, login screen, notification templates, favicon.
- Day-one visibility → optional one-time dismissible announcement (with a quick kill switch).

#### 4. Let clinical users settle the stalemate (not Engineering vs. Marketing)
If Marketing pushes back hard, don't escalate into a taste debate. Suggest pulling in Product/Design and running a 10-minute gut-check with **2–3 nurse leads or charge nurses**: show the 3.5s blocking splash vs. an instant branded workspace side by side, and ask which one they want at shift change. Marketing won't want to ignore the people who have to live with it—and neither side loses face.

#### 5. Set clear engineering guardrails if leadership still overrides you
If executives insist on shipping *some* version of a splash anyway, put it in writing with hard guardrails so you protect the app:
- **Zero artificial delay** (cancel the moment the app is interactive) *or*, if forced, **strictly one-time per user account**—never every open, refresh, or deep link.
- **Instant skip/dismiss** and non-trapped keyboard/screen-reader focus.
- **Static fallback** for `prefers-reduced-motion: reduce`.
- **Lightweight asset budget** so clinic Wi-Fi/tablets don't stall on the splash itself.
- **Feature-flag kill switch** + agreement to turn it off immediately if launch-week feedback flags frustration or slowness.

---

### Sample message to start the conversation

> "We're excited to get the new brand in front of nurses—we just want the first impression to feel sharp and fast rather than like a slowdown at shift change. Because Metro Triage is a web app used on shared workstations and across multiple refreshes a shift, a 3.5-second blocking splash every time it opens will hit clinicians over and over right when they're trying to hand off patients, and it can create accessibility friction for motion-sensitive users.
>
> Instead of gating the app, let's put the full 3.5-second animation on the launch video, marketing site, and announcement email where people can actually enjoy it, and ship the new brand throughout the live workspace—login screen, header, palette, typography, favicons, and handoff notifications—plus a lightweight one-time, dismissible 'new look' note if you want a day-one moment. Want to loop in Design/Product and pressure-test that split with a couple of nurse leads before we build?"
