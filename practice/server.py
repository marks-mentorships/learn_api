"""The practice server. It reads a list of endpoints and answers requests like a real API.

    api-learn serve                       the homestay API on http://127.0.0.1:8400
    api-learn serve my_design.txt         your own API on http://127.0.0.1:8401
    api-learn serve cleaning              the cleaning company's API on http://127.0.0.1:8402

All data lives in memory. Stop the server and start it again, and the first data is back.
"""

import json
import re
import threading
from copy import deepcopy
from dataclasses import dataclass
from datetime import date
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qsl, unquote, urlsplit

HERE = Path(__file__).resolve().parent
METHODS = ("GET", "POST", "PUT", "DELETE")
KINDS = ("text", "number", "date")
PORTS = {"homestay": 8400, "design": 8401, "cleaning": 8402}
KEYS = {"homestay": "practice-key", "design": "practice-key", "cleaning": "cleaning-key"}


class DesignError(ValueError):
    """A line in an endpoint list that the server cannot read."""


class Refusal(Exception):
    """The answer is an error: a status code and a sentence for the client."""

    def __init__(self, status: int, message: str, headers: dict | None = None):
        super().__init__(message)
        self.status, self.message, self.headers = status, message, headers or {}


@dataclass(frozen=True)
class Endpoint:
    method: str
    path: str
    status: int                                # the answer when all goes well; 500 and up always fails
    fields: tuple[tuple[str, str], ...] = ()   # the body: (("nights", "number"), ...)
    key_header: str = ""                       # the header that must hold the key

    def __str__(self) -> str:
        return f"{self.method} {self.path}"

    @property
    def collection(self) -> str:
        """The last fixed word of the path: `bookings` for /bookings/{id}."""
        return [part for part in self.path.split("/") if part and not part.startswith("{")][-1]

    @property
    def is_item(self) -> bool:
        return self.path.rstrip("/").endswith("}")

    def fit(self, path: str) -> dict | None:
        """The values behind the {names} when `path` belongs to this endpoint, else None."""
        want, got = self.path.strip("/").split("/"), path.strip("/").split("/")
        if len(want) != len(got):
            return None
        pairs = list(zip(want, got))
        if any(w != g for w, g in pairs if not w.startswith("{")):
            return None
        return {w.strip("{}"): g for w, g in pairs if w.startswith("{")}


def read_design(text: str) -> list[Endpoint]:
    """One endpoint per line: METHOD PATH STATUS, then `key` and body fields such as `nights:number`."""
    endpoints = []
    for number, line in enumerate(text.splitlines(), 1):
        parts = line.split("#")[0].split()
        if not parts:
            continue
        if len(parts) < 3:
            raise DesignError(f"Line {number} has {len(parts)} of the 3 parts: a method, a path, a status code.")
        method, path, status, *extras = parts
        if method not in METHODS:
            raise DesignError(f"Line {number} starts with {method}. Which of the four calls is it: {', '.join(METHODS)}?")
        if not path.startswith("/") or not re.search(r"/[^/{}]+", path):
            raise DesignError(f"Line {number}: the path is {path}. A path starts with / and names a thing.")
        if "?" in path:
            raise DesignError(f"Line {number}: the path holds a ?. Is a filter part of the endpoint, or of the request?")
        if not re.fullmatch(r"[2-5]\d\d", status):
            raise DesignError(f"Line {number}: {status} is not a status code. Which number means that it worked?")
        fields, key_header = [], ""
        for extra in extras:
            name, colon, kind = extra.partition(":")
            if extra.partition("=")[0] == "key":
                key_header = extra.partition("=")[2] or "Authorization"
            elif colon and name and kind in KINDS:
                fields.append((name, kind))
            else:
                raise DesignError(f"Line {number}: {extra} is not `key` or a body field like nights:number "
                                  f"(kinds: {', '.join(KINDS)}).")
        endpoints.append(Endpoint(method, path, int(status), tuple(fields), key_header))
    if not endpoints:
        raise DesignError("The list holds no endpoint yet.")
    return endpoints


def _whole_number(query: dict, name: str, default: int, top: int) -> int:
    value = query.get(name, str(default))
    if not value.isdecimal() or int(value) < 1:
        raise Refusal(400, f"{name} must be a whole number from 1.")
    return min(int(value), top)


