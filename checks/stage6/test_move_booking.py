from checks.helpers import ask, practice_api, run_script


OLD = {"id": 12, "listing_id": 3, "guest": "Hoa", "check_in": "2027-07-14", "nights": 3}


def test_only_the_date_of_booking_12_changed():
    with practice_api() as server:
        before = len(server.tables["bookings"])
        last = run_script("stage6/move_booking.sh", server)[-1]
        rows = server.tables["bookings"]
    booking = next((row for row in rows if row["id"] == 12), None)
    ask(booking, "Booking 12 is gone. Hoa still wants to come. Which call changes a booking and keeps it?")
    ask(len(rows) == before, "There is one booking more than before. Which call changes a booking, and adds none?")
    error = (last["answer"] or {}).get("error", "")
    ask("Missing" not in error, f"The server says: {error} Does PUT repair the old booking, or put a new one in its place?")
    ask(not error, f"The server says: {error} What does that ask you to change?")
    ask(booking["check_in"] == "2027-07-21", f"Booking 12 still starts on {booking['check_in']}. Which call puts a new version in its place?")
    ask(booking == {**OLD, "check_in": "2027-07-21"}, f"The date moved, but the booking is {booking} now. What else did you change?")
