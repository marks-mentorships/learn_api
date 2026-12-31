from checks.helpers import EXERCISES, a_collection_works, ask, call, practice_api

DESIGN = str(EXERCISES / "stage7/reviews_api.txt")
FIRST = {"listing_id": 3, "stars": 5, "text": "Quiet and clean."}


def test_a_guest_can_write_read_correct_and_take_back_a_review():
    a_collection_works(DESIGN, "/reviews", FIRST, change={"stars": 2}, wrong={"stars": "three"})
    with practice_api(DESIGN) as server:
        call(server, "POST", "/reviews", FIRST)
        call(server, "POST", "/reviews", {**FIRST, "listing_id": 4})
        status, body = call(server, "GET", "/reviews")
        ask(status == 200 and body.get("total") == 2, f"GET /reviews answers {status}. How does everybody read all reviews?")
        ask(call(server, "GET", "/reviews?listing_id=3")[1].get("total") == 1, "Reviews of one listing do not come back. Does the path name the collection only?")
        ask(len(server.design) == 5, f"Your list has {len(server.design)} endpoints. Which one can a query parameter replace?")
