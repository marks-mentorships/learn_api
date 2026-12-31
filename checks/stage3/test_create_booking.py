from checks.helpers import ask, practice_api, run_script


RIGHT = {"listing_id": 5, "guest": "Mai", "check_in": "2027-08-01", "nights": 2}


def test_the_booking_is_made():
    with practice_api() as server:
        log = run_script("stage3/create_booking.sh", server)
    last = next((entry for entry in reversed(log) if entry["method"] == "POST"), log[-1])
    ask(last["method"] == "POST", f"The server got a {last['method']}. Which option of curl carries a body, and turns the call into a POST?")
    ask(last["path"] == "/bookings", f"The server got POST {last['path']}. Where do the bookings live?")
    ask(last["status"] != 415, "The server answered 415. What did curl tell it about the format of your body?")
    ask(not last["body"] or '"' in last["body"], f"This is the body that arrived: {last['body'][:70]} Who took your double quotes away?")
    ask(last["status"] == 201, f"The server says: {(last['answer'] or {}).get('error', '')} What does that ask you to change?")
    made = {name: last["answer"].get(name) for name in RIGHT}
    wrong = next((name for name in RIGHT if made[name] != RIGHT[name]), None)
    ask(wrong is None, f"The booking is made, but {wrong} is {made.get(wrong)}. What did Mai ask for?")
