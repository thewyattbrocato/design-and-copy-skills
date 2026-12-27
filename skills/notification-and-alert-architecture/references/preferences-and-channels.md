# Preferences, defaults and mobile channels

Load when designing a notification preferences screen, setting default channel states, adding quiet hours, disclosing mandatory alerts or mapping mobile OS interruption levels.

## Designing the notification preferences matrix

Users turn off all notifications when settings are either too blunt (one global toggle) or too granular (40 unlabeled switches mirrored from backend event names).

### Group by human activity, not internal services

Organize settings into **3 to 6 recognizable activity categories** crossed with **actual delivery channels** (for example `In-app`, `Mobile push`, `Email` or `Email digest`):
1. **Direct requests & mentions** (someone named you, assigned you work, requested approval).
2. **Activity on items you follow** (comments, status changes on watched projects).
3. **Background jobs & completions** (finished exports, imports, scheduled reports).
4. **Product updates & tips** (optional release notes or guidance — always separate from operational alerts).

### Start with low-noise defaults

Set defaults for a calm first week; people should opt *up* into more noise, not fight to turn it off:
- **Direct requests & mentions:** In-app on, immediate push or email on (respecting quiet hours).
- **Followed activity:** In-app on (batched/grouped), push off, email set to daily digest or off.
- **Background jobs:** In-app on, email on only for long-running jobs or failures, push off.
- **Product updates & tips:** Off by default (or explicit opt-in), never bundled inside operational toggles.

Keep controls instant-applying with clear confirmation (or follow the product's existing settings save model; see `form-design` if installed), use visible non-color toggle states, and let users mute a single noisy thread directly from the inbox or email footer without changing global rules.

## Mandatory security and billing notices

Some notices cannot be turned off (password resets, unusual sign-in alerts, failed billing charges, legal terms changes).

- **Separate them visually and structurally** from optional preferences in a short plain block ("Account security and billing alerts are always sent to your account email so you don't lose access").
- **Do not render fake disabled toggles** mixed into the preference grid; disabled switches with no explanation read like a broken control or permission bug.
- **Keep the mandatory category strictly honest:** never slip feature launches, surveys or upsells into the security/billing bucket.

## Quiet hours and do-not-disturb

When a product sends mobile push, SMS or urgent desktop alerts, provide a first-class quiet-hours schedule:
- Clear **enabled/disabled** control, **start and end time**, and **days** if relevant (for example weeknights or weekends).
- Show the **active timezone explicitly** (auto-detected with a way to change it when traveling) so users know whether 22:00 means their local clock or server UTC.
- State plainly **what happens during quiet hours** (notifications wait in the in-app inbox or roll into the next morning's summary) and **what, if anything, breaks through** (strictly critical safety or security incidents).

## Mobile OS interruption levels

On mobile platforms (such as Apple iOS interruption levels and Android notification channels), map each event category honestly to the OS priority tier:

| Tier | Behavior | Reserve strictly for |
|---|---|---|
| **Passive / Silent** | Appears in notification center or scheduled summary; no sound, vibration or screen wake | Non-urgent updates, background completions, summaries |
| **Active / Default** | Standard alert; obeys Focus / Do Not Disturb and user summary schedules | Direct messages, mentions, standard timely updates |
| **Time-Sensitive / High** | Breaks through Focus / scheduled summary | Imminent real-world or account events relevant right now (login verification, expiring hold, urgent dispatch) |
| **Critical / Alarm** | Bypasses silent switch and Focus (requires special platform entitlement) | Genuine health, personal safety or physical security emergencies only |

Abusing high tiers for routine updates prompts the OS to ask the user whether to revoke the app's permission — costing the product the ability to deliver genuine urgent alerts later.
