# Continuous discovery, assumption mapping and decision alignment

Load **only** when a team is framing ongoing product discovery across competing feature requests, mapping unverified assumptions before a multi-week prototype, or breaking a loud-voice deadlock on solution direction. **Do not load** for quick informal hallway clarity checks, single-question rewrites, or direct usability tests of a known interface bug.

## Outcome, opportunities, and competing solutions

Do not jump straight from stakeholder feature requests or ticket queues into building one pet solution.

1. **Name the measurable product outcome** first (what customer or business behavior must move, without guessing metrics).
2. **Map customer opportunities underneath it.** An opportunity is a real unmet pain, barrier, or desire heard in story-based interviews or support logs—never a disguised feature request. Keep every node grounded in supplied material or mark `[to collect from recent customer stories]`.
3. **Pick one target opportunity, then generate multiple competing solutions.** Avoid defending a single idea in isolation; put two or three distinct approaches side by side so the team tests trade-offs rather than falling in love with one concept.

## Five-risk assumption mapping and one-day checks

Before spending weeks building a full prototype or sync architecture, trace a candidate solution step by step (what the user and system must do from start to finish) and list hidden leaps across five lenses:

| Risk lens | Question it tests |
|---|---|
| Desirability | Do target users actually want this enough to switch from what they do today? |
| Viability | Does the unit economics, pricing, or operational burden work for the business? |
| Feasibility | Can we build or maintain it reliably under real technical constraints? |
| Usability | Can target users find and finish the core step without help? |
| Ethical and harm | Could this mislead, exclude, expose data, or create safety/compliance risk? |

Isolate the **single highest-risk unverified assumption**—usually desirability or viability—and prescribe the cheapest test that can fail it in hours or one day (a manual concierge check, a rough single-task slice, a one-question in-product intercept, or auditing existing logs) with an explicit pass/pivot rule before writing production code. State clearly what humans must run and observe.

## Breaking loud-voice deadlocks

When open brainstorming lets one senior voice anchor the room while others stay quiet:

1. **Generate independently ("together alone").** Have each participant sketch or write candidate solutions silently on paper before any group discussion.
2. **Review silently.** Post options anonymously, let the group mark specific promising mechanics quietly, and collect quick clarifications without debate.
3. **Explicit Decider call, then small-round check.** Have the named decision-maker pick one or two concrete rough facades to test with roughly five target users rather than building on meeting consensus.
