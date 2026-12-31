"""Walk the whole course with the real CLI: every solution passes, every untouched exercise fails, and so do typical mistakes.

It all runs in a temporary copy of the course. Postman cannot run here, so `postman()` sends what a learner sends from it.
"""

import contextlib
import json
import os
import shutil
import subprocess
import sys
import threading
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from learn_engine import Course

from practice.server import make_server

ROOT = Path(__file__).resolve().parent.parent
POSTMAN = {
    "postman_get": ("homestay", [("GET", "/listings?city=Hue&max_price=800000", None)]),
    "postman_post": ("homestay", [("POST", "/bookings", {"listing_id": 9, "guest": "Lan", "check_in": "2027-09-03", "nights": 5})]),
    "final_postman": ("cleaning", [("POST", "/v1/orders", {"cleaner_id": 3, "listing_id": 9, "day": "2027-07-20", "hours": 2}),
                                   ("DELETE", "/v1/orders/1", None)]),
}

API = "http://127.0.0.1:8400"
JSON = '-H "Content-Type: application/json" -d'
REVIEWS = """GET /reviews 200\nGET /reviews/{id} 200\nPOST /reviews 201 key listing_id:number stars:number text:text
PUT /reviews/{id} 204 key listing_id:number stars:number text:text\nDELETE /reviews/{id} 204 key"""
REPAIRED = "GET /listings 200\nGET /listings/{id} 200\nPOST /bookings 201 key\nPUT /bookings/{id} 200 key\nDELETE /bookings/{id} 204"
PICKUPS = """GET /pickups 200 key\nGET /pickups/{id} 200 key\nPOST /pickups 201 booking_code:text flight:text day:text people:number
PUT /pickups/{id} 200 key booking_code:text flight:text day:text people:number\nDELETE /pickups/{id} 204 key"""
PASSED = "Exercise passed"
# Typical wrong answers with words from the question that the learner gets back, and right answers in an unusual form (PASSED).
# A list holds calls from Postman.
ANSWERS = {
    "predict_status": [("1 -> 200 OK\n2 -> 404 Not Found\n3 -> 404\n4 -> 400 Bad Request\n5 -> 401\n6 -> 500", PASSED)],
    "first_request": [(f"curl {API}/listings", "What came after /listings"), ("curl http://127.0.0.1:8000/listings/7", "You asked 127.0.0.1:8000")],
    "filter_listings": [(f"curl {API}/listings?city=Da%20Nang&max_price=1000000", "What does & mean"),
                        (f"curl '{API}/listings?city=Da%20Nang&max_price=1,000,000'", "max_price must be a number"),
                        (f"curl '{API}/listings?city=Da%20Nang&price=1000000'", "the guest says 'at most'"),
                        (f"curl '{API}/listings?town=Da%20Nang'", "knows no such filter")],
    "every_booking": [(f"curl {API}/bookings", "You have 20 of 57"), (f"curl {API}/bookings\ncurl '{API}/bookings?page=2'", "You have 40 of 57")],
    "send_key": [(f"curl {API}/payouts", "Which option of curl adds a header"),
                 (f"curl -H 'Authorization: Bearer $HOMESTAY_KEY' {API}/payouts", "Which quotes"),
                 (f'# export HOMESTAY_KEY=practice-key\ncurl -H "Authorization: Bearer $HOMESTAY_KEY" {API}/payouts', "Who can read it"),
                 (f'curl -H "authorization: bearer $HOMESTAY_KEY" {API}/payouts', PASSED)],
    "create_booking": [(f"""curl -d '{{"listing_id": 5}}' {API}/bookings""", "answered 415"), (f"curl {API}/bookings", "The server got a GET"),
                       (f"""curl {JSON} "{{"listing_id": 5, "guest": "Mai", "check_in": "2027-08-01", "nights": 2}}" {API}/bookings""", "Who took your double quotes away"),
                       (f"""curl {JSON} '{{"listing_id": 5, "guest": "Mai", "check_in": "2027-08-01", "nights": 2}}' {API}/bookings\ncurl {API}/bookings/58""", PASSED)],
    "which_endpoint": [("1 -> /listings/{id}\n2 -> 2\n3 -> 3\n4 -> 4\n5 -> 5\n6 -> 6", "Which word makes the difference"),
                       ("1 -> GET /listings/{id} 200\n2 -> GET /listings\n3 -> GET /bookings/{id}.\n4 -> none\n5 -> POST /bookings 201\n6 -> none", PASSED)],
    "postman_get": [([("GET", "/listings?city=Hue", None)], "Which of the two filters is missing")],
    "postman_post": [([("POST", "/bookings", {"listing_id": 9, "guest": "Lan", "check_in": "3 September", "nights": 5})], "check_in must be a date")],
    "match_calls": [("1 -> GET /bookings/{id}\n2 -> 2\n3 -> 3\n4 -> 4\n5 -> 5", "What does this sentence put there"),
                    ("1 -> GET /booking/12\n2 -> POST /bookings\n3 -> PUT /bookings/12\n4 -> DELETE /bookings/12\n5 -> GET /listings", "write such a method and such a path"),
                    (f"1 -> GET {API}/bookings/12\n2 -> POST /bookings\n3 -> PUT /bookings/12\n4 -> DELETE /bookings/12\n5 -> GET /listings?city=Hue", PASSED)],
    "send_it_twice": [("1 -> 0\n2 -> 2\n3 -> 0\n4 -> 1\n5 -> 404", "Count from the start")],
    "move_booking": [(f"""curl -X PUT {JSON} '{{"check_in": "2027-07-21"}}' {API}/bookings/12""", "Does PUT repair the old booking"),
                     (f"""curl {JSON} '{{"listing_id": 3, "guest": "Hoa", "check_in": "2027-07-21", "nights": 3}}' {API}/bookings""", "one booking more"),
                     (f"curl -X DELETE {API}/bookings/12", "Booking 12 is gone"), (f"curl -X put {API}/bookings/12", "it knows no such word")],
    "fix_design": [(REPAIRED, "Which word in your list stops a stranger"), (f"{REPAIRED} key\nGET /bookings 200 key", "did nobody ask for it"),
                   (REPAIRED.replace("PUT /bookings/{id} 200", "PUT /bookings/{id} 204") + " key", PASSED), ("GET /listings 200\nPOST /bookings/{id}/cancel 200", "the path holds an action"), ("GET /listings?city=Hue 200", "the path holds a ?")],
    "reviews_api": [("POST /reviews 201", "How does a client read a single one"),
                    ("POST /reviews 201 listing_id:number stars:text text:text", "stars must be text. You sent 5."),
                    ("GET /reviews 200\nGET /reviews/{id} 200\nPOST /reviews 201", "How does your list say which fields"),
                    (f"{REVIEWS}\nGET /listings/{{id}}/reviews 200", "did nobody ask for it"), (REVIEWS, PASSED)],
    "final_design": [(PICKUPS, "Which kind of value should that field have")],
    "final_postman": [([("POST", "/v1/orders", {"cleaner_id": 3, "listing_id": 9, "day": "2027-07-20", "hours": 2}), ("DELETE", "/v1/orders/2", None)],
                       "You deleted /v1/orders/2")],
}


