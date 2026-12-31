# Exercise: Show who you are
#
# An needs the payouts of the listings. That is money, so the API wants a key. Tuan gave An one.
# The lesson page shows the key. Put it in the variable HOMESTAY_KEY, in your own tab.
#
# Before you start: this file goes to GitHub later. What must not be in it?
#
# Task: below, write one curl command that gets /payouts.

curl -H "Authorization: Bearer $HOMESTAY_KEY" http://127.0.0.1:8400/payouts
