from checks.helpers import ask, practice_api, run_script


def test_only_the_listings_that_fit_come_back():
    with practice_api() as server:
        last = [e for e in run_script("stage1/filter_listings.sh", server) if e["path"].startswith("/listing")][-1:]
    ask(last, "No request went to /listings. Which path did you use for the listings in the last stage?")
    error = (last[0]["answer"] or {}).get("error")
    ask(not error, f"The server says: {error} Which part of your address does it mean?")
    query, rows = last[0]["query"], last[0]["answer"].get("data", [])
    ask(query, f"Your address has no ? part, so the server sent {len(rows)} listings. Where does a filter go in an address?")
    ask("city" in query or "max_price" in query, f"The server got {query} and knows no such filter, so it ignored it. What are the fields called in the answer?")
    ask("max_price" in query or len(query) == 1, f"The server got {query}, but the guest says 'at most'. How does the lesson write that in front of a field name?")
    ask("max_price" in query, f"The server got only {query}. What does & mean to your shell when the address has no quotes?")
    ask("city" in query, f"The server got only {query}. Which of the two wishes is missing?")
    ask([row["id"] for row in rows] == [3], f"The server got {query} and found {len(rows)} listings. Which value is not what the guest wrote?")
