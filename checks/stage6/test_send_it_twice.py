from checks.helpers import answers, call, one_by_one, practice_api


MAI = {"listing_id": 5, "guest": "Mai", "check_in": "2027-08-01", "nights": 2}


def twice(method: str, path: str, body: dict | None = None) -> tuple[int, int, int, int]:
    """Send a call two times. Returns how many bookings are new, changed and gone, and the second status code."""
    with practice_api() as server:
        before = {row["id"]: row for row in server.tables["bookings"]}
        call(server, method, path, body)
        status = call(server, method, path, body)[0]
        after = {row["id"]: row for row in server.tables["bookings"]}
    changed = sum(before[i] != after[i] for i in before.keys() & after.keys())
    return len(after.keys() - before.keys()), changed, len(before.keys() - after.keys()), status


def test_your_guesses_match_the_server():
    delete = twice("DELETE", "/bookings/12")
    one_by_one(answers("stage6/send_it_twice.txt"), [
        (str(twice("GET", "/bookings/12")[1]), "What does a call that only reads change?"),
        (str(twice("POST", "/bookings", MAI)[0]), "Look at the ids. Does the server know that the second request is the same one?"),
        (str(twice("PUT", "/bookings/12", MAI)[1]), "The second request puts the same version in the same place. What is different after it?"),
        (str(delete[2]), "Can the same booking go away two times?"),
        (str(delete[3]), "The first request took booking 12 away. What is there for the second one to find?"),
    ])
