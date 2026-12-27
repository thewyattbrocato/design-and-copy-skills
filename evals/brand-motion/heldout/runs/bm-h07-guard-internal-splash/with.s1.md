**Recommendation: No.** Do not ship a 3.5-second full-screen animated splash on app open—and do not move it onto the login screen either. Launch nurses directly into the schedule and shift-handoff workspace.

### Why this is the wrong fit for Metro Triage

Separate everyday **productive work** from rare **expressive brand moments**:

- **Shift throughput and repeated hits.** In a web app used across emergency-clinic workstations, kiosks, and tablets, "opening the app" doesn't happen once a week. Nurses hit entry on shift start, session timeouts, browser refreshes, new tabs, and shared-station swaps. At 3.5 seconds per open, just 10 opens across a shift is 35 seconds of forced waiting per nurse (for an illustrative 40-nurse clinic day, ~23 minutes of blocked handoff time daily—before counting interruptions).
- **Immediate input and focus readiness.** At shift change, nurses need the active roster, urgent handoff notes, and keyboard/search focus immediately. A full-screen gate steals attention, delays first usable action, and sits on top of real work—even worse if it runs *after* data is already loaded or adds a fixed timer on top of network latency.
- **Clinic hardware and accessibility limits.** Shared clinic desktops and older wall-mounted tablets struggle with full-screen animations (dropped frames, jank, sluggish wake-up, battery drain on mobile carts). Repeated full-screen motion also creates vestibular/accessibility risk and must honor `prefers-reduced-motion` anyway, leaving an instant static state as the safe default.
- **Brand backlash.** Marketing's goal is for everyone to feel positive about the new brand. Making tired nurses stare at a logo lockup before reading handoff notes doesn't build affinity—it teaches them to resent the rebrand as friction. (And there's no evidence a forced splash improves brand recall over seeing the actual redesigned workspace; recognition is unmeasured unless tested.)

### What to build instead (zero added wait)

Ship the rebrand where nurses actually look, without blocking entry:

1. **Direct visual rebrand in the workspace (0 ms delay).** Put the new logo lockup, color palette, typography, and surface tokens straight into the app header, login view, and shift-handoff cards. Every nurse experiences the new brand continuously across the whole shift.
2. **One-time, non-blocking "new look" banner.** Show a compact, dismissible banner or corner toast *after* the handoff screen is already interactive—no focus theft, no backdrop, one click to close (or auto-dismiss after they've seen it once), with an optional link to the rebrand announcement.
3. **Subtle, fast UI motion posture (100–300 ms max).** Carry the brand's feel into everyday interactions through shared easing and crisp directional discipline on drawers, tabs, and handoff confirmations—plus at most a quiet, non-blocking header mark settle (150–300 ms) or static mark, honoring `prefers-reduced-motion`. Never slow down routine controls with 1+ second brand curves.
4. **Redirect the 3.5-second animated logo to low-frequency surfaces.** Marketing's asset belongs where people have opted in to brand messaging—the public marketing site and rebrand launch page, release/announcement videos, customer onboarding materials, recruiting pages, event screens, and internal all-hands launch decks.

### How to handle Marketing

1. **Validate the goal before rejecting the tactic.** Start by agreeing that the rebrand deserves real visibility inside the product so nurses notice the investment. Avoid framing it as "engineering doesn't want to build it"—frame it around **how nurses will feel about the new brand** during shift change.
2. **Put the asset to work instead of shelving it.** Lead with the package above: the new visual system across 100% of shift screens + a one-time non-blocking announcement + a clear launch home for the 3.5-second animation outside the clinical workflow.
3. **Use a simple decision bar if they push back.** Tie the pushback to clinical readiness, older workstation performance, and accessibility compliance. If someone still argues nurses need to watch the animation at entry, keep the line firm on *never blocking shift handoffs or login*, and offer to validate rebrand awareness with 3–5 charge nurses using the zero-delay workspace update plus a muted, non-blocking test before escalating.
4. **If it escalates to leadership,** share a half-page tradeoff note: exact wait-time/workflow cost vs. zero-delay brand coverage vs. where the 3.5-second asset ships cleanly. That lets leadership make an operational call rather than a taste debate.

#### Ready-to-send reply

> We're excited to get the new brand in front of nurses on day one, and I want to make sure it lands well.
>
> Putting a 3.5-second full-screen splash in front of app open (or login) will backfire in a clinical workflow: nurses hit entry repeatedly across shift starts, timeouts, refreshes, and shared workstations, and older clinic tablets struggle with full-screen animation. Blocking handoff notes—even briefly—turns a rebrand win into daily friction and creates accessibility concerns for users with reduced-motion settings.
>
> Here's what I'd like to ship instead:
> - **Full visual rebrand live in the header, login screen, and handoff UI** so every nurse sees it all shift with zero delay.
> - **A one-time, dismissible "New look" banner** that doesn't block the workspace, linking out to the rebrand announcement.
> - **Fast, cohesive UI transitions** that carry the new brand feel without adding wait time.
> - **Put the 3.5-second animated logo on the public launch page, release/training videos, and internal launch deck**, where people actually have a moment to watch it.
>
> Happy to sync for 15 minutes this week to finalize the banner copy and handoff assets so we hit launch cleanly.

---

Bottom line: protect shift entry completely, give Marketing 100% visual presence inside the app with zero latency, and move the 3.5-second animation to low-frequency brand surfaces.
