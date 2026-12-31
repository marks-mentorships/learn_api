from checks.helpers import ask, practice_api, run_script


def test_only_the_listings_that_fit_come_back():
    with practice_api() as server:
        last = [e for e in run_script("stage1/filter_listings.sh", server) if e["path"].startswith("/listing")][-1:]
    ask(last and last[0]["status"] == 200, "The server did not answer with listings. Which path did you use for them in the last stage?")
    query, rows = last[0]["query"], last[0]["answer"].get("data", [])
    ask(query, f"The server got no question mark part, so it sent {len(rows)} listings. Where does a wish go in the address?")
    ask("city" in query or "max_price" in query, f"The server got {query} and knows no such filter, so it ignored it. How are the fields called?")
    ask("max_price" in query, f"The server got only {query}. What does & mean to your shell when the address has no quotes?")
    ask("city" in query, f"The server got only {query}. Which of the two wishes is missing?")
    ask([row["id"] for row in rows] == [3], f"The server got {query} and found {len(rows)} listings. Which value is not what the guest wrote?")
