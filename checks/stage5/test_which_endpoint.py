from checks.helpers import answers, one_by_one


def test_every_request_finds_its_endpoint():
    found = {question: " ".join(answer.replace("{id}", "{ID}").split()).rstrip(".") for question, answer in answers("stage5/which_endpoint.txt").items()}
    one_by_one(found, [
        ("GET /listings/{id}", "What stands in the list in the place of the number?"),
        ("GET /listings", "Is a query part of the endpoint, or only of this one request?"),
        ("GET /bookings/{id}", "What is left when you take away the query, and put {id} in the place of the number?"),
        ("none", "The path is in the list. Is it there with this method?"),
        ("POST /bookings", "Which line of the list has this method and this path?"),
        ("none", "Look for the word cities in the list. What will the server answer?"),
    ])
