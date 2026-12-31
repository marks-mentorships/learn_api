# Exercise: Move a booking
#
# Hoa has booking 12, and arrives one week later: on 2027-07-21, not on 2027-07-14. Nothing else changes.
#
# Before you start: look at booking 12. If you send only the new date with PUT, what is left of the booking?
#
# Task: below, write one curl command that changes booking 12.

curl -X PUT -H "Content-Type: application/json" -d '{"listing_id": 3, "guest": "Hoa", "check_in": "2027-07-21", "nights": 3}' http://127.0.0.1:8400/bookings/12
