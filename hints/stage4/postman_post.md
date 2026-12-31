## Hint 1

Compare it with your last request in Postman. What has to change: the method, the address, the body, or all three?

## Hint 2

Where do you choose the method? Which two choices in the tab **Body** make it JSON? Which four fields does a booking need?

## Hint 3

Thu's booking from Stage 3 looks like this in Postman:

```
method   POST
address  http://127.0.0.1:8400/bookings
Body     raw, JSON
{"listing_id": 4, "guest": "Thu", "check_in": "2027-08-10", "nights": 3}
```

The status code stands next to the answer. The value of `Content-Type` is in the last line of the log.
