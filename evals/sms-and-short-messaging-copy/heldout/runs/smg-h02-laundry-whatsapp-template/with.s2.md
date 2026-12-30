**Template name:** `pickup_confirmation`
**Category:** Utility
**Language:** English
**Variable type:** Number (if the form asks)

**Header** (Text)
```
Pickup booked
```

**Body**
```
Hi {{1}}, your Safi Fold laundry pickup is booked.

Date: {{2}}
Time: {{3}}

Please have your laundry bag tied and labelled with your order number, {{4}}. Our rider will wait up to 5 minutes at the gate.

Need a different time? You can reschedule for free until 8pm the night before your pickup.
```

**Footer**
```
Safi Fold, Nairobi
```

**Buttons**

| Order | Type | Button text |
|---|---|---|
| 1 | Quick reply (Custom) | `Reschedule` |
| 2 | Quick reply (Custom) | `Talk to us` |

**Sample values** (examples for the reviewer, not real customer data)

| Variable | Meaning | Sample |
|---|---|---|
| `{{1}}` | First name | `Amina` |
| `{{2}}` | Pickup date | `Thursday 14 January` |
| `{{3}}` | Pickup window | `8am to 10am` |
| `{{4}}` | Order number | `SF-10482` |

**Before you submit**

- **Keep offers out.** A discount or "refer a friend" line, even in the footer, can get it classed as marketing. Check the category after approval too, since it can be changed from what you picked.
- **Wire up the buttons.** Quick replies only send the button text back to you. Your system or team needs to respond to `Reschedule` and `Talk to us`.
- **Check late bookings.** If customers can book same-day, or after 8pm for the next day, the free-reschedule line is wrong for them. In that case, don't send them this template as it stands; use a second version with the rule that applies to them.
- **Get opt-in.** Make sure the app's booking or sign-up flow gets the customer's agreement to receive WhatsApp messages from Safi Fold.
