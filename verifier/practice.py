"""PracticeVerifier: run the exercise's pytest file, and say when the pass raises the skill map.

The engine's own `local` verifier first wants valid Python. The exercises here are shell and text files.
"""

import os
import subprocess
from pathlib import Path

from learn_engine import BaseVerifier, TestResult, VerifyResult, find_item_spec
from learn_engine.verifiers.local import collection_error, parse_pytest_output, run_pytest

from cli.skill_map import after_pass

ROOT = Path(os.environ.get("COURSE_ROOT") or Path(__file__).resolve().parent.parent)


class PracticeVerifier(BaseVerifier):
    def verify(self, exercise_path: str) -> VerifyResult:
        def failed(message: str) -> VerifyResult:
            return VerifyResult(exercise_path, True, tests=[TestResult("check", False, message)])

        if not Path(exercise_path).is_file():
            return failed("The exercise file is gone. Press x to put it back.")
        item = find_item_spec(ROOT, exercise_path)
        try:
            output, code = run_pytest(ROOT, item["test"], timeout=60)
        except subprocess.TimeoutExpired:
            return failed("The check took longer than 60 seconds. Does a command in your file wait for something?")
        tests, extra = parse_pytest_output(output)
        if not tests or (code != 0 and all(t.passed for t in tests)):
            return failed(f"The check stopped early: {collection_error(output)}")
        result = VerifyResult(exercise_path, True, tests=tests, extra=extra)
        if result.passed and (line := after_pass(ROOT, item["id"])):
            result.extra = "\n".join(filter(None, [extra, line]))
        return result
