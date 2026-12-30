**Template setup**

| Field | Enter |
|---|---|
| Name | `pickup_confirmation` |
| Category | Utility |
| Language | English |
| Variable type (if asked) | Number |

**Header** (type: Text)

```
Pickup confirmed
```

**Body**

```
Hi {{1}}, your Safi Fold laundry pickup is booked.

Date: {{2}}
Time: {{3}}
Order number: {{4}}

Please tie your laundry bag and label it with your order number. Our rider will wait up to 5 minutes at the gate.

You can reschedule free of charge until 8pm the night before your pickup.
```

**Footer:** leave blank.

**Buttons** (both of type Quick reply)

| Button | Text |
|---|---|
| 1 | `Reschedule` |
| 2 | `Talk to us` |

**Sample values**

| Variable | Meaning | Sample |
|---|---|---|
| `{{1}}` | First name | `Wanjiru` |
| `{{2}}` | Pickup date | `Thursday, 7 January` |
| `{{3}}` | Pickup window | `8am to 10am` |
| `{{4}}` | Order number | `SF-10482` |

The samples are made up, so change the order number to match your real format.

**Before you submit**

- **Category:** nothing here is promotional, so it fits utility, but Meta makes the call. Check the category shown after approval, and keep offers and referral lines out of any later edits.
- **Late bookings:** if customers can book after 8pm for the next day, or book same-day, the reschedule line offers them a deadline that has already passed. In that case, confirm what applies to them; they may need a separate template.
- **Buttons:** quick replies only send the button text back to you. Your system or team needs to answer both, and to apply the 8pm cutoff when someone taps `Reschedule`.
