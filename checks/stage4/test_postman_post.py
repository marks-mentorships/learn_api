from checks.helpers import answers, ask, one_by_one, seen_by


RIGHT = {"listing_id": 9, "guest": "Lan", "check_in": "2027-09-03", "nights": 5}


def test_the_server_got_the_booking():
    log = [e for e in seen_by("homestay") if e["path"].rstrip("/") == "/bookings"]
    ask(log, "The server got no request to /bookings from Postman. Where do the bookings live?")
    posts = [e for e in log if e["method"] == "POST"]
    ask(posts, f"The server got a {log[-1]['method']}. Where in Postman do you choose the method?")
    last = posts[-1]
    ask(last["status"] == 201, f"The server says: {(last['answer'] or {}).get('error', '')} What does that ask you to change in Postman?")
    wrong = next((name for name in RIGHT if last["answer"].get(name) != RIGHT[name]), None)
    ask(wrong is None, f"The booking is made, but {wrong} is {last['answer'].get(wrong)}. What did Lan ask for?")


def test_you_read_the_answer():
    found = {question: answer.split(";")[0].removesuffix(" Created") for question, answer in answers("stage4/postman_post.txt").items()}
    one_by_one(found, [("201", "It worked, but it is not the code of a search. Which number did you see?"),
                       ("application/json", "Which value stands behind Content-Type in the last line of the log?")])
