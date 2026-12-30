**Template settings**

| Field | Enter |
|---|---|
| Category | **Utility** (if asked for a type, choose **Default / Custom**) |
| Template name | `pickup_confirmation` |
| Language | **English** (`en`) |
| Variable type | **Number** |

**Header** (type: Text)

```
Pickup confirmed
```

**Body**

```
Hi {{1}}, your laundry pickup is booked.

Order number: {{2}}
Date: {{3}}
Time: {{4}}

Before the rider arrives, please tie your bag and label it with your order number. The rider will wait at the gate for up to 5 minutes.

You can reschedule for free until 8pm the night before your pickup.
```

**Footer**

```
Safi Fold, Nairobi
```

**Buttons** (both **Quick reply / Custom**)

| Button | Text |
|---|---|
| 1 | `Reschedule pickup` |
| 2 | `Talk to us` |

**Sample values**

| Variable | Meaning | Sample |
|---|---|---|
| `{{1}}` | First name | `Wanjiru` |
| `{{2}}` | Order number | `SF-10482` |
| `{{3}}` | Pickup date | `Thursday, 31 December` |
| `{{4}}` | Pickup window | `8am to 10am` |

**Before you submit**

- **Approval:** this is written to fit Utility because it confirms a booking the customer made and has no promotional content. Meta still makes the final call, so check the category shown after review. Adding discounts or "book again" lines could get it classed as Marketing.
- **Buttons:** quick replies only send the button text back to you. Your system or team needs to act on "Reschedule pickup" and "Talk to us". If you'd rather open a reschedule screen directly, use a URL button for the first one.
- **Late bookings:** if customers can book after 8pm for the next day, or for the same day, the free-reschedule deadline will already have passed when they get this message. In that case, decide what your policy is for them and adjust the last line or send those bookings a separate template.
