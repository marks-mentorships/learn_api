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
    deletes = [e for e in log[log.index(made[-1]):] if e["method"] == "DELETE"]
    ask(deletes, f"The order {gone} still exists. Which call takes it away?")
    if not any(e["path"] == gone and e["status"] == 204 for e in deletes):
        last = deletes[-1]
        ask(last["path"] == gone, f"You deleted {last['path']}, and the order {gone} still exists. Which id did the answer to your POST hold?")
        ask(False, f"The order {gone} still exists. The server says: {last['answer']['error']} What is missing in your request?")
    found = {question: answer.removesuffix(" No Content") for question, answer in answers("stage8/final_postman.txt").items()}
    one_by_one(found, [("204", "The body was empty. Which number did you see next to it?")])
