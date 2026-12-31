import re

from checks.helpers import EXERCISES, ask
from practice.server import DesignError, read_design


def design() -> dict:
    """The learner's endpoints as `METHOD /path` -> endpoint, with {id} for every name in braces."""
    lines, problem = [], ""
    try:
        lines = read_design((EXERCISES / "stage7/fix_design.txt").read_text(encoding="utf-8"))
    except DesignError as e:
        problem = str(e)
    ask(not problem, problem)
    return {re.sub(r"\{\w+\}", "{id}", str(line)): line for line in lines}


def test_the_list_follows_the_rules_and_loses_nothing():
    found = design()
    verb = next((path for path in found if re.search(r"get|create|delete|cancel|move|update|InHue", path.partition(" ")[2])), None)
    ask(verb is None, f"{verb}: the path holds an action or a filter. Which part of a request already says what to do?")
    single = next((path for path in found if re.search(r"/(listing|booking)(/|$)", path)), None)
    ask(single is None, f"{single}: one endpoint says listing, another one listings. Which word fits a whole collection?")
    wanted = {
        "GET /listings": "How does a client read all listings?",
        "GET /listings/{id}": "How does a client read one listing?",
        "POST /bookings": "How does a client make a booking? The collection gets a new member.",
        "PUT /bookings/{id}": "How does a client move a booking? A new version takes the place of the old one.",
        "DELETE /bookings/{id}": "How does a client cancel a booking, without a verb in the path?",
    }
    for line, question in wanted.items():
        ask(line in found, f"That call is not in your list yet. {question}")
    extra = next((line for line in found if line not in wanted), None)
    ask(extra is None, f"{extra}: can a filter on another line do this, or did nobody ask for it?")
    ask(found["POST /bookings"].status == 201, "POST /bookings: which code says that something new exists now?")
    ask(found["DELETE /bookings/{id}"].status == 204, "DELETE /bookings/{id}: which code says that it worked, and that there is nothing to show?")
    codes = {"GET /listings": {200}, "GET /listings/{id}": {200}, "PUT /bookings/{id}": {200, 204}}
    other = next((line for line in codes if found[line].status not in codes[line]), None)
    ask(other is None, f"{other}: which code says that it worked?")
    open_line = next((line for line in found if "/bookings" in line and not found[line].key_header), None)
    ask(open_line is None, f"{open_line}: anybody can send this, for every booking. Which word in your list stops a stranger?")
