"""The outputs in the lessons are real: a `text` block holds what the `bash` block before it prints.

    uv run pytest tests/test_lessons.py                        compare every block with a fresh server
    uv run python -m tests.test_lessons lessons/stage1/x.md    run the commands and write the blocks

A block without a language is not compared: the server's own window, or an output that differs per computer.
"""

import os
import re
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

import pytest

from practice.server import PORTS, make_server

ROOT = Path(__file__).resolve().parent.parent
LESSONS = sorted((ROOT / "lessons").rglob("*.md"))
FENCE = re.compile(r"^```(\w*)\n(.*?)^```$", re.M | re.S)
NOISE = re.compile(r"^(?:\* .*|\*|Note: .*|[{}] \[\d+ bytes data\])\n", re.M)  # curl's own notes


def run_commands(blocks: list[str]) -> list[str]:
    """What each block prints. All blocks share one set of fresh servers, so a booking made in one shows up in the next."""
    with tempfile.TemporaryDirectory() as folder:
        home = Path(folder)
        (home / "practice").symlink_to(ROOT / "practice")
        (home / "my_list.txt").write_text("GET /bookings 200\n", encoding="utf-8")
        sources = {"homestay": "homestay", "design": str(home / "my_list.txt"), "cleaning": "cleaning"}
        servers = {name: make_server(source, log_file=home / f"workspace/{name}.jsonl") for name, source in sources.items()}
        for server in servers.values():
            threading.Thread(target=server.serve_forever, kwargs={"poll_interval": 0.02}, daemon=True).start()
        routes = [f'connect-to = "127.0.0.1:{PORTS[name]}:127.0.0.1:{server.port}"' for name, server in servers.items()]
        (home / ".curlrc").write_text("\n".join([*routes, "silent", "show-error", "max-time = 10"]), encoding="utf-8")
        exports, printed = [], []
        for block in blocks:
            exports += re.findall(r"^export .*$", block, re.M)
            done = subprocess.run(["bash", "-c", "\n".join([*exports, block])], cwd=home, text=True, timeout=30, stdin=subprocess.DEVNULL,
                                  stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env={**os.environ, "CURL_HOME": folder, "NO_PROXY": "*"})
            printed.append(NOISE.sub("", done.stdout.replace("\r", "")))
        for server in servers.values():
            server.shutdown()
            server.server_close()
    return printed


def pairs(text: str) -> list[tuple[str, re.Match | None]]:
    """Every bash block that a learner runs in the third tab, with the text block that shows its output."""
    found, fences = [], list(FENCE.finditer(text))
    for fence, following in zip(fences, [*fences[1:], None]):
        if fence[1] == "bash" and not re.search(r"^(api-learn|cd|source)\b", fence[2], re.M):
            found.append((fence[2], following if following and following[1] == "text" else None))
    return found


def same_everywhere(output: str) -> str:
    return re.sub(r"curl/[\d.]+", "curl/VERSION", re.sub(r"Date: .*", "Date: today", output)).strip()


@pytest.mark.parametrize("lesson", LESSONS, ids=lambda path: path.stem)
def test_the_outputs_are_real(lesson):
    found = pairs(lesson.read_text(encoding="utf-8"))
    for (command, shown), printed in zip(found, run_commands([command for command, _ in found])):
        assert shown is None or same_everywhere(shown[2]) == same_everywhere(printed), f"{lesson.name}: {command}"


@pytest.mark.parametrize("lesson", LESSONS, ids=lambda path: path.stem)
def test_the_page_is_built(lesson):
    from build_lessons import render

    text = lesson.read_text(encoding="utf-8")
    fold = '<details markdown="1">\n<summary>Compare</summary>\n\n'
    assert text.count("<details") == text.count(fold) == text.count("\n\n</details>\n"), "A fold-out is not written as in CLAUDE.md"
    assert lesson.with_suffix(".html").read_text(encoding="utf-8") == render(lesson), f"Run: uv run python build_lessons.py {lesson}"


if __name__ == "__main__":
    for path in map(Path, sys.argv[1:]):
        text = path.read_text(encoding="utf-8")
        found = pairs(text)
        outputs = run_commands([command for command, _ in found])
        for (_, shown), printed in reversed(list(zip(found, outputs))):
            if shown:
                text = text[:shown.start(2)] + printed.strip("\n") + "\n" + text[shown.end(2):]
        path.write_text(text, encoding="utf-8")
        print(f"wrote the outputs of {path}")
