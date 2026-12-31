import secrets

from checks.helpers import ask, practice_api, run_script


RIGHT = {"cleaner_id": 4, "listing_id": 3, "day": "2027-07-17", "hours": 3}


def test_the_cleaning_is_ordered():
    key = secrets.token_hex(8)
    with practice_api("cleaning", key=key) as server:
        log = run_script("stage8/final_use.sh", server, address="127.0.0.1:8402", CLEANING_KEY=key)
        orders = server.tables["orders"]
    last = log[-1]
    error = (last["answer"] or {}).get("error", "")
    ask(last["status"] != 401, f"The server says: {error} How does the documentation want the key, and from which variable?")
    ask(not error, f"{last['method']} {last['path']}: the server says: {error} What does the documentation say about it?")
    ask(orders, "The server answered, but nobody ordered a cleaning. Which call creates something?")
    ask(len(orders) == 1, f"You ordered {len(orders)} cleanings. How many does Linh want to pay for?")
    ask(orders[0]["cleaner_id"] == 4, f"Cleaner {orders[0]['cleaner_id']} got the order. Is that person in Da Nang, free, and the cheapest?")
    wrong = next((name for name in RIGHT if orders[0].get(name) != RIGHT[name]), None)
    ask(wrong is None, f"The order says {wrong}: {orders[0].get(wrong)}. What did Linh write?")
