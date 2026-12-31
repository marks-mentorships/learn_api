import re

from checks.helpers import answers, ask, one_by_one


def test_every_sentence_has_its_call():
    found = {question: re.sub(r"https?://[^/]+", "", answer) for question, answer in answers("stage6/match_calls.txt").items()}
    gap = next((f"{q[:70]} -> {a[:40]}" for q, a in found.items() if "{" in a), None)
    ask(gap is None, f"Your line: {gap}. In the list, the braces are a gap. What does this sentence put there?")
    odd = next((f"{q[:70]} -> {a[:40]}" for q, a in found.items() if not re.fullmatch(r"[a-z]+ /(bookings|listings)(/\d+)?(\?.*)?", a, re.I)), None)
    ask(odd is None, f"Your line: {odd}. How does practice/homestay.txt write such a method and such a path?")
    one_by_one(found, [
        ("GET /bookings/12", "Linh only wants to look. Which call never changes anything?"),
        ("POST /bookings", "This booking has no number yet. So what can the path hold?"),
        ("PUT /bookings/12", "The booking exists already. Which call puts a new version in its place?"),
        ("DELETE /bookings/12", "Afterwards there is no booking 12. Which call does that, and does the path need a verb?"),
        ({"GET /listings?city=Hue", "GET /listings"}, "Is this reading or changing? And where does a filter go?"),
    ])
