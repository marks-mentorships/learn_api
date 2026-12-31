from checks.helpers import answers, ask, one_by_one, seen_by


RIGHT = {"cleaner_id": 3, "listing_id": 9, "day": "2027-07-20", "hours": 2}


def test_the_order_was_made_and_cancelled():
    log = seen_by("cleaning")
    made = [e for e in log if e["method"] == "POST" and e["status"] == 201]
    error = (log[-1]["answer"] or {}).get("error", "")
    ask(made, f"No order was made from Postman yet. The last answer says: {error} What does the documentation say about it?")
    wrong = next((name for name in RIGHT if made[-1]["answer"].get(name) != RIGHT[name]), None)
    ask(wrong is None, f"Your last order says {wrong}: {made[-1]['answer'].get(wrong)}. What did Linh write, and who is Yen?")
    gone = f"/v1/orders/{made[-1]['answer']['id']}"
    ask(any(e["method"] == "DELETE" and e["path"] == gone and e["status"] == 204 for e in log[log.index(made[-1]):]),
        f"The order {gone} still exists. Which call takes it away?")


def test_you_read_the_answer():
    found = {question: answer.removesuffix(" No Content") for question, answer in answers("stage8/final_postman.txt").items()}
    one_by_one(found, [("204", "The body was empty. Which number stood next to it?")])
