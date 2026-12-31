import json

from checks.helpers import EXERCISES, ask


RIGHT = {"listing_id": 5, "guest": "Mai", "check_in": "2027-08-01", "nights": 2}


def test_the_body_is_json_with_the_same_facts():
    lines = [line for line in (EXERCISES / "stage3/fix_json.txt").read_text().splitlines() if not line.startswith("#")]
    body, problem = None, ""
    try:
        body = json.loads("\n".join(lines))
    except ValueError as e:
        problem = f"JSON gives up near this line: {lines[e.lineno - 1].strip()[:60]} How does it differ from a line that is fine? Look at the line above it too."
    ask(not problem, problem)
    ask(isinstance(body, dict), "The body is JSON, but not an object. Which signs stand around an object?")
    for name, value in RIGHT.items():
        ask(name in body, f"The body has no {name} any more. Did you change a fact?")
        ask(body[name] == value and type(body[name]) is type(value),
            f"{name} is {json.dumps(body[name])} now. Is that the same fact as before, and the same kind of value?")
