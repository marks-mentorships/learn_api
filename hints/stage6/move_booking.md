## Hint 1

Look at booking 12 first. Which fields does it have? Which one of them changes?

## Hint 2

Does `PUT` repair one field, or does it replace the whole booking? So which fields does the body need? And how do you tell curl to use `PUT`?

## Hint 3

Long stays two nights in booking 20, and not one:

```
curl -X PUT -H "Content-Type: application/json" \
  -d '{"listing_id": 4, "guest": "Long", "check_in": "2027-06-25", "nights": 2}' \
  http://127.0.0.1:8400/bookings/20
```
