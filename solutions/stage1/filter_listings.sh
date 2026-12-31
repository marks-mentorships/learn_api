# Exercise: Ask for less
#
# A guest writes: "I need a place in Da Nang, for at most 1,000,000 VND a night."
#
# Before you start: the API has 12 listings. How many do you expect to be left?
#
# Task: below, write one curl command, so that the server sends only the listings that fit both wishes.

curl 'http://127.0.0.1:8400/listings?city=Da%20Nang&max_price=1000000'
