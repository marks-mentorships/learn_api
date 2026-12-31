"""What the checks share: a practice server on a free port, running a learner's script against it, reading answer files.

A check never uses the ports 8400 to 8402. Those belong to the learner's own servers.
Every check is one test that stops at the first problem, so the learner gets one question at a time.
"""

import json
import os
import re
import subprocess
import tempfile
import threading
import urllib.error
import urllib.request
from contextlib import contextmanager
from pathlib import Path

import pytest

from practice.server import DesignError, make_server

ROOT = Path(__file__).resolve().parent.parent
EXERCISES = ROOT / "exercises"
DOUBTS = {"", "?", "...", "____"}


def ask(ok, question: str) -> None:
    """Fail with `question` unless `ok`. The engine shows the first line, up to 200 characters."""
    if not ok:
        pytest.fail(question)


# --- Answer files: one `question -> answer` per line ---

def answers(name: str) -> dict[str, str]:
    """The lines of exercises/<name> as question -> answer, without comment lines. Fails on an empty answer."""
    found = {}
    for line in (EXERCISES / name).read_text(encoding="utf-8").splitlines():
        if line.lstrip().startswith("#") or "->" not in line:
            continue
        question, _, answer = line.rpartition("->")
        found[" ".join(question.split())] = answer.strip().strip("`'\"").strip()
    empty = [question for question, answer in found.items() if answer in DOUBTS - {"?"}]
    ask(found, "The file has no line with an arrow (->) any more. Press x to get the lines back.")
    ask(not empty, f"No answer yet for: {empty[0] if empty else ''}. What is your best guess?")
    return found


def one_by_one(found: dict[str, str], rules: list[tuple[set[str] | str, str]]) -> None:
    """Compare the answers in order. Stop at the first wrong one and ask its narrower question."""
    ask(len(found) == len(rules), f"The file needs {len(rules)} lines with an arrow. Press x to get them back.")
    for (question, given), (right, narrower) in zip(found.items(), rules):
        options = {right.lower()} if isinstance(right, str) else {option.lower() for option in right}
        given = re.sub(r"^(\d{3}) (?!or\b)\D*$", r"\1", given)
        ask(given.lower() in options, f"Your line: {question[:70]} -> {given[:40]}. {narrower}")


# --- Servers ---

@contextmanager
def practice_api(source: str = "homestay", **options):
    """A fresh practice server on a free port."""
    try:
        server = make_server(source, **options)
    except DesignError as e:
        server = None
        problem = str(e)
    if server is None:
        pytest.fail(problem)
    threading.Thread(target=server.serve_forever, kwargs={"poll_interval": 0.02}, daemon=True).start()
    try:
        yield server
    finally:
        server.shutdown()
        server.server_close()


def call(server, method: str, path: str, body: dict | None = None, key: str = "") -> tuple[int, dict | None]:
    """Send one request, as a client of the learner's own API. Returns the status code and the body."""
    headers = {"Content-Type": "application/json"} if body is not None else {}
    if key:
        headers["Authorization"] = f"Bearer {key}"
    request = urllib.request.Request(f"http://127.0.0.1:{server.port}{path}", method=method, headers=headers,
                                     data=None if body is None else json.dumps(body).encode())
    try:
        with urllib.request.build_opener(urllib.request.ProxyHandler({})).open(request, timeout=10) as answer:
            status, raw = answer.status, answer.read()
    except urllib.error.HTTPError as e:
        status, raw = e.code, e.read()
    return status, json.loads(raw) if raw.strip() else None


