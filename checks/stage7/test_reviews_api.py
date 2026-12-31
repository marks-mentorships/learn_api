from checks.helpers import EXERCISES, a_collection_works, ask, call, practice_api

DESIGN = str(EXERCISES / "stage7/reviews_api.txt")
FIRST = {"listing_id": 3, "stars": 5, "text": "Quiet and clean."}


def test_guests_write_reviews_and_everybody_reads_them():
    a_collection_works(DESIGN, "/reviews", FIRST, change={"stars": 2}, wrong={"stars": "three"}, open_to_all={"GET"})
    with practice_api(DESIGN) as server:
        call(server, "POST", "/reviews", FIRST, key=server.key)
        call(server, "POST", "/reviews", {**FIRST, "listing_id": 4}, key=server.key)
        ask(call(server, "GET", "/reviews?listing_id=3")[1].get("total") == 1, "Reviews of one listing do not come back. Does the path name the collection only?")
        ask(len(server.design) == 5, f"Your list has {len(server.design)} endpoints. Which one can a filter in the query replace?")
