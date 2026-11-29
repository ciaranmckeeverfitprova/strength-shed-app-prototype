# Campaign status

`campaign_status.json` is the single source of truth for availability. The 8am delivery reads it every morning before sending anything.

| Field | Meaning |
|---|---|
| `total_spaces` | 4 |
| `confirmed_paid_bookings` | Spaces you've confirmed as **paid**. Only you confirm these. |
| `remaining_spaces` | `total_spaces` minus `confirmed_paid_bookings` |
| `availability_verified` | `true` only once you've confirmed the current count. Until then, nothing shows a "remaining spaces" number. |
| `offer_open` | `false` after 6pm UK on Friday 4 December, or as soon as all four spaces are filled |
| `saturday_contingency_authorised` | `true` only if you explicitly approve the Saturday final-space offer |

## How to update it
Message me in this session, for example:
- "Booking confirmed and paid: 1" (or "2 paid so far")
- "Sold out"
- "Authorise Saturday: one genuine space left"

I'll update the file, rebuild any slides that show availability, and push it, so the next 8am delivery uses the new numbers. I never change these numbers without your confirmation.

## Rules the delivery follows
- If `remaining_spaces` is 0, promotional content stops and you get a "campaign at capacity" notice instead.
- If `availability_verified` is `false`, slides and Stories use the general wording "Four spaces in total", and the delivery flags it.
- The Saturday assets are only sent as ready to publish when `saturday_contingency_authorised` is `true`.
