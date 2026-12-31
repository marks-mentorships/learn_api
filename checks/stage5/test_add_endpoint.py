from checks.helpers import EXERCISES, ask, call, practice_api


DESIGN = str(EXERCISES / "stage5/add_endpoint.txt")


def test_the_old_endpoints_still_answer():
    with practice_api(DESIGN) as server:
        ask(call(server, "GET", "/listings/3")[0] == 200, "GET /listings/3 stopped working. Which line of the list did it need?")


def test_all_cities_come_back():
    with practice_api(DESIGN) as server:
        status, body = call(server, "GET", "/cities")
    ask(status != 404, "GET /cities still answers 404. The data is there. What does the list not have?")
    ask(status == 200 and body.get("total") == 5, f"GET /cities answers {status}. Which code means that a reading call worked?")


def test_one_city_comes_back():
    with practice_api(DESIGN) as server:
        status, body = call(server, "GET", "/cities/4")
    ask(status == 200 and body.get("name") == "Hue", f"GET /cities/4 answers {status}. How does the list write one single listing?")
