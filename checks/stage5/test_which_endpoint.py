import re

from checks.helpers import answers, ask, one_by_one


def test_every_request_finds_its_endpoint():
    found = {question: re.sub(r"( \d{3})?\.?$", "", " ".join(answer.split())) for question, answer in answers("stage5/which_endpoint.txt").items()}
    bare = next((f"{question} -> {answer[:40]}" for question, answer in found.items() if answer.startswith("/")), None)
    ask(bare is None, f"Your line: {bare}. One path can be in the list more than once. Which word makes the difference?")
    one_by_one(found, [
        ("GET /listings/{id}", "What does the list have instead of the number?"),
        ("GET /listings", "Is a query part of the endpoint, or only of this one request?"),
        ("GET /bookings/{id}", "What is left when you take away the query, and replace the number with {id}?"),
        ("none", "The path is in the list. Is it there with this method?"),
        ("POST /bookings", "Which line of the list has this method and this path?"),
        ("none", "Look for the word cities in the list. What will the server answer?"),
    ])
