**Template fields**

| Field | Enter |
|---|---|
| Name | `pickup_confirmation` |
| Category | **Utility** |
| Language | English (`en`) |
| Variable type (if asked) | Number |
| Header | None |
| Footer | None |

**Body**

```
Hi {{1}}, your Safi Fold laundry pickup is booked.

Pickup date: {{2}}
Pickup window: {{3}}
Order number: {{4}}

Please tie your laundry bag and label it with your order number. Our rider will wait up to 5 minutes at the gate.

You can reschedule for free until 8pm the night before your pickup.
```

**Sample values**

| Variable | Meaning | Sample |
|---|---|---|
| `{{1}}` | First name | `Wanjiku` |
| `{{2}}` | Pickup date | `Thursday, 31 December` |
| `{{3}}` | Pickup window | `8am to 10am` |
| `{{4}}` | Order number | `SF-10482` |

The samples are made up, so change the order number to match your real format.

**Buttons** (both of type Quick reply)

1. `Reschedule pickup`
2. `Talk to us`

**Before you submit**

- **Category:** keep offers, discounts and "book again" lines out, as they can get it classed as marketing. Approval and category are Meta's decision, so check which category it shows once approved.
- **Buttons:** quick replies only send that text back to you, so your system or a team member has to respond. If you'd rather open a reschedule screen or place a call, use a URL or phone button and supply the link or number.
- **Late bookings:** if the app accepts a booking after 8pm for the next day, the free-reschedule line is already out of date when it arrives. Either block those bookings or use a separate template without that line.
