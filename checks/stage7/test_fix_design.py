import re

from checks.helpers import EXERCISES, ask
from practice.server import DesignError, read_design


def design() -> dict[str, int]:
    """The learner's endpoints as `METHOD /path` -> status code, with {id} for every name in braces."""
    lines, problem = [], ""
    try:
        lines = read_design((EXERCISES / "stage7/fix_design.txt").read_text(encoding="utf-8"))
    except DesignError as e:
        problem = str(e)
    ask(not problem, problem)
    return {re.sub(r"\{\w+\}", "{id}", str(line)): line.status for line in lines}


def test_the_list_follows_the_rules_and_loses_nothing():
    found = design()
    verb = next((path for path in found if re.search(r"get|create|delete|cancel|move|update|InHue", path.partition(" ")[2])), None)
    ask(verb is None, f"{verb}: the path holds an action or a filter. Which part of a request already says what to do?")
    single = next((path for path in found if re.search(r"/(listing|booking)(/|$)", path)), None)
    ask(single is None, f"{single}: one endpoint says listing, another one listings. Which word fits a whole collection?")
    for wanted, question in {
        "GET /listings": "How does a client read all listings?",
        "GET /listings/{id}": "How does a client read one listing?",
        "POST /bookings": "How does a client make a booking? The collection gets a new member.",
        "PUT /bookings/{id}": "How does a client move a booking? A new version takes the place of the old one.",
        "DELETE /bookings/{id}": "How does a client cancel a booking, without a verb in the path?",
    }.items():
        ask(wanted in found, f"That call is not in your list yet. {question}")
    ask(len(found) == 5, f"Your list has {len(found)} endpoints, and a client needs 5. Which one can a filter in the query replace?")
    ask(found["POST /bookings"] == 201, "POST /bookings: which code says that something new exists now?")
    ask(found["DELETE /bookings/{id}"] == 204, "DELETE /bookings/{id}: which code says that it worked, and that there is nothing to show?")
