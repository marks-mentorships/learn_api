from checks.helpers import ask, practice_api, run_script


def test_the_server_answers_with_listing_7():
    with practice_api() as server:
        log = run_script("stage0/first_request.sh", server)
    paths = [entry["path"] for entry in log]
    ask("/listings" not in paths or "/listings/7" in paths,
        "You asked for all the listings. What stood behind /listings when the lesson asked for one of them?")
    ask("/listings/7" in paths, f"The server got {paths[0]}. Compare it with /listings/3. What is different besides the number?")
    ask(any(entry["status"] == 200 for entry in log if entry["path"] == "/listings/7"),
        "The address is right, but the answer is an error. Does your command hold more than curl and the address?")
