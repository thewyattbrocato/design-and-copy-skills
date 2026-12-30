**Template settings**

| Field | Enter |
|---|---|
| Category | **Utility** (if asked for a type, choose **Default / Custom**) |
| Name | `pickup_confirmation` |
| Language | **English** (`en`) |
| Variable type (if asked) | **Number** |

**Header** (type: Text)

```
Pickup confirmed
```

**Body**

```
Hi {{1}}, your laundry pickup for order {{4}} is booked.

Date: {{2}}
Time: {{3}}

Please have your bag tied and labelled with your order number, {{4}}. Our rider will wait up to 5 minutes at the gate.

Need a different time? You can reschedule for free until 8pm the night before pickup.
```

**Footer**

```
Safi Fold laundry pickup and delivery
```

**Buttons** (both **Quick reply**, listed as "Custom" in some screens)

| Button | Text |
|---|---|
| 1 | `Reschedule pickup` |
| 2 | `Talk to us` |

**Sample values**

| Variable | Meaning | Sample |
|---|---|---|
| `{{1}}` | First name | `Wanjiku` |
| `{{2}}` | Pickup date | `Thursday, 31 December` |
| `{{3}}` | Pickup window | `8am to 10am` |
| `{{4}}` | Order number | `SF-10482` |

**Before you submit**

- **Keeping it utility:** it confirms a booking the customer made. Don't add offers, discount codes or "book again" lines, which can get it classed as marketing. Meta makes the final call, so check the category shown after review.
- **Variable order:** `{{4}}` appears first and twice in the body. Your app should send values in number order: name, date, window, order number. If the editor rejects the numbering, renumber by first appearance (order number becomes `{{2}}`, date `{{3}}`, time `{{4}}`) and change the sending code to match.
- **Buttons:** quick replies only send a message back to you. Your system or team needs to act on "Reschedule pickup" and answer "Talk to us".
- **Late bookings:** if customers can book after 8pm for the next day, or for the same day, the free-reschedule deadline will already have passed when they get this. If so, tell me your rule for those bookings and I'll adjust the wording or write a second template.