def pick(rows: list[dict], query: dict) -> list[dict]:
    """The rows that fit the filters. A parameter that names no field is ignored, as in many real APIs."""
    for name, value in query.items():
        limit, _, field = name.partition("_")
        if limit in ("min", "max") and any(field in row for row in rows):
            if not all(isinstance(row.get(field), (int, float)) for row in rows):
                raise Refusal(400, f"{name}: {field} does not hold a number, so min_ and max_ do not work with it.")
            if not value.isdecimal():
                raise Refusal(400, f"{name} must be a number.")
            rows = [row for row in rows if (row[field] >= int(value) if limit == "min" else row[field] <= int(value))]
        elif any(name in row for row in rows):
            rows = [row for row in rows if str(row.get(name)).lower() == value.lower()]
    return rows


def pretty(body) -> str:
    """JSON that fits in a terminal: a list inside the answer gets one line per row."""
    parts = []
    for name, value in body.items():
        shown = json.dumps(value, ensure_ascii=False)
        if isinstance(value, list) and value:
            shown = "[\n" + ",\n".join("  " + json.dumps(row, ensure_ascii=False) for row in value) + "\n]"
        parts.append(f"{json.dumps(name)}: {shown}")
    return "{" + ", ".join(parts) + "}"


def _visible(text: str) -> str:
    """Control characters written out: any web page can send a body here, and it must not steer the terminal."""
    return "".join(c if c.isprintable() or c in "\n\t" else repr(c)[1:-1] for c in text)


class ApiServer(ThreadingHTTPServer):
    """Serves `design`. `log` holds every request with its answer, and `log_file` gets the same as JSON lines."""

    daemon_threads = True

    def __init__(self, design: list[Endpoint], *, name: str = "homestay", port: int = 0, key: str = "",
                 log_file: Path | None = None, show: bool = False):
        super().__init__(("127.0.0.1", port), Handler)
        self.design, self.name, self.key, self.show = design, name, key or KEYS[name], show
        self.port = self.server_address[1]
        self.tables = deepcopy(json.loads((HERE / "data.json").read_text(encoding="utf-8")))
        self.log: list[dict] = []
        self.log_file = log_file
        self.lock = threading.Lock()
        if log_file:
            log_file.parent.mkdir(parents=True, exist_ok=True)
            log_file.write_text("", encoding="utf-8")

    def answer(self, method: str, path: str, query: dict, headers, raw: str) -> tuple[int, dict | None, dict]:
        """The status code, the body and the extra headers for one request."""
        if path == "/":
            return 200, {"api": self.name, "endpoints": [str(e) for e in self.design]}, {}
        here = [(e, values) for e in self.design if (values := e.fit(path)) is not None]
        if not here:
            raise Refusal(404, f"There is nothing at {path}.")
        found = [(e, values) for e, values in here if e.method == method]
        if not found:
            allowed = ", ".join(e.method for e, _ in here)
            raise Refusal(405, f"{path} does not take {method}. It takes {allowed}.", {"Allow": allowed})
        endpoint, values = found[0]
        if endpoint.key_header:
            self._check_key(endpoint.key_header, headers)
        if endpoint.status >= 500:
            raise Refusal(endpoint.status, "Something broke inside the server.")

        table = self.tables.setdefault(endpoint.collection, [])
        item_id = values.popitem()[1] if endpoint.is_item else None
        inside = {name: int(value) if value.isdecimal() else value for name, value in values.items()}
        rows = [row for row in table if all(row.get(name) == value for name, value in inside.items())]
        if method == "POST":
            new = {"id": max((row["id"] for row in table), default=0) + 1, **inside, **self._read_body(endpoint, headers, raw)}
            table.append(new)
            return endpoint.status, new, {"Location": f"{path.rstrip('/')}/{new['id']}"}
        if not endpoint.is_item:
            rows = pick(rows, query)
            page, size = _whole_number(query, "page", 1, 10**6), _whole_number(query, "per_page", 20, 50)
            return endpoint.status, {"data": rows[(page - 1) * size: page * size], "total": len(rows), "page": page,
                                     "next_page": page + 1 if page * size < len(rows) else None}, {}
        row = next((row for row in rows if str(row["id"]) == item_id), None)
        if row is None:
            raise Refusal(404, f"There is no {item_id} in {endpoint.collection}.")
        if method == "PUT":
            new = {"id": row["id"], **inside, **self._read_body(endpoint, headers, raw)}
            table[table.index(row)] = row = new
        elif method == "DELETE":
            table.remove(row)
        return endpoint.status, row, {}

    def _check_key(self, header: str, headers) -> None:
        bearer = header == "Authorization"
        sent = headers.get(header, "")
        if bearer:
            scheme, _, sent = sent.partition(" ")
            sent = sent if scheme.lower() == "bearer" else ""
        if sent != self.key:
            raise Refusal(401, f"I do not know who you are. Send your key in the {header} header.",
                          {"WWW-Authenticate": "Bearer"} if bearer else {})

    def _read_body(self, endpoint: Endpoint, headers, raw: str) -> dict:
        if not raw.strip():
            raise Refusal(400, "This call needs a body, and yours is empty.")
        kind = headers.get("Content-Type", "nothing").split(";")[0].strip()
        if kind.lower() != "application/json":
            raise Refusal(415, f"The body must be JSON. Your Content-Type header says {kind}.")
        try:
            body = json.loads(raw)
        except ValueError as e:
            raise Refusal(400, f"The body is not valid JSON. Look at line {e.lineno} of the body, near character {e.colno}.") from None
        if not isinstance(body, dict):
            raise Refusal(400, "The body must be one JSON object, from { to }.")
        missing = [name for name, _ in endpoint.fields if name not in body]
        if missing:
            raise Refusal(400, f"Missing in the body: {', '.join(missing)}.")
        for name, wanted in endpoint.fields:
            self._check_field(name, wanted, body[name])
        return {name: value for name, value in body.items() if name != "id"}  # the server hands out the ids

    def _check_field(self, name: str, wanted: str, value) -> None:
        sent = json.dumps(value, ensure_ascii=False)
        if wanted == "number" and (isinstance(value, bool) or not isinstance(value, (int, float))):
            raise Refusal(400, f"{name} must be a number. You sent {sent}.")
        if wanted != "number" and (not isinstance(value, str) or not value.strip()):
            raise Refusal(400, f"{name} must be text. You sent {sent}.")
        if wanted == "date" and not _is_date(value):
            raise Refusal(400, f"{name} must be a date like 2027-07-14. You sent {sent}.")
        known = self.tables.get(name.removesuffix("_id") + "s") if name.endswith("_id") else None
        if known and value not in [row["id"] for row in known]:
            raise Refusal(400, f"{name}: there is no {value} in {name.removesuffix('_id')}s.")


