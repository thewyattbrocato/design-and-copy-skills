**Recommendation: No—do not build the 3.5-second splash screen on app open or login.**

For a frequent utility tool used under time pressure, every second spent gating the interface works against both the user and the brand. Keep Metro Triage's everyday app entry instant and productive, and move the 3.5-second animation to marketing and launch channels where a deliberate brand moment actually belongs.

---

### Why a 3.5-second splash hurts Metro Triage

- **Shift-handoff friction and focus delay:** Nurses open the app at the start of a shift to check schedules, staffing, and handoff notes—often while juggling patients or talking with the outgoing team. A full-screen splash blocks immediate reading, clicking, and keyboard/touch focus right when they need it most.
- **Hidden repeat exposure:** "Once when someone opens the app" rarely means once a day in a web app. Session timeouts, SSO re-auth, browser refreshes, and shared-workstation switches turn a single 3.5-second gate into a repeated interruption.
- **Hardware and network risk:** Clinic kiosks, carts, tablets, and crowded hospital Wi-Fi are less forgiving than marketing's laptops. A full-screen animation that feels smooth in a demo can stutter or stall on clinic hardware, stretching 3.5 seconds into a noticeably longer wait.
- **Accessibility and motion sensitivity:** Blocking full-screen motion creates vestibular discomfort risk and requires a `prefers-reduced-motion` instant bypass anyway—meaning you're building and maintaining a heavy asset that a subset of users immediately needs skipped.
- **Brand boomerang:** We don't have audience data showing a forced splash improves brand recall—that's unproven either way. What is clear from the workflow is the risk: associating a fresh rebrand with "the thing that made me wait to read my handoff" undermines the exact reliability and calm clarity an emergency clinic tool needs to project.

---

### What to ship instead

Separate **productive** product motion (fast, quiet, ~100–250 ms, near-zero overshoot) from **expressive** brand moments (staged, multi-second reveals):

**Inside the app (instant entry, zero blocking)**
- **Full static rebrand at frame 0:** Roll out the new logo lockup, palette, typography, favicon, and login visuals immediately. Nurses see and feel the updated identity the instant the page loads—with zero added delay.
- **Optional subtle header accent:** If marketing wants movement, limit it to a light, non-blocking accent—never delaying input or shifting layout. Tiny header marks (16–32 px) should stay static or use a single crisp ~150–300 ms shift; a larger mark (e.g., inside a login sidebar or empty state) can settle gently in ~0.3–0.6 s. Include an instant or short cross-fade fallback for `prefers-reduced-motion`.
- **One-time dismissible announcement banner or toast:** After login, show a slim, non-blocking banner (with an expiry date) highlighting the new look and linking out to the launch video or changelog—never covering the schedule or stealing focus.

**Where the 3.5-second animation actually belongs**
- Put the full animated logo ident on low-frequency, external surfaces: the public marketing homepage, release/launch video, clinic-admin email announcement, onboarding/training decks, and event or social reels. Do **not** park the 3.5-second asset on the login screen as a compromise—that keeps the blocker right on the path to work.

---

### How to handle marketing

1. **Agree with the goal, redirect the tactic.** Marketing doesn't actually want a splash screen; they want the rebrand to feel unmistakable and cohesive. Validate that goal first so you're not framed as engineering blocking brand.
2. **Frame it around nurse experience and brand equity, not effort.** Don't argue that it's annoying to build. Argue that making nurses wait at shift change damages both clinical usability and sentiment toward the rebrand—speed and dependability *are* Metro Triage's brand in the clinic.
3. **Offer a concrete package, not a bare "no."** Pair the immediate in-app rebrand (plus optional banner/link to their video) with full placement of their 3.5-second asset across public and launch channels. Give them visibility without putting a gate in front of patient care.
4. **De-escalate pushback with real conditions, not opinions.** If they still insist, offer to run a muted side-by-side timing check with a clinical ops lead or 3–5 nurses on actual clinic hardware (and loop in Product/Clinical Ops as the workflow owner, rather than turning it into an Engineering vs. Marketing tug-of-war).

**Draft message you can adapt:**
> We're excited to make the new brand unmistakable in Metro Triage, and we want nurses to have a great first impression of it. Because nurses open the app under time pressure at shift handoff—and hit refreshes, timeouts, and shared workstations—a blocking 3.5-second splash would slow down care and likely build frustration toward the new look. I'd recommend launching the full visual rebrand at frame 0 (plus a subtle non-blocking accent and a temporary "New look" banner linking to the launch video), and using the 3.5-second animation on the public site, launch video, and admin announcement emails where people have room to watch it. Happy to loop in Clinical Ops if we want to test how it feels on a clinic workstation before locking it in.

Treat any campaign-specific accent or banner as a temporary override with an expiry date so one-off launch flair doesn't permanently slow down core product interactions.
