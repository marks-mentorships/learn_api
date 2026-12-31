# Exercise: Make a booking
#
# Mai books listing 5 from 2027-08-01, for 2 nights. The endpoint is /bookings.
# Its body needs listing_id (a number), guest (text), check_in (a date) and nights (a number).
#
# Before you start: which status code do you expect when it works? It is not 200.
#
# Task: below, write one curl command that makes this booking.

curl -H "Content-Type: application/json" -d '{"listing_id": 5, "guest": "Mai", "check_in": "2027-08-01", "nights": 2}' http://127.0.0.1:8400/bookings
