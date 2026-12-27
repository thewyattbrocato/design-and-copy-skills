# Flows and states

Screen layouts fail most often at the seams between screens, not inside a single screen. Trace the paths and failure states before locking box positions.

## Mapping a user flow or wireflow

- **Anchor entry and exit first.** State where the user starts (search result, notification link, dashboard row) and what concrete completion looks like before filling the middle steps. Working backward from completion exposes unnecessary steps.
- **Label every connector with trigger and condition.** Arrows without labels are ambiguous. Write the action or rule on the connector: `Click "Submit quote" (order > $5k)` -> `Pending approval`, versus `(standard items in stock)` -> `Instant confirmation`.
- **Keep backward and edit paths explicit.** Users change dates, fix quantities, or switch methods mid-flow. Show where `Back` or `Edit` returns and state whether entered inputs persist.
- **Choose wireflow vs box-and-arrow flowchart.** Use a **text/box flowchart** when deciding pure branching logic across many routes; use a **wireflow** (low-fidelity mini-screens linked by arrows) when layout choices inside a screen drive which path the user sees next.

## Mandatory non-happy states checklist

Check every screen or step in a flow against these states and include the ones that can happen:

| State | What the wireframe must show | Recovery path |
| --- | --- | --- |
| **Initial / before input** | Clear prompt, suggested starting action, or sample queries so the screen is not a blank void | First-click shortcut or direct input |
| **Empty (zero items)** | Plain explanation of why nothing appears and one primary way to populate or create | Action button or filter-reset link |
| **Zero results (search/filter)** | Current active filters/query shown clearly so the user sees why nothing matched | Clear filters, broaden scope, or alternate route |
| **Loading / slow work** | Placeholder skeleton or inline progress indicator on the active region; disable duplicate submits | Cancel option or timeout message for slow jobs |
| **Inline validation** | Field-level rule message positioned right by the offending input, preserving other entries | Edit in place; clear error on correction |
| **System / payment / permission failure** | Plain statement of what failed without blaming the user, keeping the user's draft intact | Retry action, alternate method, or support route |
| **Pending / async hold** | Current status badge, expected next step, and who acts next | Return to list or cancel/edit if allowed |
| **Narrow / mobile collapse** | Source reading order when sidebars or multi-column panels stack vertically | Keep search/primary action near the top |

## Worked mini-pattern: multi-branch checkout or intake

```text
[1. Select Scope]
   |-- standard items ready --> [2. Schedule / Slot] --(no slots)--> [Waitlist / Next Open Date]
   |                                 | (slot picked)
   |                                 v
   |-- custom / restricted ---> [2B. Request Review] --> [Confirmation: Pending Review]
                                     ^
[3. Confirm & Authorize] <--(edit)---+
   |-- valid & authorized --> [4. Confirmed Receipt + Next Actions]
   |-- auth declined -------> [3. Confirm (Inline Retry / Switch Method, inputs kept)]
```

Notice three traits: the branching rule sits on the connector, failed authorization keeps the user's inputs on Step 3 rather than restarting at Step 1, and unavailable inventory routes to a concrete fallback instead of a dead end.
