from checks.helpers import answers, ask, seen_by


def test_the_server_got_the_search():
    log = [e for e in seen_by("homestay") if e["path"].rstrip("/") == "/listings"]
    ask(log, "The server got no request to /listings from Postman. What does the address bar in Postman say?")
    query = log[-1]["query"]
    ask(query, "The request had no parameters. In which tab of Postman do you type them?")
    ask({"city", "max_price"} <= query.keys(), f"The server got {query}. Which of the two parameters is missing, or spelled in another way?")
    ask(query["city"].lower() == "hue" and query["max_price"] == "800000", f"The server got {query}. Are both values what the exercise asks for?")


def test_you_saw_who_was_asking():
    given = next(iter(answers("stage4/postman_get.txt").values()))
    ask("postman" in given.lower(), f"You wrote {given[:40]}. Which word stands behind User-Agent in the last line of the log?")
