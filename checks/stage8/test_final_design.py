from checks.helpers import EXERCISES, a_collection_works, ask, call, practice_api

DESIGN = str(EXERCISES / "stage8/final_design.txt")
FIRST = {"booking_id": 12, "flight": "VN172", "day": "2027-07-14", "people": 2}


def test_a_guest_can_order_a_pickup_and_only_drivers_see_all():
    a_collection_works(DESIGN, "/pickups", FIRST, change={"people": 3}, wrong={"people": "three"})
    with practice_api(DESIGN) as server:
        call(server, "POST", "/pickups", FIRST)
        call(server, "POST", "/pickups", {**FIRST, "day": "2027-07-15"})
        status, _ = call(server, "GET", "/pickups")
        ask(status == 401, f"Somebody without a key reads GET /pickups and gets {status}. Who may see the whole list?")
        status, body = call(server, "GET", "/pickups?day=2027-07-14", key=server.key)
        ask(status == 200 and body.get("total") == 1, f"A driver asks for the pickups of one day and gets {status}. Which endpoint does that need?")
        ask(len(server.design) == 5, f"Your list has {len(server.design)} endpoints. Which one can a query parameter replace?")
