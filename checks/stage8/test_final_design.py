from checks.helpers import EXERCISES, a_collection_works, ask, call, practice_api

DESIGN = str(EXERCISES / "stage8/final_design.txt")
FIRST = {"booking_code": "HX7K2M", "flight": "VN172", "day": "2027-07-14", "people": 2}


def test_guests_order_pickups_and_the_staff_does_the_rest():
    a_collection_works(DESIGN, "/pickups", FIRST, change={"people": 3}, wrong=[{"people": "three"}, {"day": "tomorrow"}], open_to_all={"POST"})
    with practice_api(DESIGN) as server:
        call(server, "POST", "/pickups", FIRST)
        call(server, "POST", "/pickups", {**FIRST, "day": "2027-07-15"})
        status, body = call(server, "GET", "/pickups?day=2027-07-14", key=server.key)
        ask(status == 200 and body.get("total") == 1, f"A driver asks for the pickups of one day and gets {status}. Which endpoint does that need?")
