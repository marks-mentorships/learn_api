from checks.helpers import ask, practice_api, run_script


def test_every_booking_came_back():
    with practice_api() as server:
        log = [e for e in run_script("stage1/every_booking.sh", server) if e["path"].rstrip("/") == "/bookings"]
        total = len(server.tables["bookings"])
    ask(log, "No request went to /bookings. Which path holds the bookings?")
    broken = next((e for e in log if e["status"] != 200), None)
    ask(broken is None, f"One answer says: {broken['answer']['error'] if broken else ''} Which command sent it?")
    seen = {row["id"] for e in log for row in e["answer"]["data"]}
    ask(len(seen) > 20, f"You have {len(seen)} of {total} bookings. Which field in the last line of the answer says that there are more?")
    ask(len(seen) == total, f"You have {len(seen)} of {total} bookings. What does next_page say in your last answer?")
