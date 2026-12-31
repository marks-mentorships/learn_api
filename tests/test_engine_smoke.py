"""Walk the whole course with the real CLI: every solution passes, every untouched exercise fails.

It all runs in a temporary copy of the course. Postman cannot run here, so `postman()` sends what a learner sends from it.
"""

import json
import os
import shutil
import subprocess
import sys
import threading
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
        urllib.request.urlopen(urllib.request.Request(f"http://127.0.0.1:{server.port}{path}", data, headers, method=method)).close()
    server.shutdown()
    server.server_close()


def problems_of(course: Path, items: list) -> list[str]:
    problems = []
    for item in items:
        if (ROOT / item.original).read_bytes() != (ROOT / item.exercise).read_bytes():
            problems.append(f"{item.id}: exercise and original differ")
        before = verify(course, item.id)
        if "FAIL" not in before or "Exercise passed" in before:
            problems.append(f"{item.id}: the untouched exercise must fail\n{before}")
        if item.id in POSTMAN:
            postman(course, *POSTMAN[item.id])
        shutil.copyfile(course / "solutions" / Path(item.exercise).relative_to("exercises"), course / item.exercise)
        after = verify(course, item.id)
        if "Exercise passed" not in after:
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
