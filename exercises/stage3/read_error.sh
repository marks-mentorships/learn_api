# Exercise: Let the error tell you
#
# Nam wants listing 5 from 2027-08-20, for 4 nights. The command below has three mistakes.
#
# Task: do not search for them. Send the command, read the answer, and repair only what the answer names.
# Then send it again. How many times do you need?
#
# Try it:    bash exercises/stage3/read_error.sh
# Check it:  press v in the course window

curl -H "Content-Type: application/json" -d '{"listing_id": 50, "guest": "Nam", "nights": "4"}' http://127.0.0.1:8400/bookings
