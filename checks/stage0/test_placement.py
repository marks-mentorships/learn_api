import re

from checks.helpers import answers, ask


START = [
    ("status codes", r"404( not found)?", "Press n: the next lesson is your start."),
    ("the address", r"\??city=hue", "Start here: api-learn --go address_parts"),
    ("headers and keys", r"(in )?(an? |the )?(authorization |auth )?headers?", "Start here: api-learn --go headers_and_keys"),
    ("the body", r"(b\)? ?)?\{\"nights\": 3\}|b\)?", "Start here: api-learn --go json_body"),
    ("the four calls", r"delete,? (https?://[^/ ]+)?/bookings/12", "Start here: api-learn --go server_and_endpoints"),
]


def test_every_question_has_an_answer():
    found = list(answers("stage0/placement.txt").values())
    ask(len(found) == 5, "The file needs its five lines with an arrow. Press x to get them back.")
    known = [bool(re.fullmatch(right, " ".join(given.lower().split()))) for given, (_, right, _) in zip(found, START)]
    for (skill, _, _), knows in zip(START, known):
        print(f"OUTPUT: {skill}: {'you know this' if knows else 'not yet'}")
    if all(known):
        print("OUTPUT: You know the basics. Try the final: api-learn --go final_use. The skill map shows where to go back.")
    else:
        print(f"OUTPUT: {START[known.index(False)][2]}")
