**Template setup**

| Field | Enter |
|---|---|
| Category | **Utility** (Default or Custom format, if asked) |
| Template name | `pickup_confirmation` |
| Language | English (`en`) |
| Variable type | Number |
| Media sample | None |

**Header** (Text)
```
Pickup confirmed
```

**Body**
```
Hi {{1}}, your Safi Fold pickup is booked.

Order number: {{2}}
Pickup date: {{3}}
Pickup window: {{4}}

Please have your laundry bag tied and labelled with your order number. Our rider will wait up to 5 minutes at the gate.

You can reschedule at no charge until 8pm the night before your pickup.
```

**Footer**
```
Safi Fold, Nairobi
```

**Buttons** (both Quick reply, type "Custom")

| Button | Text |
|---|---|
| 1 | `Reschedule pickup` |
| 2 | `Talk to us` |

**Sample values**

| Variable | Meaning | Sample |
|---|---|---|
| `{{1}}` | First name | `Amina` |
| `{{2}}` | Order number | `SF-10482` |
| `{{3}}` | Pickup date | `Thursday, 31 December` |
| `{{4}}` | Pickup window | `8am to 10am` |

**Before you submit**

- **Variable order:** the order number is `{{2}}`, so make sure your app sends the values in the order above.
- **Staying in Utility:** the wording sticks to the booking, with no offers or "book again" lines. Meta makes the final call on category, so check it after review.
- **Button handling:** quick replies send a message back to you, so your system or team needs to act on both. If you have a reschedule link in your app, you could make button 1 a "Visit website" button instead.
- **Late bookings:** if customers can book after 8pm for the next day, or for the same day, the reschedule line will be wrong for them when it arrives. In that case, use a separate template for those bookings without that line.