def _is_date(value: str) -> bool:
    try:
        return bool(re.fullmatch(r"\d{4}-\d\d-\d\d", value) and date.fromisoformat(value))
    except ValueError:
        return False


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def version_string(self) -> str:  # the Server header, the same on every machine
        return "practice-api"

    def log_message(self, *args) -> None:  # respond() prints its own line
        pass

    def respond(self) -> None:
        server: ApiServer = self.server
        url = urlsplit(self.path)
        length = self.headers.get("Content-Length", "")
        raw = self.rfile.read(int(length) if length.isdecimal() else 0).decode("utf-8", "replace")
        path, query = unquote(url.path), dict(parse_qsl(url.query, keep_blank_values=True))
        with server.lock:
            try:
                status, body, headers = server.answer("GET" if self.command == "HEAD" else self.command,
                                                      path, query, self.headers, raw)
            except Refusal as e:
                status, body, headers = e.status, {"error": e.message}, e.headers
            if status == 204:
                body = None
            entry = {"method": self.command, "path": path, "query": query, "headers": dict(self.headers),
                     "body": raw, "status": status, "answer": body}
            server.log.append(entry)
            if server.log_file:
                with server.log_file.open("a", encoding="utf-8") as f:
                    f.write(json.dumps(entry, ensure_ascii=False) + "\n")
            if server.show:
                print(_visible(f"{self.command} {self.path}  ->  {status}" + (f"\n    body: {raw}" if raw else "")), flush=True)
        payload = b"" if body is None else (pretty(body) + "\n").encode()
        self.send_response(status)
        for name, value in headers.items():
            self.send_header(name, value)
        if body is not None:
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(payload)

    do_GET = do_POST = do_PUT = do_DELETE = do_PATCH = do_HEAD = do_OPTIONS = respond

    def __getattr__(self, name: str):  # any other word, such as `put` in small letters
        if name.startswith("do_"):
            return self.respond
        raise AttributeError(name)


def make_server(source: str = "homestay", **options) -> ApiServer:
    """A server for a built-in API (`homestay`, `cleaning`) or for the endpoint list in a file."""
    name = source if source in ("homestay", "cleaning") else "design"
    path = HERE / f"{source}.txt" if name != "design" else Path(source)
    return ApiServer(read_design(path.read_text(encoding="utf-8")), name=name, **options)
