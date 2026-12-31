# Exercise: Is that all of them?
#
# Linh asks how many nights the guests booked in total. An sends one request to /bookings, adds up the
# nights, and gives Linh the number. Tuan says: "That is far too low." An made no mistake in the sum.
#
# Before you start: send that request yourself, and read the last line of the answer.
#
# Task: below, write the curl commands that bring back every booking. One command per line.

curl 'http://127.0.0.1:8400/bookings?page=1'
curl 'http://127.0.0.1:8400/bookings?page=2'
curl 'http://127.0.0.1:8400/bookings?page=3'
