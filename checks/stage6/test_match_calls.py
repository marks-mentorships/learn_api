from checks.helpers import answers, one_by_one


def test_every_sentence_has_its_call():
    one_by_one(answers("stage6/match_calls.txt"), [
        ("GET /bookings/12", "Linh only wants to look. Which call never changes anything?"),
        ("POST /bookings", "This booking has no number yet. So what can stand in the path?"),
        ("PUT /bookings/12", "The booking exists already. Which call puts a new version in its place?"),
        ("DELETE /bookings/12", "Afterwards there is no booking 12. Which call does that, and does the path need a verb?"),
        ({"GET /listings?city=Hue", "GET /listings"}, "Is this reading or changing? And where does a filter go?"),
    ])