def a_collection_works(design: str, path: str, first: dict, change: dict, wrong: list[dict], open_to_all: set[str]) -> None:
    """A client with a key can write, read, replace and delete one item, and a wrong body is refused.

    Without a key, only the methods in `open_to_all` work. A key where none is needed does no harm, so that comes last.
    """
    with practice_api(design) as server:
        def send(method: str, to: str, body: dict | None = None):
            return call(server, method, to, body, key=server.key)

        status, made = send("POST", path, first)
        ask(status not in (404, 405), f"A client sends POST {path}, and your API answers {status}. How does something new get into a collection?")
        ask(status != 400, f"A client sends a good body to POST {path}. Your API says: {(made or {}).get('error')} Which word in your list asks for that?")
        ask(status == 201, f"POST {path} answers {status}. Which code says that something new exists now?")
        one = f"{path}/{made['id']}"
        status, body = send("GET", one)
        ask(status == 200 and body["id"] == made["id"], f"GET {one} answers {status}. How does a client read a single one?")
        for name in first:
            status, _ = send("POST", path, {k: v for k, v in first.items() if k != name})
            ask(status == 400, f"A client forgets {name}, and your API answers {status}. How does your list say which fields the body needs?")
        for bad in wrong:
            status, _ = send("POST", path, {**first, **bad})
            ask(status == 400, f"A client sends {json.dumps(bad)[1:-1]}, and your API takes it. Which kind of value should that field have?")
        status, _ = send("PUT", one, {**first, **change})
        ask(status not in (404, 405), f"PUT {one} answers {status}. How does a new version take the place of the old one?")
        ask(status in (200, 204), f"PUT {one} answers {status}. Which code says that the new version is in place?")
        status, _ = send("PUT", one, change)
        ask(status == 400, f"A client sends PUT with one field, and your API answers {status}. Does PUT need less than POST?")
        status, body = send("GET", path)
        ask(status == 200 and "total" in body, f"GET {path} answers {status}. How does a client read all of them?")
        for method, to in (("GET", path), ("GET", one), ("POST", path), ("PUT", one), ("DELETE", one)):
            status, _ = call(server, method, to, first if method in ("POST", "PUT") else None)
            ask(method not in open_to_all or status != 401, f"Somebody without a key sends {method} {to}, and gets a 401. Who may do that?")
            ask(method in open_to_all or status in (401, 404, 405), f"Somebody without a key sends {method} {to}, and it works ({status}). Who may do that?")
        extra = next((str(e) for e in server.design if not re.fullmatch(rf"(GET|POST) {path}|(GET|PUT|DELETE) {path}/\{{\w+\}}", str(e))), None)
        ask(extra is None, f"{extra}: can a filter on another line do this, or did nobody ask for it?")
        status, _ = send("DELETE", one)
        ask(status == 204, f"DELETE {one} answers {status}. Which code says that it worked, and that there is nothing to show?")


def seen_by(name: str) -> list[dict]:
    """The requests that the learner's own server `name` got from a program with buttons, so not from curl."""
    path = ROOT / "workspace" / f"{name}.jsonl"
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    start = "api-learn serve" + ("" if name == "homestay" else f" {name}")
    ask(lines, f"The server has seen no request since it started. Does it run in its own tab? {start}")
    log = [entry for entry in map(json.loads, lines) if not entry["headers"].get("User-Agent", "").startswith("curl")]
    ask(log, "The server only got requests from curl. Which program should send this one?")
    return log


# --- Scripts with curl ---

def run_script(name: str, server, address: str = "127.0.0.1:8400", **env) -> list[dict]:
    """Run exercises/<name> with bash and return the requests that `server` got.

    A .curlrc sends every curl call to `server`, whatever address the script holds, so the file runs unchanged
    and nothing can leave this computer. The Host header still shows the address the learner typed.
    """
    path = EXERCISES / name
    commands = [line for line in path.read_text(encoding="utf-8").splitlines() if line.strip() and not line.lstrip().startswith("#")]
    ask(commands, "The file has no command yet. Which program sends a request from the terminal?")
    with tempfile.TemporaryDirectory() as home:
        (Path(home) / ".curlrc").write_text(f'connect-to = "::127.0.0.1:{server.port}"\nmax-time = 10\n', encoding="utf-8")
        try:
            done = subprocess.run(["bash", str(path)], cwd=ROOT, capture_output=True, text=True, errors="replace", timeout=30,
                                  stdin=subprocess.DEVNULL, env={**os.environ, "CURL_HOME": home, "NO_PROXY": "*", **env})
        except subprocess.TimeoutExpired:
            done = None
    ask(done, "The script did not end within 30 seconds. Which command in it keeps waiting?")
    if not server.log:
        words = (re.findall(r"^(?:curl: .*|.*(?:not found|syntax error|unexpected).*)$", done.stderr, re.M) or [""])[-1]
        pytest.fail(f"No request reached the server. The terminal says: {words[:90]} Which part of the command does it mean?"
                    if words else "No request reached the server. What does curl need after its own name?")
    small = next((e["method"] for e in server.log if not e["method"].isupper()), None)
    ask(small is None, f"The server got the method {small}, and it knows no such word. How does the lesson write it?")
    hosts = {address, address.replace("127.0.0.1", "localhost")}
    lost = next((e["headers"].get("Host", "") for e in server.log if e["headers"].get("Host", "") not in hosts), None)
    ask(lost is None, f"You asked {lost}. Which address does the window of the server show?")
    return server.log
