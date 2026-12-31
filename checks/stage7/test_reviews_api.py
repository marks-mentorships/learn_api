from checks.helpers import EXERCISES, ask, call, practice_api


DESIGN = str(EXERCISES / "stage7/reviews_api.txt")
FIRST = {"listing_id": 3, "stars": 5, "text": "Quiet and clean."}


def test_a_review_can_be_written_and_read():
    with practice_api(DESIGN) as server:
        status, made = call(server, "POST", "/reviews", FIRST)
        ask(status not in (404, 405), f"A client sends POST /reviews, and your API answers {status}. How does something new get into a collection?")
        ask(status == 201, f"POST /reviews answers {status}. Which code says that something new exists now?")
        status, body = call(server, "GET", f"/reviews/{made['id']}")
        ask(status == 200 and body["text"] == FIRST["text"], f"GET /reviews/1 answers {status}. How does a client read a single one?")


def test_a_body_with_a_gap_is_refused():
    for name in FIRST:
        with practice_api(DESIGN) as server:
            status, _ = call(server, "POST", "/reviews", {k: v for k, v in FIRST.items() if k != name})
        ask(status == 400, f"A client forgets {name}, and your API answers {status}. How does your list say which fields the body needs?")
    with practice_api(DESIGN) as server:
        status, _ = call(server, "POST", "/reviews", {**FIRST, "stars": "three"})
    ask(status == 400, 'A client sends "stars": "three", and your API takes it. Which kind of value should that field have?')


def test_a_review_can_be_corrected_and_taken_back():
    with practice_api(DESIGN) as server:
        call(server, "POST", "/reviews", FIRST)
        status, _ = call(server, "PUT", "/reviews/1", {**FIRST, "stars": 2})
        ask(status == 200, f"PUT /reviews/1 answers {status}. How does a new version take the place of the old one?")
        status, _ = call(server, "PUT", "/reviews/1", {"stars": 2})
        ask(status == 400, f"A client sends PUT with one field, and your API answers {status}. Does PUT need less than POST?")
        status, _ = call(server, "DELETE", "/reviews/1")
        ask(status == 204, f"DELETE /reviews/1 answers {status}. Which code says that it worked, and that there is nothing to show?")


def test_the_list_can_be_filtered_without_a_new_endpoint():
    with practice_api(DESIGN) as server:
        call(server, "POST", "/reviews", FIRST)
        call(server, "POST", "/reviews", {**FIRST, "listing_id": 4})
        status, body = call(server, "GET", "/reviews")
        ask(status == 200 and body.get("total") == 2, f"GET /reviews answers {status}. How does everybody read all reviews?")
        ask(call(server, "GET", "/reviews?listing_id=3")[1].get("total") == 1, "Reviews of one listing do not come back. Does the path name the collection only?")
        ask(len(server.design) == 5, f"Your list has {len(server.design)} endpoints. Which one can a query parameter replace?")
