from checks.helpers import EXERCISES, ask, call, practice_api


DESIGN = str(EXERCISES / "stage8/final_design.txt")
FIRST = {"booking_id": 12, "flight": "VN172", "day": "2027-07-14", "people": 2}


def test_a_pickup_can_be_written_and_read():
    with practice_api(DESIGN) as server:
        status, made = call(server, "POST", "/pickups", FIRST)
        ask(status not in (404, 405), f"A client sends POST /pickups, and your API answers {status}. How does something new get into a collection?")
        ask(status == 201, f"POST /pickups answers {status}. Which code says that something new exists now?")
        status, body = call(server, "GET", f"/pickups/{made['id']}")
        ask(status == 200 and body["flight"] == FIRST["flight"], f"GET /pickups/1 answers {status}. How does a client read a single one?")


def test_a_body_with_a_gap_is_refused():
    for name in FIRST:
        with practice_api(DESIGN) as server:
            status, _ = call(server, "POST", "/pickups", {k: v for k, v in FIRST.items() if k != name})
        ask(status == 400, f"A client forgets {name}, and your API answers {status}. How does your list say which fields the body needs?")
    with practice_api(DESIGN) as server:
        status, _ = call(server, "POST", "/pickups", {**FIRST, "people": "three"})
    ask(status == 400, 'A client sends "people": "three", and your API takes it. Which kind of value should that field have?')


def test_a_pickup_can_be_corrected_and_taken_back():
    with practice_api(DESIGN) as server:
        call(server, "POST", "/pickups", FIRST)
        status, _ = call(server, "PUT", "/pickups/1", {**FIRST, "people": 2})
        ask(status == 200, f"PUT /pickups/1 answers {status}. How does a new version take the place of the old one?")
        status, _ = call(server, "PUT", "/pickups/1", {"people": 2})
        ask(status == 400, f"A client sends PUT with one field, and your API answers {status}. Does PUT need less than POST?")
        status, _ = call(server, "DELETE", "/pickups/1")
        ask(status == 204, f"DELETE /pickups/1 answers {status}. Which code says that it worked, and that there is nothing to show?")


def test_only_drivers_read_the_whole_list():
    with practice_api(DESIGN) as server:
        call(server, "POST", "/pickups", FIRST)
        call(server, "POST", "/pickups", {**FIRST, "day": "2027-07-15"})
        status, _ = call(server, "GET", "/pickups")
        ask(status == 401, f"Somebody without a key reads GET /pickups and gets {status}. Who may see the whole list?")
        status, body = call(server, "GET", "/pickups?day=2027-07-14", key=server.key)
        ask(status == 200 and body.get("total") == 1, f"A driver asks for the pickups of one day and gets {status}. Which endpoint does that need?")
        ask(call(server, "GET", "/pickups/1")[0] == 200, "A guest has no key, and wants to see the own pickup. Which endpoint must work without one?")
        ask(len(server.design) == 5, f"Your list has {len(server.design)} endpoints. Which one can a query parameter replace?")
