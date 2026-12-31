## Hint 1

Which parts does this request need, besides the address? What must the server know about Mai, and what must it know about the format?

## Hint 2

Which option of curl carries the body? Which header says that it is JSON? And which quotes go around the whole body?

## Hint 3

Binh books listing 2 from 2027-09-10, for 1 night:

```
curl -H "Content-Type: application/json" \
  -d '{"listing_id": 2, "guest": "Binh", "check_in": "2027-09-10", "nights": 1}' \
  http://127.0.0.1:8400/bookings
```
