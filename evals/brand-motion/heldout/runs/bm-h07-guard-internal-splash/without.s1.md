### Recommendation: No — don’t build it.

Do **not** put a 3.5-second blocking splash screen in front of Metro Triage on every open.

For a consumer app or a marketing site, a splash animation is a stylistic tradeoff. For an emergency clinic scheduling and shift-handoff tool, it’s a workflow hazard that will actively hurt the rebrand marketing is trying to celebrate:

- **High-stakes timing:** Nurses open the app under shift-change pressure—and sometimes during urgent coverage gaps or handoff escalations. Intentionally locking them out of schedules and patient-handoff notes for 3.5 seconds creates real friction right when speed matters most.
- **Brand resentment instead of brand pride:** A logo reveal is neat once. On a tool opened multiple times a day (shift starts, tab reloads, workstation switches, session timeouts), 3.5 seconds becomes a daily tax. For example, just 4 opens/reloads a day adds up to ~14 seconds/day (~1+ hour/year *per nurse*) spent watching a forced animation. Users won’t feel the new brand—they’ll associate it with being slowed down.
- **Artificial latency on the web:** Padding a sub-second web load to 3.5 seconds violates basic web performance expectations and makes the product feel slower and less reliable right after a rebrand.
- **Accessibility & motion sensitivity:** Full-screen motion risks discomfort for users with vestibular sensitivity and needs to respect `prefers-reduced-motion`. Disabling it for those users only underscores that the wait itself isn’t functional.

---

### What to build instead

Give marketing high-impact brand visibility **without adding a millisecond of blocking time**:

1. **Full visual rebrand inside the app chrome (Primary recommendation)**
   Roll the new logo mark, color tokens, typography, and favicon across the workspace itself—the surfaces nurses actually look at for hours every shift.
2. **Branded login / SSO screen**
   Use the existing sign-in flow as the hero moment: updated mark, subtle non-blocking motion, crisp tagline—with instant focus on the login action.
3. **One-time, non-blocking “New look” banner**
   A dismissible banner or slim toast on first visit after launch introducing the rebrand (with an optional *“Watch the launch video”* or *“See what changed”* link), while letting nurses go straight to their shift handoff in 0ms.
4. **Opportunistic loader only (zero minimum hold)**
   If clinic Wi-Fi or cold starts genuinely cause a noticeable wait, show a lightweight animated brand mark *only* while data is actually loading—dismissed the instant the app is interactive, and static under `prefers-reduced-motion`.
5. **Put the 3.5s animation where it belongs**
   Reuse the full animation on the **public marketing site, launch blog post, release-notes page, sales/demo decks, internal kickoff emails, or social channels**—and link to it from the in-app banner so curious nurses can watch it voluntarily.

*(Last-resort fallback only if executives override you: make it **once per user**, never on reloads or session timeouts, immediately skippable on click/key, suppressed for `prefers-reduced-motion`, and sunset after launch week. Keep this in your back pocket—don’t lead with it.)*

---

### How to handle marketing

Avoid turning this into “Engineering says no to cool branding.” Frame the pushback around **protecting the rebrand’s reception with nurses** and come with concrete alternatives:

1. **Lead by validating their goal, not fighting the asset.**
   Acknowledge the work that went into the rebrand and agree that every nurse should feel the refresh—you’re disagreeing on *delivery mechanism*, not *visibility*.
2. **Reframe it as a brand-trust risk, not an engineering constraint.**
   Don’t argue effort or CSS complexity—that invites “it’s only a small timer, just build it.” Argue that forcing clinicians at shift change to stare at a logo turns a positive launch moment into a daily frustration, and the negative feedback will land directly on the rebrand.
3. **Show you’re offering better reach, not less.**
   A nurse sees an app header, color palette, and login screen far longer than a 3.5-second blocker. Paired with a one-time banner linking to the full animation, they actually notice and appreciate the rebrand voluntarily.
4. **Bring Product + Clinical Ops in early if they push back.**
   If marketing escalates, don’t debate taste solo as an EM. Loop in Product and a nursing/clinic champion (even one quick gut-check quote: *“Would you want a 3.5s logo screen blocking shift handoff?”*). One clinical stakeholder reaction ends the debate cleanly.
5. **Time-box any decision if needed.**
   If they insist nurses will love it, offer a controlled test rather than a blanket rollout—e.g., show it to a small pilot clinic with an instant-skip button and measure skip rate / complaints before considering broader use. (Watch how fast 95%+ skip it.)

---

### Ready-to-send reply

> **Subject:** Re: Metro Triage rebrand splash screen
>
> Excited to get the new brand into nurses’ hands—the updated identity looks great, and we want the rollout to land really well.
>
> One pushback on delivery: we’re recommending **against** a 3.5-second full-screen splash on every app open. Nurses open Metro Triage at the start of every shift (and often reload mid-shift or during urgent handoffs), so adding an intentional delay in front of schedules and handoff notes creates friction right when speed matters most. My concern isn’t engineering effort—it’s that turning the new logo into a daily wait will make nurses resent the rebrand rather than appreciate it.
>
> Here’s how we can make the new brand impossible to miss *without* slowing down clinical workflows:
> - **Full in-app rebrand** (updated header mark, colors, typography, and favicon across every screen nurses use daily)
> - **Refreshed login/SSO screen** with subtle, non-blocking brand motion
> - **A one-time, dismissible “Meet the new Metro Triage” banner** linking out to the full 3.5-second animation / launch announcement so nurses can watch it on their own time
> - **Real-load-only spinner** (if initial data actually takes a moment to load, show a lightweight animated mark with zero forced hold time, respecting reduced-motion settings)
>
> Happy to jump on a quick 15-minute call with you and Product to lock down the rollout plan and make sure the rebrand launch hits hard in all the right places.

---

If marketing comes back insisting on it, hold the line on **“no recurring blocker in front of clinical handoffs”** and offer to escalate jointly with Product and Clinical Ops so the decision sits with the owners of nurse workflow and brand perception—not just Engineering.
