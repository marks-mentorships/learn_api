# Final exercise: Use an API you have never seen
#
# The homestay works with a cleaning company. It has its own API, and all you get is its documentation.
# Press l to read it. Start the API with: api-learn serve cleaning
#
# Linh writes: "Listing 3 in Da Nang needs a cleaning on 2027-07-17, for 3 hours. Take the cheapest cleaner
# in that city who is free."
#
# Your key is in the variable CLEANING_KEY. Set it in your own tab: export CLEANING_KEY=cleaning-key
#
# Task: find the cleaner. Then write the curl command below that orders the cleaning.

curl -H "X-Api-Key: $CLEANING_KEY" 'http://127.0.0.1:8402/v1/cleaners?city=Da%20Nang&free=yes'
curl -H "X-Api-Key: $CLEANING_KEY" -H "Content-Type: application/json" -d '{"cleaner_id": 4, "listing_id": 3, "day": "2027-07-17", "hours": 3}' http://127.0.0.1:8402/v1/orders