def verify(course: Path, item_id: str) -> str:
    state = course / "states" / item_id  # its own progress.txt, so that exercises can be checked side by side
    state.mkdir(parents=True, exist_ok=True)
    (state / "progress.txt").write_text(f"{item_id}\n", encoding="utf-8")
    env = {**os.environ, "PYTHONPATH": str(course), "PYTHONDONTWRITEBYTECODE": "1", "COLUMNS": "200", "STATE_DIR": str(state)}
    env.pop("COURSE_ROOT", None)
    done = subprocess.run([sys.executable, "-m", "cli.main", "verify"], cwd=course, env=env,
                          capture_output=True, text=True, timeout=600)
    assert done.returncode == 0, done.stdout + done.stderr
    return done.stdout


def postman(course: Path, api: str, calls: list) -> None:
    server = make_server(api, log_file=course / "workspace" / f"{api}.jsonl")
    threading.Thread(target=server.serve_forever, daemon=True).start()
    for method, path, body in calls:
        headers = {"User-Agent": "PostmanRuntime/7.39.1", "X-Api-Key": server.key, "Content-Type": "application/json"}
        data = json.dumps(body).encode() if body else None
        with contextlib.suppress(urllib.error.HTTPError):
            urllib.request.urlopen(urllib.request.Request(f"http://127.0.0.1:{server.port}{path}", data, headers, method=method)).close()
    server.shutdown()
    server.server_close()


def problems_of(course: Path, items: list) -> list[str]:
    problems = []
    for item in items:
        if (ROOT / item.original).read_bytes() != (ROOT / item.exercise).read_bytes():
            problems.append(f"{item.id}: exercise and original differ")
        before = verify(course, item.id)
        if "FAIL" not in before or PASSED in before:
            problems.append(f"{item.id}: the untouched exercise must fail\n{before}")
        for given, words in ANSWERS.get(item.id, []):
            if isinstance(given, str):
                (course / item.exercise).write_text(given + "\n", encoding="utf-8")
            else:
                postman(course, POSTMAN[item.id][0], given)
            answer = verify(course, item.id)
            if words not in answer or (PASSED in answer) != (words == PASSED):
                problems.append(f"{item.id}: expected '{words}' for this answer:\n{given}\n{answer}")
        if item.id in POSTMAN:
            postman(course, *POSTMAN[item.id])
        shutil.copyfile(course / "solutions" / Path(item.exercise).relative_to("exercises"), course / item.exercise)
        after = verify(course, item.id)
        if PASSED not in after:
            problems.append(f"{item.id}: the solution must pass\n{after}")
    return problems


def test_every_exercise(tmp_path):
    course = tmp_path / "course"
    shutil.copytree(ROOT, course, ignore=shutil.ignore_patterns(".git", ".venv", "__pycache__", "progress.txt",
                                                                "workspace", "node_modules"))
    exercises = [i for i in Course(ROOT, name="smoke").items if i.type == "exercise"]
    assert len(exercises) == 24
    # The Postman exercises share the request logs in workspace/, so they run one after the other.
    jobs = [[i for i in exercises if i.id in POSTMAN], *([i] for i in exercises if i.id not in POSTMAN)]
    with ThreadPoolExecutor(max_workers=min(6, os.cpu_count() or 1)) as pool:
        problems = [problem for found in pool.map(lambda items: problems_of(course, items), jobs) for problem in found]
    assert not problems, "\n".join(problems)
